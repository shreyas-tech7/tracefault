"""Score the detectors against human-style labels, and measure how well two labelers agree.

A case is one labeled run: `{"id", "trace_id", "source", "labels": [failure types]}`.
Labels come from labelers who never saw detector output. A detector is scored on a case
as "fires or not" against "label has this type or not". No label means a clean run.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .bench import rate
from .convert import InputError
from .detect import DETECTORS, Finding
from .model import Trace

TYPES = tuple(DETECTORS)


def kappa_binary(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def kappa_table(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def load_cases(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def _fires(t: Trace, th: dict[str, Any]) -> dict[str, list[Finding]]:
    return {k: fn(t, th) for k, fn in DETECTORS.items()}


def score(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def outside_check(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo's detectors. The labelers did see `exit_status` in the rendered
    run, so the second fact is not independent of the labels. `resolved` was never shown to anyone.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [t for t in traces if "exit_context" in str(t.root.attrs.get("tracefault.exit_status", ""))]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }

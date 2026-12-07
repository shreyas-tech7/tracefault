"""Prepare runs for blind labeling: draw a seeded sample and render each run as plain text.

The rendering shows the task, the limits the run was given, and every model and tool call with
its error or result. It never shows detector output. Control characters are stripped because the
text comes from traces.
"""

from __future__ import annotations

import random
import re
from typing import Any

from .convert import InputError
from .model import LLM, TOOL, Trace
from .realeval import TYPES, kappa_table

SPACES = re.compile(r"[\r\n\t\u2028\u2029\x85]")
CTRL = re.compile(r"[\x00-\x1f\x7f]")


def clean(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def _tools_line(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def render(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def sample(
    ids: dict[str, list[str]],
    counts: dict[str, int],
    seed: int,
    exclude: set[str] | frozenset[str] = frozenset(),
    start: int = 1,
) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001...

    `exclude` holds trace ids that are already labeled. `start` is the number of the first new case.
    """
    rng = random.Random(seed)  # noqa: S311  seeded on purpose, reproducible data
    picked = [
        (src, tid) for src, n in counts.items() for tid in rng.sample(sorted(set(ids[src]) - set(exclude)), n)
    ]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, start)
    ]


def merge(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def extend(
    old: list[dict[str, Any]], new: list[dict[str, Any]]
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Append newly merged cases to the labeled set. Agreement is measured on every case, before adjudication."""
    seen = {c["trace_id"] for c in old}
    for c in new:
        if c["trace_id"] in seen:
            raise InputError(f"{c['id']}: trace {c['trace_id']} is already labeled")
        seen.add(c["trace_id"])
    cases = old + new
    agree = {
        "n": len(cases),
        "disagreements": sum(bool(c["adjudicated"]) for c in cases),
        "table": kappa_table([set(c["labeler_a"]) for c in cases], [set(c["labeler_b"]) for c in cases]),
    }
    return cases, agree

"""Command line. `tracefault scan <files>` is the main command.

Exit codes:
  0  scan finished, no findings (or none of the types named in --fail-on)
  1  scan finished and found at least one failure
  2  usage error, or a trace file that cannot be read or parsed, or no spans at all
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

from . import __version__, baseline
from .bench import TUNE_SEED, run_bench, run_extras, tune, write_json
from .cluster import cluster
from .convert import InputError, load, to_jsonl, to_otlp
from .detect import DETECTORS, load_thresholds, scan
from .generate import generate
from .metrics import measure
from .report import render

OK, FOUND, ERROR = 0, 1, 2


def clean(text: object, limit: int = 300) -> str:
    """Trace text goes to a terminal. Control characters (such as ANSI escapes) are shown
    as escapes instead of being sent raw."""
    s = str(text)[:limit]
    return "".join(c if c.isprintable() else repr(c)[1:-1] for c in s)


def _json_file(path: str | None) -> dict[str, Any] | None:
    if not path:
        return None
    try:
        data = json.loads(Path(path).read_text())
    except (OSError, ValueError) as e:
        raise InputError(f"{path}: cannot read JSON ({e.__class__.__name__})") from e
    if not isinstance(data, dict):
        raise InputError(f"{path}: must hold a JSON object")
    return data


def summary_markdown(n_traces: int, findings: dict[str, list[Any]], clusters: list[Any], ignored: int) -> str:
    """A GitHub job summary: counts per failure type and the biggest clusters."""
    flagged = sum(1 for fs in findings.values() if fs)
    lines = ["## tracefault", "", f"{n_traces} traces scanned, {flagged} with findings."]
    if ignored:
        lines.append(f"{ignored} findings ignored by the baseline.")
    by: dict[str, int] = {}
    for fs in findings.values():
        for f in {f.type for f in fs}:
            by[f] = by.get(f, 0) + 1
    if not by:
        return "\n".join([*lines, "", "No findings."]) + "\n"
    lines += ["", "| Failure type | Traces |", "| --- | --- |"]
    lines += [f"| `{k}` | {v} |" for k, v in sorted(by.items(), key=lambda kv: (-kv[1], kv[0]))]
    lines += ["", "Biggest clusters:", ""]
    for c in clusters[:5]:
        sig = clean(c.signature, 120).replace("`", "'")
        lines.append(f"- {c.size} x `{sig}`")
    return "\n".join(lines) + "\n"


def cmd_scan(a: argparse.Namespace) -> int:
    try:
        traces = []
        for f in a.files:
            traces += load(f, a.format)
        th = load_thresholds()
        th.update((_json_file(a.thresholds) or {}).get("thresholds", {}))
        prices = _json_file(a.prices)
    except InputError as e:
        print(f"tracefault: error: {clean(e)}", file=sys.stderr)
        return ERROR
    if not traces:
        print("tracefault: error: no spans found in the input", file=sys.stderr)
        return ERROR
    fail_on = set(a.fail_on.split(",")) if a.fail_on else set(DETECTORS)
    unknown = fail_on - set(DETECTORS)
    if unknown:
        print(f"tracefault: error: unknown type in --fail-on: {', '.join(sorted(unknown))}", file=sys.stderr)
        return ERROR
    findings, pairs, metrics = {}, [], {}
    for t in traces:
        fs = scan(t, th)
        findings[t.trace_id] = fs
        pairs += [(t, f) for f in fs]
        metrics[t.trace_id] = measure(t, prices)
    if getattr(a, "write_baseline", None):
        baseline.write(a.write_baseline, pairs)
        print(
            f"wrote {a.write_baseline} with {len({baseline.fingerprint(t, f) for t, f in pairs})} accepted signatures"
        )
    ignored: list[Any] = []
    if getattr(a, "baseline", None):
        try:
            pairs, ignored = baseline.apply(pairs, baseline.load(a.baseline))
        except InputError as e:
            print(f"tracefault: error: {clean(e)}", file=sys.stderr)
            return ERROR
        kept = {(f.trace_id, f.span_id, f.type) for _, f in pairs}
        findings = {k: [f for f in v if (f.trace_id, f.span_id, f.type) in kept] for k, v in findings.items()}
        print(f"{len(ignored)} findings ignored by baseline")
    clusters = cluster(pairs)
    if not a.quiet:
        for f in (f for _, f in pairs):
            print(
                f"FAIL {f.type} trace={clean(f.trace_id, 64)} span={clean(f.span_id, 32)}: {clean(f.message)}"
            )
    failing = sum(1 for fs in findings.values() if fs)
    print(
        f"scanned {len(traces)} traces: {failing} with findings, {len(pairs)} findings in {len(clusters)} clusters"
    )
    for c in clusters[:5]:
        print(f"  {c.size:4d}  {clean(c.signature, 160)}")
    if getattr(a, "markdown", None):
        Path(a.markdown).write_text(
            summary_markdown(len(traces), findings, clusters, len(ignored)), encoding="utf-8"
        )
    if a.html:
        Path(a.html).write_text(render(traces, findings, metrics, clusters, title=a.title), encoding="utf-8")
        print(f"wrote {a.html}")
    if a.json:
        out = {
            "version": __version__,
            "traces": len(traces),
            "findings": [f.__dict__ for _, f in pairs],
            "clusters": [{"signature": c.signature, "type": c.type, "traces": c.trace_ids} for c in clusters],
            "metrics": {k: m.__dict__ for k, m in metrics.items()},
        }
        Path(a.json).write_text(json.dumps(out, indent=2) + "\n")
        print(f"wrote {a.json}")
    return FOUND if any(f.type in fail_on for _, f in pairs) else OK


def cmd_serve(a: argparse.Namespace) -> int:
    import signal
    import threading

    from . import serve

    if a.host not in ("127.0.0.1", "localhost", "::1") and not a.allow_public:
        print(
            "tracefault: error: the receiver has no sign-in, so it only binds to this machine. "
            "Pass --allow-public to listen on another address.",
            file=sys.stderr,
        )
        return ERROR
    try:
        th = load_thresholds()
        th.update((_json_file(a.thresholds) or {}).get("thresholds", {}))
        srv = serve.make_server(a.host, a.port, a.out, a.settle, a.idle, stats=a.stats, th=th)
    except (InputError, OSError) as e:
        print(f"tracefault: error: {clean(e)}", file=sys.stderr)
        return ERROR
    done = threading.Event()
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: done.set())
    srv.start()
    print(f"listening on http://{a.host}:{srv.server_address[1]}/v1/traces", flush=True)
    done.wait()
    srv.stop()
    print(f"scored {srv.scored} traces: {srv.with_findings} with findings, {srv.findings} findings")
    return OK


def cmd_generate(a: argparse.Namespace) -> int:
    traces, truth = generate(a.per_fault, a.clean, a.seed)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.format in ("otlp", "both"):
        (out / "traces.otlp.json").write_text(json.dumps(to_otlp(traces)) + "\n")
    if a.format in ("jsonl", "both"):
        (out / "traces.jsonl").write_text(to_jsonl(traces))
    write_json(out / "truth.json", {"seed": a.seed, "truth": truth})
    print(f"wrote {len(traces)} traces and truth.json to {out}")
    return OK


def cmd_tune(a: argparse.Namespace) -> int:
    res = tune(a.seed, a.per_fault, a.clean)
    write_json(a.out, res)
    if a.write_thresholds:
        write_json(
            Path(__file__).with_name("thresholds.json"),
            {"tuned_on_seed": a.seed, "thresholds": res["thresholds"]},
        )
    for k, v in res["thresholds"].items():
        print(f"{k} = {v}")
    return OK


def cmd_bench(a: argparse.Namespace) -> int:
    th = load_thresholds()
    try:
        res = run_bench(a.seed, th, a.per_fault, a.clean, a.tune_seed)
    except ValueError as e:
        print(f"tracefault: error: {e}", file=sys.stderr)
        return ERROR
    write_json(a.out, res)
    for k, v in res["by_type"].items():
        p, r = v["precision"], v["recall"]
        print(
            f"{k:18s} precision {p['rate']:.3f} ({p['lo']:.3f} to {p['hi']:.3f})  recall {r['rate']:.3f} ({r['lo']:.3f} to {r['hi']:.3f})"
        )
    print(f"wrote {a.out}")
    return OK


def cmd_bench_extras(a: argparse.Namespace) -> int:
    try:
        res = run_extras(a.seed, load_thresholds(), a.per_fault, a.per_pair)
    except ValueError as e:
        print(f"tracefault: error: {e}", file=sys.stderr)
        return ERROR
    write_json(a.out, res)
    print(f"wrote {a.out}")
    return OK


def _record_traces(root: Path) -> list[Any]:
    import gzip

    from .convert import parse_text

    out = []
    seen: dict[str, Path] = {}
    for p in sorted(root.glob("results/record/*/traces-*.jsonl.gz")):
        with gzip.open(p, "rt") as f:
            got = parse_text(f.read(), str(p), "jsonl")
        for t in got:
            if t.trace_id in seen and seen[t.trace_id].parent != p.parent:
                # Trace ids hash model and task id only, so a second run of the same model and seed
                # reuses them. Labels are keyed by trace id, so refuse rather than rebind them.
                raise InputError(
                    f"trace id {t.trace_id[:12]} is in two record runs: {seen[t.trace_id].parent.name} and {p.parent.name}"
                )
            seen[t.trace_id] = p
        out += got
    return out


def cmd_label_prep(a: argparse.Namespace) -> int:
    from . import label, public, realeval

    root = Path(a.root)
    rec = {t.trace_id: t for t in _record_traces(root)}
    pub = {t.trace_id: t for t in public.load_sample(root / "data" / "public" / "sample.jsonl.gz")}
    done: set[str] = set()
    if a.extend:
        try:
            done = {c["trace_id"] for c in realeval.load_cases(root / "evals" / "cases.jsonl")}
        except InputError as e:
            print(f"tracefault: error: {clean(e)}", file=sys.stderr)
            return ERROR
    try:
        rows = label.sample(
            {"record": list(rec), "public": list(pub)},
            {"record": a.record, "public": a.public},
            a.seed,
            exclude=done,
            start=len(done) + 1,
        )
    except ValueError as e:
        print(f"tracefault: error: {clean(e)}", file=sys.stderr)
        return ERROR
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sample_name = "sample-ext.json" if a.extend else "sample.json"
    write_json(root / "evals" / sample_name, {"seed": a.seed, "rows": rows})
    for i in range(0, len(rows), a.chunk):
        text = "\n".join(
            label.render((rec | pub)[r["trace_id"]], r["case_id"]) for r in rows[i : i + a.chunk]
        )
        (out / f"batch-{i // a.chunk + 1}.txt").write_text(text)
    print(
        f"wrote {len(rows)} runs in {-(-len(rows) // a.chunk)} batches to {out}; sample in evals/{sample_name}"
    )
    return OK


def cmd_label_merge(a: argparse.Namespace) -> int:
    from . import label

    def rows(p: str) -> list[dict[str, Any]]:
        return [json.loads(x) for x in Path(p).read_text().splitlines() if x.strip()]

    root = Path(a.root)
    try:
        name = "sample-ext.json" if a.extend else "sample.json"
        sample = json.loads((root / "evals" / name).read_text())["rows"]
        cases, agree = label.merge(sample, rows(a.a), rows(a.b), rows(a.adjudicated) if a.adjudicated else [])
        if a.extend:
            cases, agree = label.extend(rows(str(root / "evals" / "cases.jsonl")), cases)
    except (InputError, OSError, ValueError, KeyError, AttributeError, TypeError) as e:
        print(f"tracefault: error: {clean(e)}", file=sys.stderr)
        return ERROR
    (root / "evals" / "cases.jsonl").write_text("".join(json.dumps(c, sort_keys=True) + "\n" for c in cases))
    write_json(root / "results" / "label-agreement.json", agree)
    print(f"wrote {len(cases)} cases; {agree['disagreements']} disagreements")
    return OK


def cmd_evalreal(a: argparse.Namespace) -> int:
    import datetime as dt

    from . import public, realeval

    root = Path(a.root)
    try:
        cases = realeval.load_cases(root / "evals" / "cases.jsonl")
        traces = {t.trace_id: t for t in _record_traces(root)}
        traces |= {t.trace_id: t for t in public.load_sample(root / "data" / "public" / "sample.jsonl.gz")}
        th = load_thresholds()
        res = {
            "meta": {
                "date": dt.date.today().isoformat(),
                "tool": f"tracefault {__version__}",
                "labels": "evals/cases.jsonl",
                "thresholds": th,
                "tuned_on": "synthetic seed 1, not on these traces",
            },
            "outside_check": realeval.outside_check(
                public.load_sample(root / "data" / "public" / "sample.jsonl.gz"), th
            ),
            "all": realeval.score(traces, cases, th),
            "record": realeval.score(traces, cases, th, "record"),
            "public": realeval.score(traces, cases, th, "public"),
            "tuned_on_half": realeval.tune_half(traces, cases, th),
        }
    except (InputError, KeyError, OSError) as e:
        print(f"tracefault: error: {clean(e)}", file=sys.stderr)
        return ERROR
    write_json(a.out, res)
    print(f"wrote {a.out}: {res['all']['n']} labeled runs")
    return OK


def cmd_readme(a: argparse.Namespace) -> int:
    from .readme import write

    root = Path(a.root)
    stale = write(root, check=a.check)
    if a.check and stale:
        print("out of date: " + ", ".join(stale), file=sys.stderr)
        return FOUND
    print(
        "generated files are up to date"
        if a.check
        else "wrote README.md, docs/index.html and docs/INTERVIEW_QA.md"
    )
    return OK


def cmd_demo(a: argparse.Namespace) -> int:
    out = Path(a.out or tempfile.mkdtemp(prefix="tracefault-demo-"))
    traces, _ = generate(2, 4, a.seed)
    out.mkdir(parents=True, exist_ok=True)
    path = out / "demo.jsonl"
    path.write_text(to_jsonl(traces))
    print(f"demo: wrote {len(traces)} generated traces to {path}")
    ns = argparse.Namespace(
        files=[str(path)],
        format="auto",
        html=str(out / "report.html"),
        json=None,
        prices=None,
        thresholds=None,
        fail_on=None,
        quiet=False,
        title="tracefault demo report",
    )
    code = cmd_scan(ns)
    print(f"demo: scan exit code {code} (1 means failures were found, as planted)")
    return OK if code == FOUND else ERROR


def cmd_record(a: argparse.Namespace) -> int:
    from . import record

    req = record.load_request(a.request)
    models = [a.model] if a.model else req["models"]
    for m in models:
        meta = record.run_shard(req, m, a.shard, a.out, a.mode, a.cache, a.host)
        print(f"{m} shard {a.shard}: {meta['traces']} traces")
    return OK


def cmd_record_merge(a: argparse.Namespace) -> int:
    from . import record

    meta = record.merge(a.src, a.out, record.load_request(a.request))
    print(json.dumps(meta["models"]))
    return OK


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="tracefault", description="Find failed agent runs in trace files.")
    p.add_argument("--version", action="version", version=f"tracefault {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("scan", help="scan trace files, exit 1 on findings")
    s.add_argument("files", nargs="+")
    s.add_argument("--format", choices=["auto", "otlp", "jsonl", "langfuse", "phoenix"], default="auto")
    s.add_argument("--html", help="write the static HTML report here")
    s.add_argument("--json", help="write findings, clusters and metrics as JSON here")
    s.add_argument("--prices", help="JSON file: model name to [input, output] dollars per million tokens")
    s.add_argument("--thresholds", help="JSON file with a thresholds object to override the shipped values")
    s.add_argument(
        "--fail-on",
        help="comma separated failure types that set exit code 1 (default: all). "
        f"Types: {', '.join(DETECTORS)}",
    )
    s.add_argument("--markdown", help="write a Markdown summary (for a GitHub job summary) here")
    s.add_argument("--baseline", help="JSON file of accepted finding signatures to ignore")
    s.add_argument("--write-baseline", help="write the signatures of today's findings here")
    s.add_argument("--title", default="tracefault report")
    s.add_argument("-q", "--quiet", action="store_true", help="print only the summary")
    s.set_defaults(fn=cmd_scan)

    g = sub.add_parser("generate", help="write seeded traces with planted failures and truth.json")
    g.add_argument("--out", required=True)
    g.add_argument("--seed", type=int, default=7)
    g.add_argument("--per-fault", type=int, default=10)
    g.add_argument("--clean", type=int, default=20)
    g.add_argument("--format", choices=["otlp", "jsonl", "both"], default="both")
    g.set_defaults(fn=cmd_generate)

    t = sub.add_parser("tune", help="pick thresholds by F1 on the tuning seed")
    t.add_argument("--seed", type=int, default=TUNE_SEED)
    t.add_argument("--per-fault", type=int, default=150)
    t.add_argument("--clean", type=int, default=400)
    t.add_argument("--out", default=f"results/tune-seed{TUNE_SEED}.json")
    t.add_argument("--write-thresholds", action="store_true")
    t.set_defaults(fn=cmd_tune)

    b = sub.add_parser("bench", help="precision and recall on a held-out seed")
    b.add_argument("--seed", type=int, default=2026)
    b.add_argument("--tune-seed", type=int, default=TUNE_SEED)
    b.add_argument("--per-fault", type=int, default=150)
    b.add_argument("--clean", type=int, default=400)
    b.add_argument("--out", required=True)
    b.set_defaults(fn=cmd_bench)

    bx = sub.add_parser(
        "bench-extras", help="span-level pointing accuracy and the two-fault interference table"
    )
    bx.add_argument("--seed", type=int, default=2026)
    bx.add_argument("--per-fault", type=int, default=150)
    bx.add_argument("--per-pair", type=int, default=60)
    bx.add_argument("--out", default="results/extras-seed2026.json")
    bx.set_defaults(fn=cmd_bench_extras)

    lp = sub.add_parser(
        "label-prep", help="draw the labeling sample and write rendered batches (no detector output)"
    )
    lp.add_argument("--out", required=True)
    lp.add_argument("--root", default=".")
    lp.add_argument("--record", type=int, default=80)
    lp.add_argument("--public", type=int, default=80)
    lp.add_argument("--seed", type=int, default=11)
    lp.add_argument("--chunk", type=int, default=40)
    lp.add_argument(
        "--extend",
        action="store_true",
        help="draw only runs that are not labeled yet and number on from the last case",
    )
    lp.set_defaults(fn=cmd_label_prep)

    lm = sub.add_parser("label-merge", help="join labeler A, B and the adjudicator into evals/cases.jsonl")
    lm.add_argument("--root", default=".")
    lm.add_argument("--a", required=True)
    lm.add_argument("--b", required=True)
    lm.add_argument("--adjudicated")
    lm.add_argument(
        "--extend", action="store_true", help="add the labels to evals/cases.jsonl instead of replacing it"
    )
    lm.set_defaults(fn=cmd_label_merge)

    er = sub.add_parser("evalreal", help="score the detectors against the blind labels on real traces")
    er.add_argument("--root", default=".")
    er.add_argument("--out", default="results/real-eval.json")
    er.set_defaults(fn=cmd_evalreal)

    r = sub.add_parser("readme", help="rewrite the README number blocks and docs/index.html")
    r.add_argument("--check", action="store_true", help="exit 1 if a generated file is out of date")
    r.add_argument("--root", default=".")
    r.set_defaults(fn=cmd_readme)

    rc = sub.add_parser("record", help="run the agent over seeded tasks (record) or from the cache (replay)")
    rc.add_argument("--request", default="record/request.json")
    rc.add_argument("--model", help="one model tag (default: every model in the request)")
    rc.add_argument("--shard", type=int, default=0)
    rc.add_argument("--out", required=True)
    rc.add_argument("--mode", choices=["record", "replay"], default="record")
    rc.add_argument("--cache", help="cache file to replay from")
    rc.add_argument("--host", default="http://127.0.0.1:11434")
    rc.set_defaults(fn=cmd_record)

    rm = sub.add_parser("record-merge", help="join shard outputs into one results folder")
    rm.add_argument("--request", default="record/request.json")
    rm.add_argument("--in", dest="src", required=True)
    rm.add_argument("--out", required=True)
    rm.set_defaults(fn=cmd_record_merge)

    sv = sub.add_parser("serve", help="receive OTLP JSON over HTTP and score each trace as it finishes")
    sv.add_argument("--out", required=True, help="JSON Lines file to append findings to")
    sv.add_argument("--host", default="127.0.0.1")
    sv.add_argument("--port", type=int, default=4318, help="0 picks a free port (default 4318)")
    sv.add_argument(
        "--settle", type=float, default=1.0, help="seconds without new spans before a rooted trace is scored"
    )
    sv.add_argument(
        "--idle",
        type=float,
        default=10.0,
        help="seconds without new spans before a trace with no root is scored",
    )
    sv.add_argument("--stats", help="write trace and finding counts here when the server stops")
    sv.add_argument("--thresholds", help="thresholds JSON, as for scan")
    sv.add_argument(
        "--allow-public", action="store_true", help="allow a bind address other than this machine"
    )
    sv.set_defaults(fn=cmd_serve)

    d = sub.add_parser("demo", help="generate a few traces, scan them, write a report")
    d.add_argument("--out")
    d.add_argument("--seed", type=int, default=7)
    d.set_defaults(fn=cmd_demo)
    return p


def main(argv: list[str] | None = None) -> int:
    a = parser().parse_args(argv)
    code: int = a.fn(a)
    return code


if __name__ == "__main__":
    sys.exit(main())

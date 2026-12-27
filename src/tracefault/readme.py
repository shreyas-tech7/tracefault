"""Write the README number blocks and docs/index.html from the results files.

Nobody types a number into the README. Each block sits between `<!-- gen:NAME -->` and
`<!-- /gen:NAME -->`, and this module rewrites it.
"""

from __future__ import annotations

import html
import json
import os
import re
from pathlib import Path
from typing import Any

from .bench import wilson
from .generate import CLEAN_SPEND_MAX, MISSING_P
from .model import OTEL_VERSION

FINAL = "results/final-seed2026.json"
SECOND = "results/second-seed7.json"
TUNE = "results/tune-seed1.json"
REAL = "results/real-eval.json"
RECSUM = "results/record-summary.json"
AGREE = "results/label-agreement.json"
QUALITY = "results/quality.json"
EMBED = "results/embed-compare.json"
EXTRAS = "results/extras-seed2026.json"
MUTATION = "results/mutation.json"
BLOCK = re.compile(r"(<!-- gen:(\w+) -->\n)(.*?)(<!-- /gen:\2 -->)", re.S)
LABELS = {
    "tool_error_loop": "tool error loop",
    "repeated_calls": "identical repeated calls",
    "context_overflow": "context overflow",
    "wrong_tool": "wrong tool for the task",
    "timeout": "timeout",
    "budget_exhaustion": "budget exhaustion",
    "unknown_tool": "call to a tool that does not exist",
    "handoff_drop": "handoff drops a required field",
}
RULES = {
    "tool_error_loop": "{tool_error_loop.min_errors:g} or more tool errors in a row",
    "repeated_calls": "one tool gets the same arguments {repeated_calls.min_repeats:g} or more times, all successful",
    "context_overflow": "model input at {context_overflow.near_ratio:g} of the limit or more, then a `length` finish or the next input under {context_overflow.drop_ratio:g} of it",
    "wrong_tool": "{wrong_tool.min_offtask:g} or more calls to known tools outside the task list",
    "timeout": "a tool call lasts {timeout.ratio:g} times the timeout or longer, or `error.type` is `timeout`",
    "budget_exhaustion": "tokens reach {budget_exhaustion.ratio:g} times the budget",
    "unknown_tool": "one call to a tool missing from `gen_ai.tool.definitions`",
    "handoff_drop": "one required field missing, null or empty in the handoff payload",
}
HEAD = ["Failure (planted by the generator)", "Precision, 95% CI", "Recall, 95% CI", "TP / FP / FN"]


def pct(r: dict[str, Any]) -> str:
    return f"{r['k']}/{r['n']} = {100 * r['rate']:.1f}% ({100 * r['lo']:.1f} to {100 * r['hi']:.1f})"


def _load(root: Path, rel: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads((root / rel).read_text())
    return data


def rows(res: dict[str, Any]) -> list[list[str]]:
    out = []
    for k, label in LABELS.items():
        t = res["by_type"][k]
        out.append([label, pct(t["precision"]), pct(t["recall"]), f"{t['tp']} / {t['fp']} / {t['fn']}"])
    return out


def _ci(r: dict[str, Any]) -> str:
    return f"{r['k']}/{r['n']} = {100 * r['rate']:.1f}% ({100 * r['lo']:.1f} to {100 * r['hi']:.1f})"


def _cell(r: dict[str, Any]) -> str:
    return "none" if r["n"] == 0 else _ci(r)


def _half_table(ev: dict[str, Any]) -> list[str]:
    """Held-out scores when each detector's thresholds are tuned on one half of the labels and scored on the other."""
    h = ev["tuned_on_half"]
    out = [
        f"Tuned on half, scored on the other half (two folds, split seed {h['seed']}, pooled so that every run is "
        "scored once by thresholds that never saw it). The default columns use the thresholds tuned on synthetic "
        "traces and score all runs.",
        "",
        "| Detector | Labeled positives | Default: precision | Default: recall | Tuned: precision | Tuned: recall "
        "| Thresholds chosen, fold 1 / fold 2 |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for k, label in LABELS.items():
        d, t = ev["all"]["by_type"][k], h["heldout"]["by_type"][k]
        ths = [
            ", ".join(f"{n.split('.')[1]} {v}" for n, v in f["thresholds"][k].items()) or "none"
            for f in h["folds"]
        ]
        out.append(
            f"| {label} | {t['positives']} | {_cell(d['precision'])} | {_cell(d['recall'])} | "
            f"{_cell(t['precision'])} | {_cell(t['recall'])} | {ths[0]} / {ths[1]} |"
        )
    return out


def _half_summary(ev: dict[str, Any]) -> str:
    """One sentence for the README: which detectors moved when tuned on half of the labels."""
    h = ev["tuned_on_half"]["heldout"]["by_type"]
    moved = []
    for k, label in LABELS.items():
        d, t = ev["all"]["by_type"][k], h[k]
        p0, p1, r0, r1 = d["precision"], t["precision"], d["recall"], t["recall"]
        if (
            p0["n"]
            and p1["n"]
            and r0["n"]
            and r1["n"]
            and (p0["k"], p0["n"], r0["k"]) != (p1["k"], p1["n"], r1["k"])
        ):
            moved.append(
                f"{label} (precision {100 * p0['rate']:.0f}% to {100 * p1['rate']:.0f}%, "
                f"recall {100 * r0['rate']:.0f}% to {100 * r1['rate']:.0f}%)"
            )
    body = " and ".join(moved) if moved else "none"
    return (
        "Tuning each detector's thresholds on half of the labels and scoring the other half (two folds, pooled) "
        f"changed these detectors: {body}. The rest did not change. Full table with intervals and the chosen "
        "thresholds: [results page](docs/results.md)."
    )


def real_blocks(root: Path) -> dict[str, str]:
    """Blocks for the real-model lane, the labels, the outside check and the quality table."""
    ev = _load(root, REAL)
    rec = _load(root, RECSUM)
    agree = _load(root, AGREE)
    q = _load(root, QUALITY)
    emb = _load(root, EMBED)
    ex = _load(root, EXTRAS)
    mu = _load(root, MUTATION)
    qa = agree["table"]
    run = rec["request"]
    lines = [
        f"Run `{rec['run_id']}` of {rec['date']}. Lane: real models on a CPU in GitHub Actions, "
        f"{run['tasks']} seeded tasks per model (seed {run['seed']}), prompt `{run['prompt']}`. "
        "Small open models on a CPU are not frontier models, so read these as a stress test for the detectors, "
        "not as a ranking of models.",
        "",
        "| Model tag | Traces | Flagged by any detector, 95% CI | Types that fired |",
        "| --- | --- | --- | --- |",
    ]
    for tag, m in rec["models"].items():
        kinds = ", ".join(f"{k} {v}" for k, v in m["by_type"].items())
        lines.append(f"| {tag} | {m['traces']} | {_ci(m['rate'])} | {kinds} |")
    lines += ["", f"File `{RECSUM}`. Every trace replays span for span from the committed cache, offline."]
    realhead = "\n".join(lines)

    t = ev["all"]["by_type"]
    rows = [
        "| Detector | Precision vs blind labels | Recall vs blind labels | Label agreement (kappa) |",
        "| --- | --- | --- | --- |",
    ]
    for k, label in LABELS.items():
        kap = qa.get(k, {}).get("kappa")
        kt = "n/a" if kap is None else f"{kap:.2f}"
        rows.append(f"| {label} | {_cell(t[k]['precision'])} | {_cell(t[k]['recall'])} | {kt} |")
    labels = "\n".join(
        [
            f"Two labelers read {agree['n']} real runs ({ev['record']['n']} recorded, {ev['public']['n']} public) "
            "without seeing any detector output, then an adjudicator settled the "
            f"{agree['disagreements']} runs they disagreed on. Any-failure kappa {qa['any']['kappa']:.2f}, "
            f"exact label-set agreement {100 * qa['exact']['agree']:.1f}%. Both labelers are the same model, so their "
            "errors are correlated and the agreement is optimistic. Labelers saw each run's harness exit status "
            "(for public runs this includes `exit_context`) but never the dataset's resolved flag. Labels are in `evals/cases.jsonl`, "
            f"results in `{REAL}`, agreement in `{AGREE}`. Run of {ev['meta']['date']}.",
            "",
            *rows,
            "",
            f"Clean runs flagged by any detector, all lanes: {_ci(ev['all']['clean_flagged'])}. "
            f"By lane: recorded {_ci(ev['record']['clean_flagged'])}, public {_ci(ev['public']['clean_flagged'])}. "
            "The all-lane figure depends on the sample mix, so read the lanes separately. "
            f"Failing runs flagged: {_ci(ev['all']['faulty_flagged'])}.",
            "",
            _half_summary(ev),
        ]
    )
    halves = "\n".join(_half_table(ev))

    oc = ev["outside_check"]
    outside = "\n".join(
        [
            f"The public dataset ({oc['n']} agent runs) records whether each run resolved its task. "
            "That flag was never shown to the labelers or the detectors.",
            "",
            "| Group | Runs that resolved the task |",
            "| --- | --- |",
            f"| Flagged by tracefault | {_ci(oc['flagged']['resolved'])} |",
            f"| Not flagged | {_ci(oc['unflagged']['resolved'])} |",
            "",
            f"The dataset reports {oc['exit_context']['runs']} runs that ended by exhausting context. "
            f"`context_overflow` fired on {oc['exit_context']['detector_fired']} of them. The public converter "
            f"declares the documented Llama 3.1 context limit (131072 tokens), and for an `exit_context` run it "
            f"marks the last model call as a `length` finish at that limit. Source file `{REAL}`.",
        ]
    )

    sig, ety, cov = emb["signature"], emb["embedding"], emb["coarse"]
    top = max(emb["gold"].values())
    blo, bhi = wilson(top, emb["n"])
    base = {"k": top, "n": emb["n"], "rate": top / emb["n"], "lo": blo, "hi": bhi}
    embed = "\n".join(
        [
            f"Cluster purity against the labels on {emb['n']} detector findings from real runs (several runs give "
            f"more than one finding), run {emb['meta']['embed_id']} of "
            f"{emb['meta']['date']}, embedding model {emb['meta']['model']} (`{EMBED}`).",
            "",
            "| Method | Clusters | Purity, 95% CI |",
            "| --- | --- | --- |",
            f"| Signature (shipped) | {sig['clusters']} | {_ci(sig['purity'])} |",
            f"| Embedding | {ety['clusters']} | {_ci(ety['purity'])} |",
            f"| Group by detector type | {cov['by_detector_type']['clusters']} | {_ci(cov['by_detector_type']['purity'])} |",
            f"| Embedding, same cluster count | {cov['embedding_same_k_as_types']['clusters']} | "
            f"{_ci(cov['embedding_same_k_as_types']['purity'])} |",
            f"| One cluster (always the most common label) | 1 | {_ci(base)} |",
            "",
            f"Signature clusters are mostly singletons here ({sig['singleton_clusters']} of {sig['clusters']}), "
            "so high purity at that count says little, and the signature contains the failure type, which makes "
            "its score close to circular. At that count signature and embedding intervals overlap completely. "
            "At five clusters the embedding scores no better than putting everything in one cluster and is below "
            "grouping by detector type. The honest reading is no measurable difference from a weak test. "
            "Embeddings are not shipped because they added a download and showed no gain.",
        ]
    )

    sl = ex["span_level"]
    srows = ["| Failure | Detector fires | Points at the planted span |", "| --- | --- | --- |"]
    for k, v in sl.items():
        srows.append(f"| {LABELS[k]} | {_ci(v['fires'])} | {_ci(v['pointed'])} |")
    span = "\n".join(
        [
            f"Seed {ex['meta']['seed']}, run of {ex['meta']['date']}, file `{EXTRAS}`. Scripted lane.",
            "",
            *srows,
        ]
    )

    a, b = q["v0.1"], q["v0.2"]
    oc_n = ev["outside_check"]["n"]

    def mut(x: float | None) -> str:
        return "not run" if x is None else f"{100 * x:.1f}%"

    quality = "\n".join(
        [
            f"Measured {q['date']} by `scripts/quality.py`, file `{QUALITY}`.",
            "",
            "| Signal | v0.1.0-rc1 | This release |",
            "| --- | --- | --- |",
            f"| Tests | {a['tests']} | {b['tests']} |",
            f"| Line coverage | {a['coverage_pct']}% | {b['coverage_pct']}% |",
            f"| `mypy --strict` | {a['mypy_strict']} | {b['mypy_strict']} |",
            f"| Mutation score (loop and repeated-call detectors) | {mut(a['mutation_score'])} | "
            f"{mut(b['mutation_score'])} of {b['mutants']} mutants |",
            f"| Real traces scanned | 0 | {sum(m['traces'] for m in rec['models'].values())} recorded, {oc_n} public |",
        ]
    )
    tb = ev["all"]["by_type"]
    qareal = "\n".join(
        [
            f"Real-trace numbers from `{REAL}`, `{RECSUM}`, `{AGREE}`, `{EMBED}` and `{MUTATION}` "
            f"(run of {ev['meta']['date']}):",
            "",
            *[f"- record lane, {tag}: flagged {_ci(m['rate'])}" for tag, m in rec["models"].items()],
            f"- labelers: any-failure kappa {qa['any']['kappa']:.2f} on {agree['n']} runs, "
            f"{agree['disagreements']} disagreements",
            f"- timeout precision {_cell(tb['timeout']['precision'])}, recall {_cell(tb['timeout']['recall'])}",
            f"- repeated calls precision {_cell(tb['repeated_calls']['precision'])}",
            f"- unknown tool precision {_cell(tb['unknown_tool']['precision'])}",
            f"- context overflow recall {_cell(tb['context_overflow']['recall'])}",
            f"- clean real runs flagged: {_ci(ev['all']['clean_flagged'])}",
            f"- outside check, flagged runs resolved: {_ci(oc['flagged']['resolved'])}",
            f"- outside check, unflagged runs resolved: {_ci(oc['unflagged']['resolved'])}",
            f"- clustering at five clusters: embedding {_ci(cov['embedding_same_k_as_types']['purity'])}, "
            f"by detector type {_ci(cov['by_detector_type']['purity'])}",
            f"- mutation score: {mu['killed']} of {mu['mutants']} mutants killed",
        ]
    )
    return {
        "qareal": qareal,
        "realhead": realhead,
        "labels": labels,
        "halves": halves,
        "outside": outside,
        "embed": embed,
        "span": span,
        "quality": quality,
    }


def blocks(root: Path) -> dict[str, str]:
    final, second, tune = _load(root, FINAL), _load(root, SECOND), _load(root, TUNE)
    m = final["meta"]
    table = ["| " + " | ".join(HEAD) + " |", "| " + " | ".join(["---"] * len(HEAD)) + " |"]
    table += ["| " + " | ".join(r) + " |" for r in rows(final)]
    s2 = []
    for k, label in LABELS.items():
        t = second["by_type"][k]
        s2.append(f"| {label} | {pct(t['precision'])} | {pct(t['recall'])} |")
    results = "\n".join(
        [
            f"Run of {m['date']}, model: {m['model']}, held-out seed {m['seed']}, file `{FINAL}`.",
            f"{m['traces']} traces: {m['fault_traces']} with one planted failure ({m['fault_traces'] // len(LABELS)} per type) "
            f"and {m['clean_traces']} clean. Thresholds were tuned on seed {m['tune_seed']} only (`{TUNE}`).",
            "",
            *table,
            "",
            f"Clean traces flagged by any detector: {pct(final['clean_flagged'])}.",
            f"Faulty traces flagged by any detector: {pct(final['faulty_flagged'])}.",
            f"Clustering put {final['clusters']['findings']} findings into {final['clusters']['count']} signature clusters. "
            f"Cluster purity (the share of a cluster's traces whose planted failure matches the cluster's type): {pct(final['clusters']['purity'])}.",
            "",
            f"A second held-out run on seed {second['meta']['seed']} is in [docs/SECOND_SEED.md](docs/SECOND_SEED.md) "
            f"(file `{SECOND}`), because several rows sit near 100%.",
            "",
            "Intervals are Wilson 95% score intervals over traces. A trace counts for a type when that detector fires anywhere in it.",
        ]
    )
    th = m["thresholds"]
    rules = ["| Detector | Fires when | Threshold source |", "| --- | --- | --- |"]
    for k, rule in RULES.items():
        txt = rule
        for key, v in th.items():
            txt = txt.replace("{" + key + ":g}", f"{v:g}")
        src = (
            f"tuned on seed {m['tune_seed']}"
            if any(x.startswith(k) for x in tune["thresholds"])
            else "fixed (one event)"
        )
        rules.append(f"| `{k}` | {txt} | {src} |")
    per = 1000 * m["seconds"] / m["traces"]
    pin = " (pinned with `taskset -c 0`)" if m.get("cpus_allowed") == 1 else ""
    cost = "\n".join(
        [
            f"Cost per task: ${m['cost_usd']:.2f}. tracefault calls no model and no API.",
            f"The held-out bench ({m['traces']} traces, both converters, eight detectors and clustering) took "
            f"{m['seconds']} s on {m['cores_used']} core of an {m['cpu']}{pin}, Python {m['python']}, on {m['date']}. "
            f"That is about {per:.2f} ms per trace.",
        ]
    )
    status = (
        f"**Status:** v0.2.0. Real-model numbers come from `{REAL}` and `{RECSUM}`. "
        f"Scripted numbers come from `{FINAL}` ({m['date']}, {m['model']}, seed {m['seed']})."
    )
    otel = f"Field names are pinned to: {OTEL_VERSION}"
    bt = final["by_type"]
    qa = "\n".join(
        [
            f"Numbers from `{FINAL}` (seed {m['seed']}, {m['date']}):",
            "",
            f"- wrong tool recall: {pct(bt['wrong_tool']['recall'])}, precision {pct(bt['wrong_tool']['precision'])}",
            f"- repeated calls precision: {pct(bt['repeated_calls']['precision'])}",
            f"- tool error loop precision: {pct(bt['tool_error_loop']['precision'])}",
            f"- clean traces flagged by any detector: {pct(final['clean_flagged'])}",
            f"- cluster purity: {pct(final['clusters']['purity'])} over {final['clusters']['count']} clusters",
            f"- time per trace: about {per:.2f} ms on one core",
        ]
    )
    noise = (
        f"Two generator settings shape these numbers. Clean traces spend up to {100 * CLEAN_SPEND_MAX:.0f} percent "
        f"of the budget (`CLEAN_SPEND_MAX`). About {100 * MISSING_P:.0f} percent of traces leave out one declared "
        "limit (`MISSING_P`). Both live in `src/tracefault/generate.py`. They are settings, not results."
    )
    tradeoff = (
        f"The alert trade-off shows in two rows. `wrong_tool` waits for {th['wrong_tool.min_offtask']:g} calls outside "
        "the task list, because clean runs sometimes make one exploratory call. That keeps false alarms low and "
        "costs recall, since many planted wrong-tool runs make only one bad call. `repeated_calls` fires at "
        f"{th['repeated_calls.min_repeats']:g} identical calls, so the rare clean run that polls a status that "
        "often becomes a false alarm."
    )
    return {
        "tradeoff": tradeoff,
        "noise": noise,
        "status": status,
        "results": results,
        "cost": cost,
        "rules": "\n".join(rules),
        "otel": otel,
        "qa": qa,
        **real_blocks(root),
    }


def second_seed(root: Path) -> str:
    second = _load(root, SECOND)
    rows2 = [
        f"| {label} | {pct(second['by_type'][k]['precision'])} | {pct(second['by_type'][k]['recall'])} |"
        for k, label in LABELS.items()
    ]
    return "\n".join(
        [
            "# Second held-out seed",
            "",
            f"Generated by `tracefault readme` from `{SECOND}`. Run of {second['meta']['date']}, seed {second['meta']['seed']}, "
            "scripted lane (a generator, no model). Thresholds were tuned on seed 1 only.",
            "",
            "| Failure | Precision, 95% CI | Recall, 95% CI |",
            "| --- | --- | --- |",
            *rows2,
            "",
        ]
    )


def results_page(gen: dict[str, str]) -> str:
    """docs/results.md for the site: the same blocks as the README, in one page."""
    return "\n".join(
        [
            "# Results",
            "",
            "Generated by `tracefault readme` from the files under `results/`. Do not edit by hand.",
            "",
            "## Real models, recorded on a CPU runner",
            "",
            gen["realhead"],
            "",
            "## Agreement with blind labels",
            "",
            gen["labels"].replace("(docs/results.md)", "(#tuned-on-half-scored-on-the-other-half)"),
            "",
            "## Tuned on half, scored on the other half",
            "",
            gen["halves"],
            "",
            "## Outside check",
            "",
            gen["outside"],
            "",
            "## Grouping failures",
            "",
            gen["embed"],
            "",
            "## Scripted harness",
            "",
            gen["results"].replace("(docs/SECOND_SEED.md)", "(SECOND_SEED.md)"),
            "",
            gen["noise"],
            "",
            gen["tradeoff"],
            "",
            "## Where the failure is",
            "",
            gen["span"],
            "",
            "## Before and after",
            "",
            gen["quality"],
            "",
        ]
    )


def cli_reference() -> str:
    """docs/CLI.md: one section per command, from the argparse parser."""
    import argparse

    from .cli import parser

    old = os.environ.get("COLUMNS")
    os.environ["COLUMNS"] = "96"  # argparse wraps by terminal width; pin it so the page is stable
    try:
        p = parser()
        return _cli_lines(p, argparse)
    finally:
        if old is None:
            os.environ.pop("COLUMNS", None)
        else:
            os.environ["COLUMNS"] = old


def _cli_lines(p: Any, argparse: Any) -> list[str]:
    lines = ["# CLI reference", "", "Generated by `tracefault readme` from the argument parser.", ""]
    for action in p._actions:
        if isinstance(action, argparse._SubParsersAction):
            helps = {c.dest: c.help for c in action._choices_actions}
            for name, sp in action.choices.items():
                lines += [f"## `tracefault {name}`", "", str(helps.get(name) or ""), "", "```text"]
                lines += [sp.format_help().rstrip(), "```", ""]
    return "\n".join(lines)


def render_readme(text: str, gen: dict[str, str]) -> str:
    def sub(mo: re.Match[str]) -> str:
        name = mo.group(2)
        if name not in gen:
            return mo.group(0)
        return f"{mo.group(1)}{gen[name]}\n{mo.group(4)}"

    return BLOCK.sub(sub, text)


def render_html(root: Path) -> str:
    final = _load(root, FINAL)
    gen = blocks(root)
    m = final["meta"]
    head = "".join(f"<th>{html.escape(h)}</th>" for h in HEAD)
    body = "".join("<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>" for r in rows(final))
    clean = html.escape(pct(final["clean_flagged"]))
    cost = html.escape(gen["cost"].replace("\n", " "))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src 'self'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>tracefault results</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; --accent: #0969da; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; --accent: #6ea8ff; }} }}
body {{ background: var(--bg); color: var(--fg); font: 16px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1100px; padding: 24px 16px; }}
p {{ color: var(--muted); }} a {{ color: var(--accent); }}
.wrap {{ overflow-x: auto; }}
table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 8px; text-align: left; vertical-align: top; }}
th {{ color: var(--accent); }}
</style>
</head>
<body>
<h1>tracefault results</h1>
<p>Held-out seed {m["seed"]}, run of {html.escape(m["date"])}, {html.escape(m["model"])}. {m["traces"]} traces. The failures are planted by a generator. Real traces can fail in other ways.</p>
<div class="wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>
<p>Clean traces flagged by any detector: {clean}.</p>
<p>{cost}</p>
<p>An example scan report from the demo traces: <a href="report-example.html">report-example.html</a>.</p>
</body>
</html>
"""


def write(root: Path, check: bool = False) -> list[str]:
    """Rewrite the generated files. With check=True, write nothing and return the stale ones."""
    stale = []
    gen = blocks(root)
    readme = root / "README.md"
    new = render_readme(readme.read_text(), gen)
    targets = {
        readme: new,
        root / "docs" / "index.html": render_html(root),
        root / "docs" / "SECOND_SEED.md": second_seed(root),
        root / "docs" / "results.md": results_page(gen),
        root / "docs" / "CLI.md": cli_reference(),
    }
    qa = root / "docs" / "INTERVIEW_QA.md"
    if qa.exists():
        targets[qa] = render_readme(qa.read_text(), gen)
    for path, text in targets.items():
        old = path.read_text() if path.exists() else ""
        if old != text:
            stale.append(str(path.relative_to(root)))
            if not check:
                path.write_text(text)
    found = {mo.group(2) for mo in BLOCK.finditer(new)}
    missing = set(BLOCK_NAMES) - found
    if missing:
        stale += [f"README.md block {n} missing" for n in sorted(missing)]
    return stale


BLOCK_NAMES = (
    "status",
    "results",
    "cost",
    "rules",
    "otel",
    "realhead",
    "labels",
    "outside",
    "embed",
    "quality",
)

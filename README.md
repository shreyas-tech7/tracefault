# tracefault

tracefault reads agent traces and finds the runs that went wrong, and why. It is for developers and teams who run AI agents and need to find failed runs in CI or after an incident. It looks for eight failure types, groups the failures by signature and writes a static HTML report. `tracefault scan` exits with code 1 when it finds a failure, so it can gate a CI job. On real traces from small open models and a public dataset the detectors are noisy, and the results section below shows where.

[![CI](https://github.com/shreyas-tech7/tracefault/actions/workflows/ci.yml/badge.svg)](https://github.com/shreyas-tech7/tracefault/actions/workflows/ci.yml)

<!-- gen:status -->
**Status:** v0.2.0. Real-model numbers come from `results/real-eval.json` and `results/record-summary.json`. Scripted numbers come from `results/final-seed2026.json` (2026-12-04, none (rule detectors, synthetic traces), seed 2026).
<!-- /gen:status -->

![Three real scans: two exit with code 1 on findings and one exits with 0 because of --fail-on](docs/demo-scan.gif)

## The problem

Your agent works in the demo. In production it loops on a failing tool, calls the same tool with the same arguments again and again, runs out of context, picks a tool that has nothing to do with the task, waits on a tool that never answers or burns through its token budget. The traces hold all of this. Nobody has time to read every trace.

OpenTelemetry now has GenAI semantic conventions for model calls, tools and agents. Every `gen_ai.*` span, metric and attribute is still at Development status, so field names can change. tracefault reads that format and a plain JSON Lines format, runs rule detectors with stated thresholds and tells you which runs failed and how.

## How it works

```mermaid
flowchart LR
  A["Trace files: OTLP JSON or JSON Lines"] --> B["Converters"]
  B --> C["Internal model: trace, span, kind, tokens, error, tool, parent"]
  C --> D["8 rule detectors"]
  D --> E["Signature clustering"]
  C --> F["Metrics: cost, latency, critical path, retries"]
  E --> G["Static HTML report"]
  F --> G
  D --> H["Exit code for CI"]
```

Cluster signature: the failure type, the normalized error text and the last three tool names before the failing span. No model is in the loop.

The detectors and their thresholds:

<!-- gen:rules -->
| Detector | Fires when | Threshold source |
| --- | --- | --- |
| `tool_error_loop` | 3 or more tool errors in a row | tuned on seed 1 |
| `repeated_calls` | one tool gets the same arguments 3 or more times, all successful | tuned on seed 1 |
| `context_overflow` | model input at 0.85 of the limit or more, then a `length` finish or the next input under 0.6 of it | tuned on seed 1 |
| `wrong_tool` | 2 or more calls to known tools outside the task list | tuned on seed 1 |
| `timeout` | a tool call lasts 1 times the timeout or longer, or `error.type` is `timeout` | tuned on seed 1 |
| `budget_exhaustion` | tokens reach 1 times the budget | tuned on seed 1 |
| `unknown_tool` | one call to a tool missing from `gen_ai.tool.definitions` | fixed (one event) |
| `handoff_drop` | one required field missing, null or empty in the handoff payload | fixed (one event) |
<!-- /gen:rules -->

Limits come from the root span. The GenAI conventions define no limit attributes, so tracefault uses its own: `tracefault.context_limit`, `tracefault.budget_tokens`, `tracefault.timeout_s`, `tracefault.tools.allowed`, `tracefault.tools.read_only`, `tracefault.tools.state_changing`, plus `tracefault.handoff.required` and `tracefault.handoff.payload` on a handoff span (kind `other` in the JSONL format). The list of tools that exist comes from the convention's `gen_ai.tool.definitions`. When a trace leaves a limit out, its detector falls back to the error text or skips. See [examples/otel_genai.json](examples/otel_genai.json).

<!-- gen:otel -->
Field names are pinned to: open-telemetry/semantic-conventions-genai main branch, docs/gen-ai/gen-ai-spans.md and gen-ai-agent-spans.md fetched 2026-11-21 (core conventions v1.45.0 links). Status: Development.
<!-- /gen:otel -->

## Results on real traces

<!-- gen:realhead -->
Run `r3-persistent-2026-12-04` of 2026-12-04. Lane: real models on a CPU in GitHub Actions, 150 seeded tasks per model (seed 7), prompt `persistent`. Small open models on a CPU are not frontier models, so read these as a stress test for the detectors, not as a ranking of models.

| Model tag | Traces | Flagged by any detector, 95% CI | Types that fired |
| --- | --- | --- | --- |
| llama3-2-3b | 150 | 16/150 = 10.7% (6.7 to 16.6) | timeout 13, tool_error_loop 3 |
| qwen2-5-3b | 150 | 37/150 = 24.7% (18.5 to 32.1) | budget_exhaustion 10, repeated_calls 20, timeout 28, tool_error_loop 4 |

File `results/record-summary.json`. Every trace replays span for span from the committed cache, offline.
<!-- /gen:realhead -->

Two lanes, kept apart. The **record lane** is tasks run by real models through a seeded fake tool server, so faults appear when the model meets errors, hangs and junk. The **public lane** is `nebius/SWE-agent-trajectories`, an open dataset of real agent runs (CC BY 4.0, see [docs/DATA.md](docs/DATA.md)).

### How well do the detectors agree with careful readers?

<!-- gen:labels -->
Two labelers read 240 real runs (120 recorded, 120 public) without seeing any detector output, then an adjudicator settled the 9 runs they disagreed on. Any-failure kappa 0.98, exact label-set agreement 96.2%. Both labelers are the same model, so their errors are correlated and the agreement is optimistic. Labelers saw each run's harness exit status (for public runs this includes `exit_context`) but never the dataset's resolved flag. Labels are in `evals/cases.jsonl`, results in `results/real-eval.json`, agreement in `results/label-agreement.json`. Run of 2026-12-27.

| Detector | Precision vs blind labels | Recall vs blind labels | Label agreement (kappa) |
| --- | --- | --- | --- |
| tool error loop | 7/28 = 25.0% (12.7 to 43.4) | 7/15 = 46.7% (24.8 to 69.9) | 0.82 |
| identical repeated calls | 9/23 = 39.1% (22.2 to 59.2) | 9/13 = 69.2% (42.4 to 87.3) | 0.91 |
| context overflow | 31/31 = 100.0% (89.0 to 100.0) | 31/31 = 100.0% (89.0 to 100.0) | 1.00 |
| wrong tool for the task | none | none | n/a |
| timeout | 16/19 = 84.2% (62.4 to 94.5) | 16/20 = 80.0% (58.4 to 91.9) | 1.00 |
| budget exhaustion | 0/5 = 0.0% (0.0 to 43.4) | none | n/a |
| call to a tool that does not exist | none | none | 0.00 |
| handoff drops a required field | none | none | n/a |

Clean runs flagged by any detector, all lanes: 18/180 = 10.0% (6.4 to 15.3). By lane: recorded 0/98 = 0.0% (0.0 to 3.8), public 18/82 = 22.0% (14.4 to 32.1). The all-lane figure depends on the sample mix, so read the lanes separately. Failing runs flagged: 56/60 = 93.3% (84.1 to 97.4).

Tuning each detector's thresholds on half of the labels and scoring the other half (two folds, pooled) changed these detectors: tool error loop (precision 25% to 24%, recall 47% to 33%) and identical repeated calls (precision 39% to 60%, recall 69% to 69%). The rest did not change. Full table with intervals and the chosen thresholds: [results page](docs/results.md).
<!-- /gen:labels -->

On real traces the detectors raise far more false alarms than the scripted checks below show, and the clean-run line above is the number to compare.

### Why the numbers differ, with three example traces

- **`repeated_calls` still flags repeated shell commands on public runs.** Read-only built-ins such as scrolling and searching are now ignored, and an edit resets the counts of other tools. Run R061 still fires because it runs `ls -F sqlglot/dialects` six times through `bash`, which the converter cannot mark as read-only.
- **`context_overflow` now catches `exit_context` runs.** The public converter declares the documented Llama 3.1 context limit (131072 tokens). For a run whose harness exit status says `exit_context`, it marks the last model call as a `length` finish at that limit, so the detector fires. The labelers saw the same exit status, so this match is not independent of the labels.
- **`budget_exhaustion` "false alarms" on recorded runs.** Run R088 used 11,951 input and output tokens against a 6,000 token budget, and the detector said so. The labelers did not add tokens across calls, so they did not mark it. The labels are kept as they were. Whether re-sent input tokens should count toward a budget is a definition choice, and the other three flags were not checked one by one.

### Outside check: do flagged runs fail more often?

<!-- gen:outside -->
The public dataset (300 agent runs) records whether each run resolved its task. That flag was never shown to the labelers or the detectors.

| Group | Runs that resolved the task |
| --- | --- |
| Flagged by tracefault | 11/132 = 8.3% (4.7 to 14.3) |
| Not flagged | 44/168 = 26.2% (20.1 to 33.3) |

The dataset reports 85 runs that ended by exhausting context. `context_overflow` fired on 85 of them. The public converter declares the documented Llama 3.1 context limit (131072 tokens), and for an `exit_context` run it marks the last model call as a `length` finish at that limit. Source file `results/real-eval.json`.
<!-- /gen:outside -->

Flagged runs resolve far less often. This is an association, not proof that each flag is right. Long runs trip more detectors and also resolve less often, and the noisy detectors (repeated calls, tool error loop) supply many of the flags.

### Grouping failures

<!-- gen:embed -->
Cluster purity against the labels on 119 detector findings from real runs (several runs give more than one finding), run e3 of 2026-12-07, embedding model BAAI/bge-small-en-v1.5 (`results/embed-compare.json`).

| Method | Clusters | Purity, 95% CI |
| --- | --- | --- |
| Signature (shipped) | 94 | 116/119 = 97.5% (92.8 to 99.1) |
| Embedding | 94 | 115/119 = 96.6% (91.7 to 98.7) |
| Group by detector type | 5 | 96/119 = 80.7% (72.7 to 86.8) |
| Embedding, same cluster count | 5 | 83/119 = 69.7% (61.0 to 77.3) |
| One cluster (always the most common label) | 1 | 83/119 = 69.7% (61.0 to 77.3) |

Signature clusters are mostly singletons here (80 of 94), so high purity at that count says little, and the signature contains the failure type, which makes its score close to circular. At that count signature and embedding intervals overlap completely. At five clusters the embedding scores no better than putting everything in one cluster and is below grouping by detector type. The honest reading is no measurable difference from a weak test. Embeddings are not shipped because they added a download and showed no gain.
<!-- /gen:embed -->

## Scripted harness checks

The failures in this benchmark are planted by a generator. Real traces can fail in other ways. The generator and the rules were written by the same agent, so a high score here shows that the rules catch the faults as the generator plants them. It does not show how they do on your traces.

Clean traces carry benign noise on purpose, such as one retry after a tool error or two identical status polls.

<!-- gen:results -->
Run of 2026-12-04, model: none (rule detectors, synthetic traces), held-out seed 2026, file `results/final-seed2026.json`.
1600 traces: 1200 with one planted failure (150 per type) and 400 clean. Thresholds were tuned on seed 1 only (`results/tune-seed1.json`).

| Failure (planted by the generator) | Precision, 95% CI | Recall, 95% CI | TP / FP / FN |
| --- | --- | --- | --- |
| tool error loop | 150/154 = 97.4% (93.5 to 99.0) | 150/150 = 100.0% (97.5 to 100.0) | 150 / 4 / 0 |
| identical repeated calls | 150/168 = 89.3% (83.7 to 93.1) | 150/150 = 100.0% (97.5 to 100.0) | 150 / 18 / 0 |
| context overflow | 150/154 = 97.4% (93.5 to 99.0) | 150/150 = 100.0% (97.5 to 100.0) | 150 / 4 / 0 |
| wrong tool for the task | 93/96 = 96.9% (91.2 to 98.9) | 93/150 = 62.0% (54.0 to 69.4) | 93 / 3 / 57 |
| timeout | 150/151 = 99.3% (96.3 to 99.9) | 150/150 = 100.0% (97.5 to 100.0) | 150 / 1 / 0 |
| budget exhaustion | 149/149 = 100.0% (97.5 to 100.0) | 149/150 = 99.3% (96.3 to 99.9) | 149 / 0 / 1 |
| call to a tool that does not exist | 150/150 = 100.0% (97.5 to 100.0) | 150/150 = 100.0% (97.5 to 100.0) | 150 / 0 / 0 |
| handoff drops a required field | 150/150 = 100.0% (97.5 to 100.0) | 150/150 = 100.0% (97.5 to 100.0) | 150 / 0 / 0 |

Clean traces flagged by any detector: 6/400 = 1.5% (0.7 to 3.2).
Faulty traces flagged by any detector: 1142/1200 = 95.2% (93.8 to 96.2).
Clustering put 1172 findings into 402 signature clusters. Cluster purity (the share of a cluster's traces whose planted failure matches the cluster's type): 1142/1172 = 97.4% (96.4 to 98.2).

A second held-out run on seed 7 is in [docs/SECOND_SEED.md](docs/SECOND_SEED.md) (file `results/second-seed7.json`), because several rows sit near 100%.

Intervals are Wilson 95% score intervals over traces. A trace counts for a type when that detector fires anywhere in it.
<!-- /gen:results -->

The span pointer table, the benign noise settings and the alert trade-off are in [docs/results.md](docs/results.md).

## Before and after

<!-- gen:quality -->
Measured 2026-12-23 by `scripts/quality.py`, file `results/quality.json`.

| Signal | v0.1.0-rc1 | This release |
| --- | --- | --- |
| Tests | 131 | 304 |
| Line coverage | 94% | 91% |
| `mypy --strict` | not run | clean |
| Mutation score (loop and repeated-call detectors) | not run | 94.4% of 54 mutants |
| Real traces scanned | 0 | 300 recorded, 300 public |
<!-- /gen:quality -->

## Cost per task

<!-- gen:cost -->
Cost per task: $0.00. tracefault calls no model and no API.
The held-out bench (1600 traces, both converters, eight detectors and clustering) took 0.7 s on 1 core of an Intel(R) Xeon(R) Processor @ 2.30GHz (pinned with `taskset -c 0`), Python 3.11.18, on 2026-12-04. That is about 0.44 ms per trace.
<!-- /gen:cost -->

## Quick Start

You need Python 3.11 or newer and git. No key, no account and no network after the install.

```bash
git clone https://github.com/shreyas-tech7/tracefault.git
cd tracefault
./init.sh
.venv/bin/tracefault demo
.venv/bin/tracefault scan examples/otel_genai.json --html report.html
```

Output of the last command (exit code 1, because the example holds a tool error loop):

```text
FAIL tool_error_loop trace=4bf92f3577b34da6a3ce929d0e0e4736 span=00f067aa0ba90207: 3+ tool errors in a row on get_weather: ConnectionError: upstream returned 503
scanned 1 traces: 1 with findings, 1 findings in 1 clusters
     1  tool_error_loop | connectionerror: upstream returned N | get_weather > get_weather > get_weather
wrote report.html
```

Scan your own traces with `.venv/bin/tracefault scan FILES --html report.html`. Use `--fail-on` to fail CI on chosen types. See [docs/CLI.md](docs/CLI.md).

Exit codes:

| Code | Meaning |
| --- | --- |
| 0 | The scan finished and found no failure (or none of the types named in `--fail-on`) |
| 1 | The scan finished and found at least one failure |
| 2 | Usage error, a trace file that cannot be read or parsed, or an input with no spans |

To rebuild every number, see [docs/RUNBOOK.md](docs/RUNBOOK.md).

A results page that opens from disk is in [docs/index.html](docs/index.html). An example scan report is in [docs/report-example.html](docs/report-example.html). A real terminal session is in [docs/DEMO.md](docs/DEMO.md). Terms are defined in [docs/GLOSSARY.md](docs/GLOSSARY.md).

## Status, tests and upkeep

- **Status:** finished portfolio piece, in maintenance. CI runs on every push and pull request.
- **Test:** `./init.sh` installs, lints, checks links and runs every test offline. `.venv/bin/tracefault readme --check` confirms the generated blocks match the result files.
- **Deploy:** nothing to host. It is a command-line tool you install from the repo. Owner steps for a PyPI release are in [docs/HUMAN_STEPS.md](docs/HUMAN_STEPS.md).
- **Env vars, folders and issues:** no env vars (see [.env.example](.env.example)). Code is in `src/tracefault/`, tests in `tests/`, data in `examples/`, `results/`, `scripts/` and `docs/`. Known issues are in [Limits](#limits) and [BLOCKERS.md](docs/build/v2/BLOCKERS.md). Agent rules are in [AGENTS.md](AGENTS.md) and [RUNBOOK.md](RUNBOOK.md).

## Limits

- Real-model results come from two 3B models on a CPU and 240 public runs labeled by two copies of one model. Both are small, and neither is a frontier model.
- The benchmark failures come from a generator. The rules and the generator share assumptions, so these numbers are an upper bound for traces that look like the generated ones.
- Several detectors need limits that most tracers do not record today. Without `tracefault.tools.allowed`, the wrong tool detector skips the trace.
- The OTel GenAI conventions are at Development status. Field names can change. The pin is below the rules table.
- A red team of 13 evasive traces slipped past the detectors, and 3 cheap fixes now catch 3 more, while 9 still slip past thresholds or missing settings. See [docs/REDTEAM.md](docs/REDTEAM.md).
- Signature clustering splits failures that differ only in tool names. Clustering with small embeddings was measured and showed no gain over signatures on a weak test, so it is not shipped.
- Cost needs a price table you pass with `--prices`. tracefault ships no prices, because prices change.
- Live mode (`tracefault serve`) reads OTLP JSON only, keeps traces in memory and writes findings to a file. There is no database, no dashboard and no LLM judge. That is by design.
- The Langfuse and Phoenix importers follow the documented response shapes and were tested on invented samples, not on a live account.

## Part of the agent reliability stack

Five small repos by [the owner](https://github.com/shreyas-tech7), each answering one question about running agents:

| Repo | The question it answers |
| --- | --- |
| [agentqueue](https://github.com/shreyas-tech7/agentqueue) | How do I run agent jobs so a crash does not repeat paid calls or side effects? |
| [toolshape](https://github.com/shreyas-tech7/toolshape) | How should I shape tools so agents use them well? |
| [gatedmind](https://github.com/shreyas-tech7/gatedmind) | How do I keep answers inside what each person may read? |
| tracefault (this repo) | How do I find failed agent runs and group them by cause? |
| [calibra-eval](https://github.com/shreyas-tech7/calibra-eval) | How do I measure agents with judges that are checked first? |

## Related work

Langfuse, Arize Phoenix, LangSmith and AgentOps are tracing platforms, hosted or self-hosted, with dashboards and search. The MAST study offers a taxonomy of multi-agent failures ([arXiv 2503.13657](https://arxiv.org/abs/2503.13657)). The OpenTelemetry GenAI semantic conventions define the span format ([explainer](https://www.dash0.com/knowledge/opentelemetry-genai-semantic-conventions-explained)). tracefault is offline and file-based. It ships a planted-failure benchmark with measured detectors, and it fits in a CI step.

## How this was built

AI agents wrote most of the code under the owner's direction. The full brief is in [docs/build/BUILD_PROMPT.md](docs/build/BUILD_PROMPT.md). Choices for this release are in [docs/build/v2/DECISIONS.md](docs/build/v2/DECISIONS.md) and blockers in [docs/build/v2/BLOCKERS.md](docs/build/v2/BLOCKERS.md). The first build's notes are in [docs/build/v1/](docs/build/v1/DECISIONS.md). A study guide is in [docs/WALKTHROUGH.md](docs/WALKTHROUGH.md) and interview answers in [docs/INTERVIEW_QA.md](docs/INTERVIEW_QA.md).

Human checks, not done yet: listed in [docs/HUMAN_STEPS.md](docs/HUMAN_STEPS.md).

License: MIT. See [LICENSE](LICENSE).

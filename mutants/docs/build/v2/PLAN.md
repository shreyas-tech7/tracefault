# tracefault v0.2 implementation plan

> For agentic workers: use superpowers:executing-plans, inline, one feature at a time.

**Goal:** score the eight detectors on traces this repo did not generate, and ship v0.2.0.

**Architecture:** a stdlib-only ReAct agent (`src/tracefault/agent.py`) calls Ollama over urllib, uses an in-process seeded fake tool server, and exports internal-model traces (JSONL). A record/replay cache (`results/record/`, gzipped) makes every number reproducible offline. A public-dataset converter (`src/tracefault/public.py`) maps trajectory turns to spans. Labels are made by blind subagents and stored in `evals/cases.jsonl`. `tracefault evalreal` scores detectors against labels and `tracefault readme` renders the tables.

**Tech stack:** Python 3.11 stdlib, pytest, hypothesis, mutmut, mypy, Ollama and FastEmbed in Actions only, mkdocs-material, Pyodide.

**Spec:** `docs/build/v2/UPGRADE_PROMPT.md`, `docs/build/v2/SCOPE.md`.

## Global constraints
- Zero runtime dependencies in `src/`. Tests offline. Subprocess timeouts. No secrets. Actions pinned by SHA, least permissions.
- README numbers come from `results/` via `tracefault readme`.
- Gold labels never touch detector output or the model under test.

## Review focus
- Hostile trace text (HTML escape, control characters): existing tests, extend to the new converters.
- Cache key collisions in replay: key includes model, options and full message list.
- Empty or truncated gz files: converter raises `InputError`, never crashes.
- Labels that disagree with detector on "no failure": counted as FP/FN, never dropped.
- Missing limits on real traces (no `tracefault.*` attrs): agent writes them on the root span, converters for public data set them from documented defaults.

## Order (long lead first)
1. P01 agent + record workflow, push, let it run. 
2. P02 fetch workflow for the public sample; converter after the sample lands.
3. P03 labels once both sets exist. P04 evaluation and README.
4. P05, P07 while waiting. P06 embedding workflow.
5. S05 signals, S04 package, S06 docs, P08 demo, S07/S08/S09/S10/S11, S12 release check.

Each feature: failing test, least code, `./init.sh`, reviewer subagent on the diff, one commit.

## Assumptions
Listed in `DECISIONS.md`.

# AGENTS.md

tracefault reads agent traces and finds the runs that went wrong and why: tool error loops, identical repeated calls, context overflow, wrong tools, timeouts, blown budgets, calls to tools that do not exist and handoffs that drop a required field. It clusters the failures and writes a static HTML report. `tracefault scan` exits 1 on a finding, so it works in CI. Paired with `README.md`.

## Commands (all exist)

- `./init.sh`: venv, install, ruff, link check, all tests offline. Run before and after any change.
- `tracefault scan FILES [--html r.html] [--json r.json] [--fail-on a,b]`
- `tracefault generate --out DIR --seed N`, `tracefault tune`, `tracefault bench`, `tracefault demo`
- `tracefault readme [--check]`: writes the README number blocks and `docs/index.html`. Never type numbers into the README.

## Rules

- Standard library only in `src/`. Dev tools in the `dev` extra.
- Tests run offline (network guard in `tests/conftest.py`). Every subprocess has a timeout. Tests write only to temp folders.
- Every README number comes from a file under `results/` with date, model tag, seed and lane.
- Gold labels never come from detector output or from the model under test.
- Traces are untrusted input: escape in HTML, strip control characters in the terminal.
- No secrets in the repo. Run gitleaks before a commit.

## Layout

- `src/tracefault/`: model, convert, generate, detect, metrics, cluster, report, bench, readme, cli
- `tests/`, `scripts/`, `examples/`, `results/`, `evals/`, `docs/`
- `docs/build/v1/`, `docs/build/v2/`: build history and the v2 plan. Do not edit v1.

## Do not read or touch

`.venv/`, `graphify-out/`, `results/*.json` in full, `docs/build/v1/`.

Active upgrade: `docs/build/v2/UPGRADE_PROMPT.md`, progress in `docs/build/v2/PROGRESS.md`.

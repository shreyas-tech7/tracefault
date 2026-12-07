# AGENTS.md

Every agent (Claude Code, Cowork, Codex, Hermes) reads this file before it does anything.
Confirm with this first line in your reply: "Read AGENTS.md (version <date>)."

AGENT-RULES START (version 2026-11-30)
These are stand-in rules. The agents-kit installer replaces everything between the
START and END lines with the current shared rules. Do not edit this block by hand.

1. Do not ask questions. If something is not clear, write your assumption and continue.
2. Do not stop until you have a deliverable result.
3. Use free tools and free tiers only. Do not spend money.
4. Skip any step that needs a key, a sign-in or a payment. List it under "Manual steps".
5. Never commit secrets. Keys go in .env (git ignored). List every key in .env.example.
6. Ask before you delete files, rewrite history or change anything you cannot undo.
7. Write the least code that works. Test each step before the next step.
8. Record each real choice (stack, service, data model) in DECISIONS.md.
9. Keep README.md and PROJECT_CONTEXT.md true when setup or commands change.
10. End with a plain recap: what works, what is left, Manual steps.
AGENT-RULES END

## Project notes

Put rules that are only for this project below this line. The installer keeps them.

tracefault reads agent traces and finds the runs that went wrong and why: tool error loops, identical repeated calls, context overflow, wrong tools, timeouts, blown budgets, calls to tools that do not exist and handoffs that drop a required field. It clusters the failures and writes a static HTML report. `tracefault scan` exits 1 on a finding, so it works in CI. Paired with `README.md`.

### Commands (all exist)

- `./init.sh`: venv, install, ruff, link check, all tests offline. Run before and after any change.
- `tracefault scan FILES [--html r.html] [--json r.json] [--fail-on a,b]`
- `tracefault generate --out DIR --seed N`, `tracefault tune`, `tracefault bench`, `tracefault demo`
- `tracefault readme [--check]`: writes the README number blocks and `docs/index.html`. Never type numbers into the README.

### Rules

- Standard library only in `src/`. Dev tools in the `dev` extra.
- Tests run offline (network guard in `tests/conftest.py`). Every subprocess has a timeout. Tests write only to temp folders.
- Every README number comes from a file under `results/` with date, model tag, seed and lane.
- Gold labels never come from detector output or from the model under test.
- Traces are untrusted input: escape in HTML, strip control characters in the terminal.
- No secrets in the repo. Run gitleaks before a commit.

### Layout

- `src/tracefault/`: model, convert, generate, detect, metrics, cluster, report, bench, readme, cli
- `tests/`, `scripts/`, `examples/`, `results/`, `evals/`, `docs/`
- `docs/build/v1/`, `docs/build/v2/`: build history and the v2 plan. Do not edit v1.

### Do not read or touch

`.venv/`, `graphify-out/`, `results/*.json` in full, `docs/build/v1/`.

Active upgrade: `docs/build/v2/UPGRADE_PROMPT.md`, progress in `docs/build/v2/PROGRESS.md`.

- Docs use no em dashes, no dashes as punctuation and no semicolons. A test checks it.

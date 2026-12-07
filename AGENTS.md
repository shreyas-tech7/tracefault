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

- Read PROJECT_CONTEXT.md next, then PROGRESS.md, feature_list.json and DECISIONS.md.
- Run `./init.sh` before and after any change. It makes `.venv`, installs, lints, checks links and runs every test offline.
- Never type numbers into README.md or docs/index.html. Run `.venv/bin/tracefault readme` to write them from `results/`.
- Final numbers use seed 2026. Tuning uses seed 1 only. The bench refuses the tuning seed.
- Traces are untrusted input. Escape them in HTML and strip control characters in the terminal.
- Tests run offline, write only to temp folders and give every subprocess a timeout.
- Docs use no em dashes, no dashes as punctuation and no semicolons. A test checks it.

### Commands

| Job | Command |
| --- | --- |
| Install, lint, test | `./init.sh` |
| Lint only | `.venv/bin/ruff check src tests scripts && .venv/bin/ruff format --check src tests scripts` |
| Tests only | `.venv/bin/python -m pytest` |
| Build a wheel | `uv build` (or `python -m build`) |
| Generated files check | `.venv/bin/tracefault readme --check` |
| Demo | `.venv/bin/tracefault demo` |
| Scan traces | `.venv/bin/tracefault scan examples/simple.jsonl --html /tmp/r.html` |
| Benchmark | `.venv/bin/tracefault bench --seed 2026 --out /tmp/final.json` |

### Folder map

- `src/tracefault/`: the package (model, convert, generate, detect, metrics, cluster, report, bench, readme, cli).
- `tests/`: pytest suite with a network guard in `conftest.py`.
- `examples/`: one trace in both formats.
- `results/`: tune, final and second-seed result files. README numbers come only from here.
- `scripts/`: link checker and page makers.
- `docs/`: results page, example report, walkthrough, study kit, hand-off. `docs/build/` holds the original build prompt.

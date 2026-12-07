# Baseline: v0.1.0-rc1 (before)

Measured 2026-12-04 on `main` at 411a6f9 with real commands.

| Item | Value | Command |
| --- | --- | --- |
| Tests | 131 passed (the v1 notes say 74; they were never updated) | `.venv/bin/python -m pytest` |
| Line coverage on `src/tracefault` | 94% (1169 statements, 68 missed) | `pytest --cov=src/tracefault` |
| `ruff check` | clean | `./init.sh` |
| `mypy --strict` | not run in v1 | none |
| Mutation score | not run in v1 | none |
| CI badge | CI success on the last two runs, one earlier failure | `gh api .../actions/runs` |
| Dependencies | none (standard library only) | `pyproject.toml` |

## README headline numbers and their lane

Every number comes from `results/final-seed2026.json` (seed 2026) or `results/second-seed7.json`.
The lane for all of them is **scripted/synthetic**: traces come from `generate.py`, which shares
assumptions with the rules. Model: none. No real agent trace and no real model was involved.

| Number | v0.1 value |
| --- | --- |
| Precision range over 8 detectors (seed 2026) | 89.3% to 100.0% |
| Recall range over 8 detectors (seed 2026) | 62.0% to 100.0% (wrong_tool is the low one) |
| Clean traces flagged | 6/400 = 1.5% |
| Faulty traces flagged | 1142/1200 = 95.2% |
| Cluster purity | 1142/1172 = 97.4% |

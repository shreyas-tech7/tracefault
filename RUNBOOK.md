# Runbook

tracefault is a command-line tool. It reads trace files and writes reports. There is no server and no database.

## Start

```bash
./init.sh
source .venv/bin/activate
tracefault demo
tracefault scan examples/simple.jsonl --html /tmp/report.html
```

## Stop

Every command ends by itself. Press Ctrl+C to stop one early. Nothing is left running.

## Deploy

- The tool: people install it from the repo with `./init.sh` or `pip install -e .`.
- In CI: run `tracefault scan TRACES --fail-on TYPES`. It exits 1 on a finding.
- Publishing to PyPI is an owner step in docs/HUMAN_STEPS.md.

## Roll back

- A merged change on `main`: revert the merge commit with `git revert -m 1 <merge sha>` and open a PR.
- A detector change that moved the numbers: revert it, then run `.venv/bin/tracefault readme` so the README matches `results/` again.

## Check health

- `./init.sh` must end with `init.sh: all checks passed`.
- `.venv/bin/tracefault readme --check` must pass.
- `.venv/bin/tracefault demo` must generate traces, scan them and write a report.

## Rotate a key (owner steps)

tracefault reads no key. There is nothing to rotate.
If a future version adds one, name it in `.env.example`, keep it in a git ignored `.env` and add the rotation steps here.

## Common errors

| Error | What it means | Fix |
| --- | --- | --- |
| `tracefault: error: no spans found in the input` | The file holds no spans tracefault can read. | Use OTLP JSON or the JSON Lines format in `examples/`. |
| `tracefault: error: unknown type in --fail-on` | A failure type name is wrong. | Use the type names that `tracefault scan --help` lists. |
| `out of date: ...` from `readme --check` | Generated files do not match `results/`. | Run `.venv/bin/tracefault readme` and commit the result. |
| `seed 1 was used for tuning, pick another bench seed` | Seed 1 is the tuning seed. | Use seed 2026 or another held-out seed. |
| `ruff format --check` fails | Code is not formatted. | Run `.venv/bin/ruff format src tests scripts`. |

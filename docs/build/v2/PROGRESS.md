# v2 progress

Branch: `claude/tracefault-v0-2-upgrade-0tgiv0`

## Done (code and data)
- P01: agent, fake tool server, record/replay cache, `record` workflow. Run `r3-persistent-2026-12-04` (qwen2.5:3b and llama3.2:3b, 150 tasks each) is committed and replays offline to identical traces (`tests/test_record_replay.py`).
- P02: SWE-agent trajectory converter, 300-row sample from `nebius/SWE-agent-trajectories` (CC-BY-4.0, revision pinned in `docs/DATA.md`).
- P05: `--baseline`, span-level pointing accuracy, two-fault interference table (`results/extras-seed2026.json`).
- S05 partial: `mypy --strict src/` passes, hypothesis property tests.
- P03 in progress: labeling sample drawn (`evals/sample.json`, 80 record + 80 public), two blind labeler subagents running. Outputs go to the session scratchpad, then `tracefault label-merge`.

## Next
- Merge labels (needs an adjudicator for disagreements), then `tracefault evalreal` and README restructure (P04).
- P06 embedding clustering workflow, P07 action.yml, P08 Pyodide demo, S04 packaging, S05 rest (mutmut, CodeQL, Scorecard, Dependabot, pin CI actions), S06 docs, S07 writeup, S08 demo recording, S09 repo cleanup, S11, S12.

## Waiting on Actions
- none

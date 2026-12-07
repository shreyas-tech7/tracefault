Session: idle
# v2 progress

## Phases

| Phase | Name | State | Date |
| --- | --- | --- | --- |
| A | Real numbers (S01, P01, P02) | done | 2026-12-07 |
| B | Depth and outside check (S02, P03 to P06) | done | 2026-12-07 |
| C | Ship (P07 to P10, S03 to S10) | done | 2026-12-07 |
| D | Prove and polish (P11, S11, S12) | done | 2026-12-07 |

The newer prompt renumbered the P items and raised some bars (P02 at least 300 runs, P03 at least 200 labels), so `feature_list.json` was remapped on 2026-12-07. See DECISIONS.md.


Branch: `upgrade/v2` (it holds the merged older run from `claude/tracefault-v0-2-upgrade-0tgiv0`).

## Session of 2026-12-07 (this run)
- Phases B, C and D finished. Live mode checked against a stock Collector, importers, red team (4 of 13 caught after three fixes), reviewer fixes, outside check (10 of 10 pass), hand-off files.
- Waiting on Actions: CI on the last commit. Nothing else is open.

## Done (every item verified with a command, see `feature_list.json`)
- P01 to P08 and S01 to S12.
- Record run `r3-persistent-2026-12-04`, public sample, 160 blind labels, outside check, embedding comparison, mutation score, quality table.
- 0.2.0 packaging, pinned and hardened CI, release, Pages, CodeQL, Scorecard, Dependabot workflows.
- Docs site, browser demo, write-up, terminal recording, interview answers, issues 5 to 8.

## Resume run of 2026-12-05
- Merged `main` (newer prompt), which clears the conflict on pull request 4.
- Rerun of every feature step: S02 and S09 had slipped. Both fixed (Outside check heading, README down to 258 lines). Details in DECISIONS.md.
- S10 now links agentbook and calibra-eval.
- Release checks rerun: gitleaks, ruff S, actionlint, zizmor (offline, medium), mkdocs strict, build and twine check, link checker all pass.

## Waiting on Actions
- CI on the last commit. Scorecard and Pages run only after merge to `main`.
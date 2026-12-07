Session: running since 2026-12-07T14:29Z
# v2 progress

Branch: `claude/tracefault-v0-2-upgrade-0tgiv0`. Draft pull request: number 4.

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

# v2 progress

Branch: `claude/tracefault-v0-2-upgrade-0tgiv0`. Draft pull request: number 4.

## Done (every item verified with a command, see `feature_list.json` evidence)
- P01 to P08 and S01 to S11.
- Record run `r3-persistent-2026-12-04`, public sample, 160 blind labels, outside check, embedding comparison, mutation score, quality table.
- 0.2.0 packaging, pinned and hardened CI, release, Pages, CodeQL, Scorecard, Dependabot workflows.
- Docs site, browser demo, write-up, terminal recording, interview answers, issues 5 to 8.

## Left for S12
- Reviewer subagent result, then fix must-fix items.
- Outside-check subagent: clone to a temp folder, follow the README quickstart, check each Done-means item.
- Refresh `results/quality.json` and `tracefault readme`, final `./init.sh`, gitleaks full history, push, confirm with `git log origin/<branch> -1`.
- Final report.

## Waiting on Actions
- First CI run on the latest commit. Scorecard and Pages run only after merge to `main`.

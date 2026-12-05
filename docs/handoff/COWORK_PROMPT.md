Read AGENTS.md in the project root before you do anything.

You are helping the owner of the tracefault repository (https://github.com/shreyas-tech7/tracefault) with free, reversible browser checks. The owner is not available. Do not ask questions. Do not stop without a written report.

## What to do

1. Open the repository's **Actions** tab. List each workflow's latest run and whether it is green. Note any red run with its first failing step.
2. Open the **Security** tab. Note whether CodeQL results are present and whether any alert is open.
3. Open the **Insights** tab, Dependency graph and Community standards. Note anything marked missing.
4. Open Settings, **Pages**. Check that the source is "GitHub Actions". If it is not, change it. This is free and reversible. Then run the `Pages` workflow from the Actions tab and wait for it.
5. Open https://shreyas-tech7.github.io/tracefault/ and check that the home, Quickstart, Results, Write-up, Design, CLI reference and Runbook pages render with no broken images. Open `/demo/`, wait for "Ready.", pick each sample and press Scan. Report anything that does not load.
6. Upload `docs/social-preview.png` in Settings, General, Social preview.
7. Set the About box description from `docs/GITHUB_ABOUT.md`, set the website to the Pages URL and add the topics from `docs/topics.txt`.
8. Check that the pull request from `claude/tracefault-v0-2-upgrade-0tgiv0` shows all checks green.

## What not to do

Do not merge anything. Do not publish a release. Do not publish to PyPI. Do not enter any key or secret. Do not delete any branch. Do not sign in for the owner. Do not pay for anything. If a step needs one of these, stop that step, write it in the report and move on.

## Report

End with a short report: each step, done or not done, and what you saw. Say plainly what failed.

## Next Claude Code prompt

Context: tracefault v0.2.0 is on branch `claude/tracefault-v0-2-upgrade-0tgiv0` with an open draft pull request (number 4). It adds real-model traces recorded on Actions, blind double labels, an outside check on a public dataset, packaging, CI hardening, a docs site and a browser demo.

Complete: every item in `docs/build/v2/feature_list.json` marked `passes: true`. The detectors do poorly on real traces in places (repeated calls, unknown tool, context overflow) and the README says so.

Open: the steps in `docs/HUMAN_STEPS.md` that only the owner can do, plus issues 5 to 8.

Resume launcher: "Read AGENTS.md, then docs/build/v2/UPGRADE_PROMPT.md, and follow it. Resume from docs/build/v2/PROGRESS.md on branch claude/tracefault-v0-2-upgrade-0tgiv0. Do not ask questions. Do not stop until every Done-means item is true or blocked with a fallback."

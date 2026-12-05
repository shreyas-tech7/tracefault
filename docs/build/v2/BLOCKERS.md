# Blockers

No item is blocked. Three things could not be checked in this session, and each has a human step in `docs/HUMAN_STEPS.md`:

| What | Why | Fallback taken | Manual step |
| --- | --- | --- | --- |
| Pages deployment of the docs site and demo | Pages deploys from `main`, and the owner has to set the source to GitHub Actions | The site builds with `mkdocs build --strict`, and the demo was tested against a local copy in headless Chromium | HUMAN_STEPS 2 |
| OpenSSF Scorecard run | The Scorecard action runs on `main` only | The workflow is pinned and passes actionlint and zizmor | HUMAN_STEPS 3 |
| Lab repo links (agentbook, calibra-eval) | The session's proxy could only reach this repository | Linked from the README at the expected URLs, not opened | HUMAN_STEPS 9 |

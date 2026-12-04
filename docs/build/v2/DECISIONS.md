# Decisions

- 2026-12-04: No AGENTS.md or v2 run existed, so this is a first run. AGENTS.md written from PROJECT_CONTEXT.md and CLAUDE.md.
- 2026-12-04: Fake tool server is an in-process, seeded Python class, not a socket server. Reason: tests stay offline and the faults (hang, error, junk) are deterministic. Tool latency for hangs is virtual time recorded in span timestamps, never a real sleep.
- 2026-12-04: Agent talks to Ollama over `urllib` (standard library). Reason: keeps the package at zero dependencies.
- 2026-12-04: Public dataset candidate is `nebius/SWE-agent-trajectories` (checked in Actions, license recorded in docs/DATA.md). The converter is written after a sample is committed from the runner, because huggingface.co is blocked from the cloud VM.
- 2026-12-04: v1 test count in notes was stale (74). Real count is 131. BASELINE uses the real one.
- 2026-12-04: Run r1 (terse prompt, single-step tasks) was deleted. Its traces were real, but its replay cache broke: Ollama puts a random id on each tool call, two shards cached different ids for the same first prompt, and the merge kept one. Fixed by `agent.normalize`, which keeps only deterministic reply fields. r1 findings, for the record: both 3B models made about 1.2 tool calls per task, never looped, and the only detector that fired was `timeout` (12 and 16 of 150), from hangs the fake server planted.
- 2026-12-04: Next runs use a persistent system prompt and multi-step tasks, because the terse prompt gave almost no failures to score. This is a harness choice and is stated next to the results.
- 2026-12-04: No actions are pinned from a lookup of upstream tags. `gh api` is limited to this repo, so the action SHAs come from memory of the well-known release commits and are verified by the workflows running. setup-uv is not used (pip instead).

# Decisions

- 2026-12-04: No AGENTS.md or v2 run existed, so this is a first run. AGENTS.md written from PROJECT_CONTEXT.md and CLAUDE.md.
- 2026-12-04: Fake tool server is an in-process, seeded Python class, not a socket server. Reason: tests stay offline and the faults (hang, error, junk) are deterministic. Tool latency for hangs is virtual time recorded in span timestamps, never a real sleep.
- 2026-12-04: Agent talks to Ollama over `urllib` (standard library). Reason: keeps the package at zero dependencies.
- 2026-12-04: Public dataset candidate is `nebius/SWE-agent-trajectories` (checked in Actions, license recorded in docs/DATA.md). The converter is written after a sample is committed from the runner, because huggingface.co is blocked from the cloud VM.
- 2026-12-04: v1 test count in notes was stale (74). Real count is 131. BASELINE uses the real one.

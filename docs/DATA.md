# Data

## nebius/SWE-agent-trajectories

| Field | Value |
| --- | --- |
| Source | https://huggingface.co/datasets/nebius/SWE-agent-trajectories |
| License | cc-by-4.0 (read from the dataset card by the fetch run, `data/public/meta.json`) |
| Revision | `68195a1450865274106246d0d0296a1d6807b88e` |
| What it is | SWE-agent runs of Llama models on SWE-bench-style issues: system prompt, then alternating `ai` and `user` turns, plus exit status and a pass/fail target |
| How we sampled | `scripts/fetch_public.py` ran in Actions (`fetch-data` workflow). It read train shards in file order until it held 6,670 rows, shuffled them with seed 2026 and kept 300. |
| Caveat | The pool is the first shards of the train split, not the whole dataset. Rows are not a uniform draw from all 12 shards. |
| Changes | Strings are cut to 1,500 characters and turn lists to 60 turns, to keep the file small (1.5 MB). 92 of 300 runs hit the 60-turn cap. |
| Use | Redistribution of derived results is allowed by CC-BY-4.0 with attribution. The sample file `data/public/sample.jsonl.gz` is a derived, truncated copy. Credit: Nebius. |

The converter is `src/tracefault/public.py`. It maps turns to spans and states its choices in the module docstring.
Trajectory text is treated as data. Nothing in it is executed or followed.

## Our own agent traces

Made by `tracefault record` in the `record` workflow: a small ReAct agent with real open models
(Ollama) against an in-process fake tool server, on 150 seeded synthetic tasks. No private data.
Files: `results/record/<run_id>/`. See `docs/DESIGN.md`.

## Synthetic traces

Made by `tracefault generate` from a seed. No real data.

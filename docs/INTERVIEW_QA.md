# Interview questions and answers

Each answer points at the code and the results in this repo.

<!-- gen:qa -->
Numbers from `results/final-seed2026.json` (seed 2026, 2026-12-04):

- wrong tool recall: 93/150 = 62.0% (54.0 to 69.4), precision 93/96 = 96.9% (91.2 to 98.9)
- repeated calls precision: 150/168 = 89.3% (83.7 to 93.1)
- tool error loop precision: 150/154 = 97.4% (93.5 to 99.0)
- clean traces flagged by any detector: 6/400 = 1.5% (0.7 to 3.2)
- cluster purity: 1142/1172 = 97.4% (96.4 to 98.2) over 402 clusters
- time per trace: about 0.44 ms on one core
<!-- /gen:qa -->

<!-- gen:qareal -->
Real-trace numbers from `results/real-eval.json`, `results/record-summary.json`, `results/label-agreement.json`, `results/embed-compare.json` and `results/mutation.json` (run of 2026-12-07):

- record lane, llama3-2-3b: flagged 16/150 = 10.7% (6.7 to 16.6)
- record lane, qwen2-5-3b: flagged 37/150 = 24.7% (18.5 to 32.1)
- labelers: any-failure kappa 0.98 on 240 runs, 9 disagreements
- timeout precision 16/19 = 84.2% (62.4 to 94.5), recall 16/20 = 80.0% (58.4 to 91.9)
- repeated calls precision 13/47 = 27.7% (16.9 to 41.8)
- unknown tool precision 0/20 = 0.0% (0.0 to 16.1)
- context overflow recall 0/31 = 0.0% (0.0 to 11.0)
- clean real runs flagged: 31/180 = 17.2% (12.4 to 23.4)
- outside check, flagged runs resolved: 12/157 = 7.6% (4.4 to 12.9)
- outside check, unflagged runs resolved: 43/143 = 30.1% (23.2 to 38.0)
- clustering at five clusters: embedding 83/119 = 69.7% (61.0 to 77.3), by detector type 96/119 = 80.7% (72.7 to 86.8)
- mutation score: 51 of 54 mutants killed
<!-- /gen:qareal -->

**1. What does tracefault do, in one breath?**
It reads agent traces from files, runs eight rule detectors, groups the failures and writes a static report. `tracefault scan` exits 1 on a finding, so a CI job can fail on it (`src/tracefault/cli.py`, `cmd_scan`).

**2. What does each detector look for?**
All eight live in `src/tracefault/detect.py`. `tool_error_loop` counts tool errors in a row. `repeated_calls` counts identical successful calls. `context_overflow` looks for input near the context limit followed by truncation. `wrong_tool` counts calls to real tools that are off the task list. `timeout` compares a tool's duration with the declared timeout. `budget_exhaustion` sums tokens against the budget. `unknown_tool` checks calls against `gen_ai.tool.definitions`. `handoff_drop` checks a handoff payload for required fields.

**3. Why rules and not an LLM judge?**
The brief rules out an LLM in the loop. Rules are cheap, fast and repeatable. Each one has a threshold you can read and argue with. The cost per task is zero (the cost block in the README).

**4. How did you pick the thresholds?**
`tune` in `src/tracefault/bench.py` tries a small grid for each threshold on seed 1. It keeps the value with the best F1 for that failure type, and a tie keeps the default. The result is in `results/tune-seed1.json` and `src/tracefault/thresholds.json`.

**5. How do you know the thresholds did not overfit?**
The final numbers use seed 2026, which tuning never saw. `run_bench` refuses the tuning seed, and `test_bench_refuses_the_tuning_seed` proves it. A second seed, 7, gives a second check.

**6. Explain the precision and recall trade-off for alerts.**
A noisy alert gets muted, so precision matters. A missed failure costs you in production, so recall matters too. `wrong_tool` shows the trade. It waits for two off-task calls because clean runs sometimes make one exploratory call. That keeps precision high and costs recall (numbers at the top of this page). Setting it to one call would catch more and wake people for nothing more often.

**7. Why are traces untrusted input?**
A trace holds text that came from users, tools and models. A tool error can echo a web page. A prompt injection can put `<script>` in a span name. So `report.py` escapes every string with `esc`, the page holds no script, and its Content Security Policy blocks scripts. `test_report_escapes_all_trace_text` plants script tags and event handlers and checks the output. The terminal output goes through `clean` in `cli.py`, so ANSI escapes cannot rewrite the screen. The readers cap file size and text length and raise `InputError` on bad input.

**8. What does Development status mean for a standard?**
OpenTelemetry marks every `gen_ai.*` attribute as Development. That means names and meanings can change without a deprecation period. So `model.py` pins the version in `OTEL_VERSION`, and the README prints it. If the names move, the converter mapping in `convert.py` (`OP_TO_KIND` and `MAPPED`) is the one place to change.

**9. Why does a trace need declared limits?**
The conventions do not define a context limit, a token budget or a timeout. Without them, "near the limit" means nothing. tracefault reads its own `tracefault.*` attributes from the root span. When a limit is missing, the detector falls back to error text or skips. The generator leaves out one limit in a share of traces set by `MISSING_P` in `generate.py`, to measure that.

**10. How does the generator stop precision from being trivially perfect?**
Clean traces get benign noise in `_add_clean_noise`: a retry after an error, two status polls, rarely three, one exploratory call, slow calls in time, a context near the limit with no truncation. Those cases sit right next to the thresholds.

**11. How does clustering work?**
`signature` in `cluster.py` joins the failure type, the normalized error text and the last three tool names. `normalize` replaces numbers, hex ids and quoted values, so two runs that fail the same way with different ids share a signature. Purity against the planted truth is at the top of this page.

**12. What is the critical path and how do you compute it?**
It is the chain of spans that decided when the trace ended. `critical_path` in `metrics.py` walks back from the root's end: it takes the child that ended last, jumps to that child's start, takes the child that ended before that, and repeats inside each child. It uses a stack and a seen set, so a parent cycle or very deep nesting cannot hang it.

**13. What are the exit codes and why does 2 exist?**
0 means no findings. 1 means at least one finding. 2 means the input could not be used: a usage error, an unreadable file, bad JSON, or no spans at all. Keeping 2 apart from 1 lets CI tell "the agent failed" from "the export broke". `tests/test_cli.py` checks each code.

**14. What would you build next?**
Make the rules smarter on real traces. The two fixes I would try first are a tool name that understands shell commands in the public converter, and a `repeated_calls` rule that knows about retries and navigation. Then a human check of a sample of the labels. I would not tune any threshold on the real runs, because they are the evaluation set.

**15. What are the limits of these numbers?**
Three layers, kept apart in the README. The scripted numbers come from a generator written alongside the rules, so they are an upper bound. The record-lane numbers come from two small 3B models on a CPU running through a fake tool server, so they stress the detectors and say nothing about frontier models. The public lane is 300 runs of one agent family. Labels come from two copies of one model, so their agreement is optimistic.

**16. What did the real-model run show?**
The numbers block above has them. The same tool server produced very different failures for two models, so a detector that looks fine on one model can look different on another. Timeouts were the one clean win. `repeated_calls` never missed but raised many false alarms, and `unknown_tool` raised only false alarms on the public traces because the converter reads shell commands as tool names.

**17. How did you check the detectors without checking them against themselves?**
Gold labels never come from detector output or from the model under test. `label.py` renders each trace with no detector output and no resolved flag. It does show the harness exit status, which I count as a weakness for the context-overflow labels. Two labelers read each run alone. A third settles disagreements. Only then does `realeval.py` score the detectors. A test, `test_labels.py`, fails if a rendered sheet leaks a finding.

**18. What is the outside check and what does it prove?**
The public dataset records whether each run resolved its task. Nobody and nothing in the pipeline saw that field. The numbers block shows that flagged runs resolve much less often than unflagged ones, with intervals that do not overlap. It proves an association. It does not prove each flag is right, because long runs trip more detectors and also resolve less often.

**19. What was the hardest bug?**
Replay was not deterministic. Recorded Ollama replies carry ids and timestamps, so hashing a reply changed the cache key of the next step and replay raised `CacheMiss` or produced different span ids. The fix was to normalize replies before they enter the cache and to scope each key to its task. `test_record_replay.py` now replays every committed run and compares spans one by one.

**20. Why are the OTel GenAI conventions pinned, and what is the risk?**
Every `gen_ai.*` field is at Development status, so names can change without a deprecation period. `model.py` records the version the code was written against in `OTEL_VERSION`, and the README prints it. The real lane depends on this too: the agent and the public converter write `gen_ai.tool.call.arguments` and `gen_ai.tool.call.result`. If upstream renames them, the converters and the detectors that read them change, and the pin tells you which version the code matches.

**21. Why did embeddings not ship?**
I measured them. FastEmbed with a small bge model scored the same as the signature within the intervals, and at five clusters it scored no better than one cluster holding everything. The test is weak, because the signature contains the failure type. Shipping embeddings would add a model download for no shown gain. The numbers block shows the comparison.

**22. How do you know the tests test anything?**
Mutation testing on the two detectors that count things: the numbers block gives the kill count. The survivors are equivalent mutants, changes in a default that cannot change any output, and `results/mutation.json` says why for each. I also keep property tests with Hypothesis for the converters and the detectors, and `mypy --strict` runs in CI.

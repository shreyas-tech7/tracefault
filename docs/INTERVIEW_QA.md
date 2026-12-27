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
Real-trace numbers from `results/real-eval.json`, `results/record-summary.json`, `results/label-agreement.json`, `results/embed-compare.json` and `results/mutation.json` (run of 2026-12-27):

- record lane, llama3-2-3b: flagged 16/150 = 10.7% (6.7 to 16.6)
- record lane, qwen2-5-3b: flagged 37/150 = 24.7% (18.5 to 32.1)
- labelers: any-failure kappa 0.98 on 240 runs, 9 disagreements
- timeout precision 16/19 = 84.2% (62.4 to 94.5), recall 16/20 = 80.0% (58.4 to 91.9)
- repeated calls precision 9/23 = 39.1% (22.2 to 59.2)
- unknown tool precision none
- context overflow recall 31/31 = 100.0% (89.0 to 100.0)
- clean real runs flagged: 18/180 = 10.0% (6.4 to 15.3)
- outside check, flagged runs resolved: 11/132 = 8.3% (4.7 to 14.3)
- outside check, unflagged runs resolved: 44/168 = 26.2% (20.1 to 33.3)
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
Make the rules smarter on real traces. `repeated_calls` now ignores tools listed in `tracefault.tools.read_only` and resets the counts of other tools after a successful tool in `tracefault.tools.state_changing`, so navigation and retry after an edit no longer fire. The next fix I would try is a human check of a sample of the labels. The public converter records shell commands as calls to `bash`, so `unknown_tool` no longer raises false alarms on those traces. I would not tune any threshold on the real runs, because they are the evaluation set.

**15. What are the limits of these numbers?**
Three layers, kept apart in the README. The scripted numbers come from a generator written alongside the rules, so they are an upper bound. The record-lane numbers come from two small 3B models on a CPU running through a fake tool server, so they stress the detectors and say nothing about frontier models. The public lane is 300 runs of one agent family. Labels come from two copies of one model, so their agreement is optimistic.

**16. What did the real-model run show?**
The numbers block above has them. The same tool server produced very different failures for two models, so a detector that looks fine on one model can look different on another. Timeouts were the one clean win. `repeated_calls` found every labeled run but raised many false alarms, so it now ignores repeated read-only calls and resets after a state-changing call. `unknown_tool` raised only false alarms on the public traces because the converter read shell commands as tool names. The converter now records shell commands as calls to `bash`, so those false alarms are gone and the public lane reports no unknown-tool flags.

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

**23. How does live mode fit next to a team's existing Collector?**

`tracefault serve` is an OTLP over HTTP receiver that takes JSON. A team adds one `otlphttp` exporter with `encoding: json` to the Collector they already run and points it at the receiver. The assembler holds a trace until its root span has arrived and the trace has been quiet for a short settle time, then runs the same detectors as `tracefault scan`. The `collector` workflow proves the claim by sending the committed real traces through a stock Collector and failing if the findings differ from file mode in any way. The result is in `results/live-check.json`. The first run of that workflow failed because the Docker image would not start, which is why it now runs the pinned release binary after a checksum check.

**24. Why not trust the importers for Langfuse and Phoenix yet?**

They follow the response shapes in each tool's public docs, and the tests use invented samples built from those shapes plus fuzzing that feeds wrong values. That shows they never crash and map the fields as stated. It does not show they match every real account, because no live account was used. Neither tool records a context limit, a budget or a timeout, so the detectors that need one stay quiet unless an error text names the problem. `docs/IMPORTERS.md` lists the mapping.

**25. What did you learn from tuning on half the labeled runs and scoring on the other half?**

Tuning and scoring on the same labels flatters the rules. The split in `tracefault evalreal` tunes each threshold on one half, scores the other half, then swaps. The table is in `docs/results.md`. The point of the exercise is the gap between the two halves, and with this few labels the intervals are wide, so the honest reading is that the thresholds do not collapse on unseen runs, not that they are proven.

**26. What did the red team find?**

A fresh agent that had read only the README wrote 15 traces meant to slip past the detectors. At first only one planted failure was caught. Three cheap fixes followed: arguments compare as JSON so reordered keys match, `max_tokens` counts as truncation like `length`, and a prompt refused for its size counts as a context overflow. The benchmark and real-trace results did not change. The remaining misses are either thresholds working as designed or traces that omit the settings a detector needs. `docs/REDTEAM.md` has the table, and `tests/test_redteam.py` pins it.


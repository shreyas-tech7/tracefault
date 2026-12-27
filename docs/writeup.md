# What happened when we pointed tracefault at real agents

tracefault is a command line tool that reads agent traces and flags the runs that went wrong. Version 0.1 had a clean benchmark and a weakness we knew about: every failure in it was planted by a generator we wrote, and the detectors were written by the same hands. A high score there proved the rules do what we wrote them to do. It said nothing about traces we did not plant. Version 0.2 is our attempt to find out.

Every number below links to the file it came from. Small open models on a CPU are not frontier models, and we say so wherever it matters.

## How we got real traces

We used two sources and kept them apart.

The first is a record lane. We wrote a small tool-using agent and a fake tool server that fails on purpose: seeded errors, tools that hang in virtual time, junk output, and a few tools that fail on every call. Two open models, qwen2.5:3b and llama3.2:3b, ran 150 tasks each on a GitHub Actions CPU runner. The flag rates differ a lot. tracefault flagged [37 of 150 qwen runs and 16 of 150 llama runs](https://github.com/shreyas-tech7/tracefault/blob/main/results/record-summary.json), so the same tool server produces very different failures depending on who is driving.

The second is a public lane: 300 runs from an open dataset of agent trajectories, sampled with a fixed seed. Its license and revision are in [docs/DATA.md](DATA.md). It gave us real traces we did not generate, and a field we never showed to anyone: whether each run resolved its task. The labelers did see each run's harness exit status.

## Replay was the hardest bug

We committed a cache of every model reply, so anyone can replay a run offline and get the same traces. It did not work at first. Replay produced different span ids than the recording. The cause was small and annoying. Ollama replies carry ids and timestamps, so hashing a reply changed on every call, and the cache key for the next step changed with it. We now normalize replies before they enter the cache and scope each key to its task. A test replays every committed run and compares the spans one by one. Details are in the [decision log](https://github.com/shreyas-tech7/tracefault/blob/main/docs/build/v2/DECISIONS.md).

## Labels the detectors never saw

To score the detectors we needed gold labels that did not come from the detectors. Two labeler agents read 240 real runs, 120 recorded and 120 public, each alone and without any detector output. A third settled their disagreements. They disagreed on [9 runs, with any-failure kappa 0.98 and 96.2% exact agreement](https://github.com/shreyas-tech7/tracefault/blob/main/results/label-agreement.json).

That agreement is flattering and we know why. Both labelers are the same model, so their mistakes are correlated. We would trust a human second pair of eyes more, and we list that as a step for the owner.

## What the detectors did

Against those labels, the picture is mixed, and [the table is in the results file](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json).

- **[timeout](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json)** held up: 10 of 11 flags were right and it caught 10 of 12 real timeouts.
- **[repeated_calls](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json)** never missed (12 of 12) but only 12 of 29 flags were right. Agents scroll and re-run tests on purpose, and the rule cannot tell that from being stuck.
- **[tool_error_loop](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json)** was right on 4 of 19 flags and found 4 of 7 loops.
- **[unknown_tool](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json)** was wrong on all 12 flags. The public traces record shell commands, and the converter reads the first word as a tool name, so `curl` and `sudo` look like tools that do not exist.
- **[context_overflow](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json)** found all 31 runs the labelers marked. The public converter now declares the documented Llama 3.1 context limit and marks the last model call of an `exit_context` run as a `length` finish at that limit. The labelers leaned on the same harness exit status, so this match is not independent of that field.
- **[budget_exhaustion](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json)** raised 4 flags the labelers did not. The detector sums tokens across calls and the labelers did not. We checked one of the four, which is a plain case of the sum passing the budget, and kept the labels as they were.

The clean-run false alarm rate depends on the lane. [None of 68 clean recorded runs were flagged, and 16 of 52 clean public runs were](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json), against [6 of 400 on the scripted benchmark](https://github.com/shreyas-tech7/tracefault/blob/main/results/final-seed2026.json). The public lane shows how much the scripted number flatters the rules.

## An outside check

The dataset's resolved flag was never shown to the labelers or the detectors. Among runs tracefault flagged, [11 of 132 resolved (8.3%). Among runs it did not flag, 44 of 168 did (26.2%)](https://github.com/shreyas-tech7/tracefault/blob/main/results/real-eval.json). The intervals do not overlap. We read that as an association and nothing stronger. Long runs trip more detectors and also resolve less often, and some of the flags come from the noisy detectors above.

## Does a model help with grouping?

We expected small embeddings to cluster failures better than our signature, which is the failure type plus normalized error text plus the last three tool names. We ran FastEmbed with bge-small on the 75 findings from labeled runs. At the cluster count the signature produces, [signature purity was 72 of 75 and embedding purity 71 of 75](https://github.com/shreyas-tech7/tracefault/blob/main/results/embed-compare.json), with fully overlapping intervals. That count is almost all singletons, and the signature contains the failure type, so the test is weak. At five clusters the embedding managed 49 of 75, the same as one cluster holding everything, while grouping by detector type managed 58. We read that as no measurable gain, so tracefault ships without embeddings and without a model download.

## What we did to the code

Real traces exposed things the scripted lane could not. We added span-level scoring (does the finding point at the planted span?), a pairwise multi-fault benchmark, a baseline file so teams can accept known findings, and a GitHub Action with a job summary. For confidence in the code itself, we made `mypy --strict` pass, added property tests, and ran mutation testing on the two counting detectors: [51 of 54 mutants were killed](https://github.com/shreyas-tech7/tracefault/blob/main/results/mutation.json). The three survivors are equivalent mutants, changes that cannot alter any output.

## What is still open

The rules need work on real traces. The two fixes we would try first are a shell-command-aware tool name in the public converter and a retry-aware version of `repeated_calls`. We did not tune any threshold on the real runs, because they are our evaluation set. Tuning on them would make the next table meaningless. A human should also check a sample of our labels. Both are in the [list of proposals](https://github.com/shreyas-tech7/tracefault/blob/main/docs/PROPOSALS.md).

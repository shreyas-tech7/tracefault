# Design

tracefault is a small pipeline with one rule: nothing in it is a model. Models appear only upstream, where traces are made.

## Pipeline

```text
trace files (OTLP JSON, JSON Lines, gzip)
  -> converters           src/tracefault/convert.py, public.py
  -> internal model       model.py: Trace, Span (kind, tokens, error, tool, parent)
  -> eight detectors      detect.py: one function per failure type, thresholds in thresholds.json
  -> signature clusters   cluster.py
  -> metrics              metrics.py: cost, latency, critical path, retries
  -> report and exit code report.py, cli.py
```

Every stage takes plain data and returns plain data, so each one tests alone. The standard library is the only runtime dependency, which keeps the wheel small and the supply chain short.

## Detectors

Each detector is a function from a trace and a threshold table to findings. A finding names the span that shows the failure, so a reader can jump to it. The rules are written down next to the code and in the README table.

- Settings the OTel GenAI conventions do not define (context limit, token budget, timeout, allowed tools, read-only tools, state-changing tools) are tracefault attributes on the root span. When one is missing, a detector falls back to error text or skips the trace.
- Thresholds are tuned on one scripted seed and checked on other seeds. They were not tuned on any real trace.
- The `repeated_calls` and `tool_error_loop` rules are the two with mutation tests, because they carry the most counting logic.

## Two lanes of evidence

The scripted lane (`generate.py`) plants known failures. It tests that the rules do what they say. It cannot say how the rules behave on traces nobody planted, because the generator and the rules share assumptions.

The real lane has two sources:

1. **Record lane.** `agent.py` runs a small tool-using agent against an in-process fake tool server (seeded errors, virtual-time hangs, junk output, tools that fail every call). Real open models run it on an Actions runner. Each model call goes through a gzipped cache keyed by task scope, model, options, messages and tools. Replies are normalized first (ids and timestamps stripped), because replay was not byte-identical without that. Replay reads only the cache, so anyone can reproduce the committed traces offline.
2. **Public lane.** `public.py` converts rows of an open dataset of agent runs. Timing is synthetic and token counts are estimates, and the traces say so.

## Labels that cannot cheat

`label.py` renders a trace for a human or model reader without any detector output and without the dataset's resolved flag. It does show the harness exit status, so the context-overflow labels lean on that field. Two labelers read each run alone. A third settles disagreements. `realeval.py` then scores the detectors against those labels and, separately, checks flagged runs against the dataset's resolved flag, which no labeler saw. The resolved flag is the independent check. The exit status is not. Gold labels never come from detector output or from the model under test.

## Choices worth knowing

- **Static report, no server.** The report is one HTML file with inline SVG and no script, so it opens from an email or a CI artifact. All trace text is escaped.
- **Exit code 1 on a finding.** That makes the CLI a CI gate. `--fail-on` narrows it, `--baseline` accepts known findings.
- **Signature clustering, not embeddings.** A comparison on real runs (see the results page) showed no measurable gain from embeddings on a weak test, so no model download is needed.
- **Every README number comes from a file under `results/`.** `tracefault readme` writes the blocks, and a test fails if a number is typed by hand.

# Changelog

## Unreleased

- Public converter: SWE-agent built-in commands keep their tool name and shell commands are recorded as calls to `bash`, so `curl`, `sudo` and other shell programs no longer count as unknown tools (issue #5).
- Public converter: traces declare the documented Llama 3.1 context limit as `tracefault.context_limit`, and an `exit_context` run marks its last model call as a `length` finish at that limit, so `context_overflow` fires on those runs (issue #8).

## v0.2.0 (2026-12-07)

- Real-model lane: tasks run by two small open models on a GitHub Actions CPU runner, recorded to a gzipped cache and replayed offline, byte for byte (`tracefault record`, `record-merge`).
- Public lane: converter for the SWE-agent trajectories dataset (CC BY 4.0), 300 runs sampled with a fixed seed.
- Blind double labeling of 240 real runs with kappa, per-detector confusion tables with Wilson intervals, and an outside check against the dataset's own resolved flag (`label-prep`, `label-merge`, `evalreal`).
- Live mode: `tracefault serve` is an OTLP over HTTP (JSON) receiver that scores each trace when it finishes. It was checked against a stock OpenTelemetry Collector and matched file mode exactly on the committed real traces.
- Importers for Langfuse observation exports and Arize Phoenix span exports, read by `tracefault scan` (`--format auto|langfuse|phoenix`).
- Tuned on half the labeled runs and scored on the other half, with the table in `docs/results.md`.
- Red-team set of 15 traces in `evals/redteam/`, and three detector fixes it led to: repeated calls compare arguments as JSON, `max_tokens` counts as truncation and a prompt refused for its size is a context overflow.
- Label agreement is `n/a` instead of 1.00 when both labelers never use a label.
- Span-level pointing accuracy and a multi-fault interference table (`bench-extras`).
- Embedding vs signature clustering comparison. Embeddings showed no measurable gain, so they are not shipped.
- `--baseline`, `--write-baseline` and `--markdown` on `scan`, a composite GitHub Action (`action.yml`) with a job summary.
- Engineering: `mypy --strict` clean, property tests with Hypothesis, mutation testing on the loop and repeated-call detectors, coverage floor in CI, wheel build and fresh-venv install smoke test.
- Supply chain: all actions pinned by commit SHA, least-privilege tokens, CodeQL, OpenSSF Scorecard, Dependabot, pip-audit, zizmor and actionlint in CI, release workflow with optional trusted PyPI publishing.
- README now leads with real-model results. The scripted benchmark moved to its own section.
- Repo hygiene: v1 build notes moved to `docs/build/v1/`, no personal names in files, SECURITY.md and CITATION.cff added.

## v0.1.0-rc1 (2026-11-21)

Release commit: 2990d44294cc605792705758c3e0cdbc1ff3b1ab (pre-release tag v0.1.0-rc1 goes on this commit).

- Converters for OTLP JSON with GenAI attributes and for JSON Lines, into one internal model.
- Seeded trace generator with eight planted failure types and ground truth.
- Eight rule detectors with stated thresholds, tuned on seed 1.
- Metrics per trace: tokens, cost from a price table, latency, critical path, retries.
- Signature clustering of failures.
- Static HTML report with inline SVG waterfalls. All trace text is escaped and the page holds no script.
- `tracefault scan` with exit codes 0, 1 and 2.
- Benchmark on held-out seed 2026 with precision and recall per type, plus a second seed.

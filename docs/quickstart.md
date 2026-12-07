# Quickstart

You need Python 3.11 or newer. No account, no key and no network after the install.

```bash
pip install tracefault              # or: git clone the repo and run ./init.sh
tracefault demo                     # generate 20 traces, scan them, write a report
tracefault scan my-traces/*.jsonl --html report.html --json findings.json
echo $?                             # 1 when a failure was found
```

Only fail CI on some types:

```bash
tracefault scan export.json --fail-on tool_error_loop,timeout
```

Accept known findings and fail only on new ones:

```bash
tracefault scan traces/*.jsonl --write-baseline baseline.json
tracefault scan traces/*.jsonl --baseline baseline.json
```

## In GitHub Actions

```yaml
- uses: shreyas-tech7/tracefault@main
  with:
    files: traces/*.jsonl
```

The action writes a markdown summary to the job page. See `action.yml` for the inputs. Once `v0.2.0` is released, pin the action to that tag or to a commit SHA instead of `@main`.

## What your traces need

Spans in OTLP JSON or JSON Lines with the `gen_ai.*` attributes. Add `tracefault.context_limit`, `tracefault.budget_tokens`, `tracefault.timeout_s` and `tracefault.tools.allowed` to the root span so the matching detectors can fire. See [Design](DESIGN.md).

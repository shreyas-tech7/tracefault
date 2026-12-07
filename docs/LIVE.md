# Live mode

`tracefault serve` is an OTLP HTTP receiver. It scores each trace when it finishes and appends the findings to a JSON Lines file.

```bash
tracefault serve --out findings.jsonl            # listens on 127.0.0.1:4318
```

Point an OpenTelemetry Collector at it. The receiver reads OTLP JSON, so set `encoding: json` on the exporter:

```yaml
exporters:
  otlphttp:
    endpoint: http://127.0.0.1:4318
    encoding: json
    compression: none
```

`collector/config.yaml` is a full example. It reads the committed traces from a file and forwards them.

## When a trace counts as finished

Spans arrive in batches, and one trace can be spread over several. A trace is scored when its root span has arrived and no new span has come for `--settle` seconds (default 1), or when nothing has come for `--idle` seconds (default 10). On shutdown every trace still waiting is scored.

## Output

One line per finding: `type`, `trace_id`, `span_id`, `message` and `scored_at`. `GET /stats` returns the counts so far and `GET /healthz` returns 200. With `--stats FILE` the counts are written when the server stops.

## Limits and safety

- Only JSON is read. A protobuf body gets 415, because decoding it needs a dependency and `src/` uses the standard library only.
- The receiver has no sign-in, so it binds to this machine unless you pass `--allow-public`. Put it behind your own proxy if you do.
- Bodies over 16 MB are refused, before and after gzip. At most 5,000 traces and 20,000 spans per trace wait in memory. Past that the receiver answers 429.

## Checked against file mode

The `collector` workflow sends the committed real traces through a stock Collector (the contrib release binary, version pinned and checked against the published sha256) into `tracefault serve`. `scripts/check_live.py` then compares the findings with `tracefault scan` on the same files and fails on any difference. The latest result is `results/live-check.json`.

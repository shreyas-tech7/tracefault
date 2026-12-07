# Importing from Langfuse and Phoenix

`tracefault scan` reads exports from Langfuse and Arize Phoenix. It detects the format, or you can name it:

```bash
tracefault scan langfuse-observations.json            # auto
tracefault scan --format phoenix phoenix-spans.json
```

The sample files in `examples/` follow the response shapes in each tool's public docs. They hold invented runs.

## Langfuse

Export the observations: `GET /api/public/v2/observations` returns `{"data": [...], "meta": {...}}`. Ask for the field groups `core`, `basic`, `io`, `model` and `usage`. A single trace fetched with its observations (`{"id": ..., "observations": [...]}`) also works.

A trace list that holds only observation ids cannot be read, because the spans are not in it. The error says so.

| Langfuse | Internal span |
| --- | --- |
| `GENERATION`, `EMBEDDING` | model call |
| `TOOL` | tool call, named by `name` |
| `AGENT` | agent span |
| `SPAN`, `EVENT`, `CHAIN`, `RETRIEVER` and the rest | other |
| `level: ERROR` | error, with `statusMessage` as its text |
| `usageDetails.input`, `.output` | input and output tokens |
| `input`, `output` | tool arguments and result |

## Phoenix

Export the spans: `GET /v1/projects/{project}/spans` returns `{"data": [...], "next_cursor": ...}`. A bare list of spans, `{"spans": [...]}` and one span per line also work. Attributes may be nested or dotted (`llm.token_count.prompt`).

| Phoenix | Internal span |
| --- | --- |
| `LLM`, `EMBEDDING` | model call |
| `TOOL` | tool call, named by `tool.name` or the span name |
| `AGENT` | agent span |
| everything else | other |
| `status_code: ERROR` | error, with `status_message` or `exception.message` as its text |
| `llm.token_count.prompt`, `.completion` | input and output tokens |
| `input.value`, `output.value` | tool arguments and result |

Times may be ISO 8601 strings or numbers in seconds, milliseconds, microseconds or nanoseconds.

## What stays quiet

Neither tool records a context limit, a token budget or a timeout. `context_overflow`, `budget_exhaustion` and the numeric part of `timeout` need those, so they only fire when the text of an error names the problem. `tool_error_loop`, `repeated_calls` and `unknown_tool` work as they do on any other input.

Exports are untrusted input. A bad value stops the scan with a message that names the file and the record.

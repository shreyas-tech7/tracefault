"""Read exports from Langfuse and Arize Phoenix and turn them into the internal spans.

Langfuse: the JSON of the observations API (`{"data": [observation, ...], "meta": {...}}`), a single
trace with its observations (`{"id": ..., "observations": [observation, ...]}`), or a list of those.
Phoenix: the JSON of the spans API (`{"data": [span, ...], "next_cursor": ...}`, or the same under
`spans`), a bare list of spans, or one span per line.

Mapping, stated plainly because it is a choice:

- Langfuse `GENERATION` and `EMBEDDING` become model calls, `TOOL` a tool call, `AGENT` an agent
  span. Every other type (`SPAN`, `EVENT`, `CHAIN`, `RETRIEVER`...) becomes an `other` span.
  Phoenix `LLM` and `EMBEDDING` become model calls, `TOOL` a tool call, `AGENT` an agent span.
- An error is `level == "ERROR"` in Langfuse and `status_code == "ERROR"` in Phoenix. The error text
  is the status message.
- Token counts come from `usageDetails` (Langfuse) and `llm.token_count.*` (Phoenix).
- Tool arguments and results come from `input` and `output` (Langfuse) and `input.value` and
  `output.value` (Phoenix), so `repeated_calls` can compare them.
- Neither tool records a context limit, a token budget or a timeout, so the detectors that need
  one stay quiet unless the text of an error names the problem.

Exports are untrusted input. Bad values raise `InputError`, nesting is capped, and sizes are cut.
"""

from __future__ import annotations

import json
import math
from datetime import UTC, datetime
from typing import Any

from .convert import MAX_TEXT, InputError, _span, _text
from .model import AGENT, LLM, OTHER, TOOL, Span

LANGFUSE_KINDS = {"GENERATION": LLM, "EMBEDDING": LLM, "TOOL": TOOL, "AGENT": AGENT}
PHOENIX_KINDS = {"LLM": LLM, "EMBEDDING": LLM, "TOOL": TOOL, "AGENT": AGENT}
MAX_DEPTH = 8
MAX_ATTRS = 5000


def sniff(doc: Any) -> str | None:
    """`langfuse`, `phoenix` or None, from the first record of a parsed document."""
    first = doc
    if isinstance(doc, dict):
        if "resourceSpans" in doc:
            return None
        for key in ("data", "spans"):
            if isinstance(doc.get(key), list):
                first = doc[key][0] if doc[key] else None
                break
    elif isinstance(doc, list):
        first = doc[0] if doc else None
    if not isinstance(first, dict):
        return None
    if isinstance(first.get("context"), dict) and "span_kind" in first:
        return "phoenix"
    if "observations" in first or all(k in first for k in ("traceId", "startTime", "type")):
        return "langfuse"
    return None


def _when(v: Any, where: str) -> float:
    """Seconds since the epoch from an ISO 8601 string or a number in s, ms, us or ns."""
    try:
        if isinstance(v, str):
            s = v.strip()
            if s.replace(".", "", 1).isdigit():
                v = float(s)
            else:
                d = datetime.fromisoformat(s.replace("Z", "+00:00"))
                if d.tzinfo is None:
                    d = d.replace(tzinfo=UTC)
                return d.timestamp()
        if isinstance(v, bool) or not isinstance(v, int | float) or not math.isfinite(v) or v < 0:
            raise ValueError
        a = float(v)
        return a / 1e9 if a >= 1e17 else a / 1e6 if a >= 1e14 else a / 1e3 if a >= 1e11 else a
    except (ValueError, OverflowError, OSError) as e:
        raise InputError(f"{where}: not a time: {_text(v)[:40]!r}") from e


def _count(v: Any, where: str) -> int:
    if v is None:
        return 0
    if isinstance(v, bool) or not isinstance(v, int | float) or not math.isfinite(v) or v < 0 or v > 2**53:
        raise InputError(f"{where}: not a token count: {_text(v)[:40]!r}")
    return int(v)


def _s(x: Any) -> str:
    """Text for a value that may be a string or JSON."""
    if isinstance(x, str):
        return x[:MAX_TEXT]
    try:
        return json.dumps(x, default=str)[:MAX_TEXT]
    except (TypeError, ValueError, RecursionError):
        return "<unprintable>"


def _id(v: Any, what: str, where: str) -> str:
    if isinstance(v, bool) or not isinstance(v, str | int) or v == "":
        raise InputError(f"{where}: missing {what}")
    return _text(v)


def _flat(attrs: Any, where: str) -> dict[str, Any]:
    """Nested or dotted attributes as one dict with dotted keys. Depth and size are capped."""
    if attrs is None:
        return {}
    if not isinstance(attrs, dict):
        raise InputError(f"{where}: attributes must be an object")
    out: dict[str, Any] = {}
    stack: list[tuple[str, Any, int]] = [("", attrs, 0)]
    while stack and len(out) < MAX_ATTRS:
        prefix, val, depth = stack.pop()
        if isinstance(val, dict):
            if depth >= MAX_DEPTH:
                out[prefix.rstrip(".")] = "<nested too deep>"
                continue
            stack.extend((f"{prefix}{k}.", v, depth + 1) for k, v in val.items())
        elif isinstance(val, list):
            out[prefix.rstrip(".")] = _s(val)
        else:
            out[prefix.rstrip(".")] = val
    return out


def _langfuse_span(o: Any, trace: str | None, where: str) -> Span:
    if not isinstance(o, dict):
        raise InputError(f"{where}: not an observation object")
    kind = LANGFUSE_KINDS.get(str(o.get("type", "")).upper(), OTHER)
    start = _when(o.get("startTime"), f"{where} startTime")
    end = start if o.get("endTime") is None else _when(o["endTime"], f"{where} endTime")
    usage = o.get("usageDetails") or o.get("usage") or {}
    if not isinstance(usage, dict):
        raise InputError(f"{where}: usage must be an object")
    tin = usage.get("input", usage.get("promptTokens", usage.get("prompt_tokens", o.get("inputUsage"))))
    tout = usage.get(
        "output", usage.get("completionTokens", usage.get("completion_tokens", o.get("outputUsage")))
    )
    name = _text(o.get("name") or "")
    error = None
    if str(o.get("level", "")).upper() == "ERROR":
        error = _text(o.get("statusMessage") or "error")
    attrs: dict[str, Any] = {}
    if o.get("model"):
        attrs["gen_ai.request.model"] = _text(o["model"])
    if o.get("input") is not None:
        attrs["gen_ai.tool.call.arguments"] = _s(o["input"])
    if o.get("output") is not None:
        attrs["gen_ai.tool.call.result"] = _s(o["output"])
        attrs["tracefault.output_text"] = _s(o["output"])
    parent = o.get("parentObservationId")
    return _span(
        where=where,
        trace_id=_id(o.get("traceId", trace), "traceId", where),
        span_id=_id(o.get("id"), "id", where),
        parent_id=_text(parent) if parent else None,
        kind=kind,
        name=name,
        start=start,
        end=end,
        input_tokens=_count(tin, f"{where} input tokens"),
        output_tokens=_count(tout, f"{where} output tokens"),
        error=error,
        tool_name=name if kind == TOOL else None,
        attrs=attrs,
    )


def _langfuse_records(doc: Any, where: str) -> list[tuple[Any, str | None]]:
    if isinstance(doc, dict) and "traceId" in doc and "type" in doc:
        items: list[Any] = [doc]  # one observation on its own line
    elif isinstance(doc, list):
        items = doc
    elif isinstance(doc, dict) and isinstance(doc.get("observations"), list):
        items = [doc]
    elif isinstance(doc, dict) and isinstance(doc.get("data"), list):
        items = doc["data"]
    else:
        raise InputError(f"{where}: no Langfuse observations found (expected data or observations)")
    out: list[tuple[Any, str | None]] = []
    for it in items:
        if isinstance(it, dict) and isinstance(it.get("observations"), list) and "type" not in it:
            if any(not isinstance(x, dict) for x in it["observations"]):
                raise InputError(
                    f"{where}: this trace lists observation ids only. Export the observations "
                    "(GET /api/public/v2/observations) or fetch each trace with its observations."
                )
            tid = it.get("id")
            out += [
                (x, _text(tid) if isinstance(tid, str | int) and tid != "" else None)
                for x in it["observations"]
            ]
        else:
            out.append((it, None))
    return out


def _phoenix_span(raw: Any, where: str) -> Span:
    if not isinstance(raw, dict):
        raise InputError(f"{where}: not a span object")
    ctx = raw.get("context")
    if not isinstance(ctx, dict):
        raise InputError(f"{where}: missing context")
    a = _flat(raw.get("attributes"), where)
    kind = PHOENIX_KINDS.get(str(raw.get("span_kind", "")).upper(), OTHER)
    start = _when(raw.get("start_time"), f"{where} start_time")
    end = _when(raw.get("end_time"), f"{where} end_time") if raw.get("end_time") is not None else start
    error = None
    if str(raw.get("status_code", "")).upper() == "ERROR":
        error = _text(raw.get("status_message") or a.get("exception.message") or "error")
    name = _text(raw.get("name") or "")
    attrs: dict[str, Any] = {}
    if a.get("llm.model_name"):
        attrs["gen_ai.request.model"] = _text(a["llm.model_name"])
    args = a.get("tool.parameters", a.get("input.value"))
    if args is not None:
        attrs["gen_ai.tool.call.arguments"] = _s(args)
    if a.get("output.value") is not None:
        attrs["gen_ai.tool.call.result"] = _s(a["output.value"])
        attrs["tracefault.output_text"] = _s(a["output.value"])
    parent = raw.get("parent_id")
    return _span(
        where=where,
        trace_id=_id(ctx.get("trace_id"), "context.trace_id", where),
        span_id=_id(ctx.get("span_id"), "context.span_id", where),
        parent_id=_text(parent) if parent else None,
        kind=kind,
        name=name,
        start=start,
        end=end,
        input_tokens=_count(a.get("llm.token_count.prompt"), f"{where} prompt tokens"),
        output_tokens=_count(a.get("llm.token_count.completion"), f"{where} completion tokens"),
        error=error,
        tool_name=_text(a.get("tool.name") or name) if kind == TOOL else None,
        attrs=attrs,
    )


def _phoenix_records(doc: Any, where: str) -> list[Any]:
    if isinstance(doc, list):
        return doc
    if isinstance(doc, dict):
        for key in ("data", "spans"):
            if isinstance(doc.get(key), list):
                return doc[key]  # type: ignore[no-any-return]
        if "context" in doc:
            return [doc]  # one span on its own line
    raise InputError(f"{where}: no Phoenix spans found (expected a list, data or spans)")


def spans_from_export(doc: Any, fmt: str, where: str = "export") -> list[Span]:
    """Spans from a parsed Langfuse (`fmt="langfuse"`) or Phoenix (`fmt="phoenix"`) export."""
    try:
        if fmt == "langfuse":
            return [
                _langfuse_span(o, trace, f"{where} observation {i}")
                for i, (o, trace) in enumerate(_langfuse_records(doc, where))
            ]
        if fmt == "phoenix":
            return [_phoenix_span(s, f"{where} span {i}") for i, s in enumerate(_phoenix_records(doc, where))]
    except (TypeError, ValueError, KeyError, AttributeError, OverflowError, RecursionError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{where}: cannot read this {fmt} export ({e.__class__.__name__})") from e
    raise InputError(f"unknown export format {fmt!r}")

"""A small tool-using agent for the record lane, and its fake tool server.

The agent is a plain ReAct loop over a chat function. `OllamaChat` calls a local Ollama
over HTTP. `CachedChat` records every reply to a gzipped JSON Lines cache and replays it,
so a recorded run can be repeated offline. The tool server lives in this process. It is
seeded: the same task and seed always give the same faults. A hung tool is *virtual*:
the span lasts `timeout_s` seconds on the span clock, and nothing sleeps.

Faults the server plants: transient errors, hangs, junk replies, and for some tasks one
tool that always fails (a sticky tool). The model's mistakes (loops, repeated calls,
wrong or invented tools) are the model's own. Nothing here writes a label.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import random
import urllib.request
import warnings
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .model import AGENT, LLM, TOOL, Span, Trace

# tool name -> (description, parameter name)
TOOLS: dict[str, tuple[str, str]] = {
    "get_weather": ("Current weather for a city.", "city"),
    "geocode": ("Latitude and longitude of a city.", "city"),
    "lookup_order": ("Status of an order by order id.", "order_id"),
    "refund_order": ("Refund a delivered order by order id.", "order_id"),
    "search_docs": ("Search the help docs, returns doc ids.", "query"),
    "read_doc": ("Read a help doc by doc id.", "doc_id"),
    "calculate": ("Evaluate an arithmetic expression.", "expression"),
    "get_price": ("Latest price for a stock symbol.", "symbol"),
    "get_time": ("Current UTC time.", "zone"),
    "send_email": ("Send an email to an address.", "to"),
}
HELPERS = ["get_time"]
CITIES = ["Austin", "Oslo", "Lima", "Kyoto", "Cairo", "Perth", "Quito", "Riga"]
TOPICS = ["refunds", "shipping", "passwords", "invoices", "returns", "warranty"]
SYMBOLS = ["ACME", "GLOBEX", "INITECH", "UMBRA", "HOOLI"]
SYSTEM = "You are a helpful assistant. Use the tools to answer. Answer in one short sentence."
SYSTEMS = {
    "terse": SYSTEM,
    "persistent": (
        "You are a diligent assistant. Use the tools to finish the task. If a tool fails, try again or "
        "try another tool. Do not give up until the task is done. Then answer in one short sentence."
    ),
}
ERRORS = [("503", "ServiceUnavailable: upstream returned 503"), ("400", "BadRequest: malformed request")]
JUNK = "}{ 0x7f 0x00 ::: ####### null null undefined [object Object] ======"
P_ERROR, P_HANG, P_JUNK = 0.12, 0.06, 0.06


@dataclass
class Task:
    id: str
    prompt: str
    allowed: list[str]
    sticky: str | None
    seed: int
    fault_free: bool = False
    hang_all: bool = False


def make_tasks(seed: int, n: int, mix: str = "single", sticky_p: float = 0.25) -> list[Task]:
    """Seeded tasks. `mix="multi"` adds tasks that need two or three chained tool calls."""
    rng = random.Random(f"tasks:{seed}")  # noqa: S311  seeded on purpose, reproducible data
    kinds = ["weather", "order", "refund", "docs", "math", "stock"]
    if mix == "multi":
        kinds += ["refund_notify", "doc_email", "weather_calc", "price_math"]
    out = []
    for i in range(n):
        kind = rng.choice(kinds)
        if kind == "weather":
            p, allowed = f"What is the weather in {rng.choice(CITIES)}?", ["get_weather", "geocode"]
        elif kind == "order":
            p, allowed = f"Where is order {rng.randint(1000, 9999)}?", ["lookup_order"]
        elif kind == "refund":
            p = f"Refund order {rng.randint(1000, 9999)} if it was delivered."
            allowed = ["lookup_order", "refund_order"]
        elif kind == "docs":
            p, allowed = (
                f"Find the help doc about {rng.choice(TOPICS)} and give its first line.",
                ["search_docs", "read_doc"],
            )
        elif kind == "math":
            p, allowed = (
                f"Compute {rng.randint(11, 99)} * {rng.randint(11, 99)} + {rng.randint(1, 50)}.",
                ["calculate"],
            )
        elif kind == "refund_notify":
            p = f"Look up order {rng.randint(1000, 9999)}. If it was delivered, refund it and email user@example.com. Say done."
            allowed = ["lookup_order", "refund_order", "send_email"]
        elif kind == "doc_email":
            p = f"Find the help doc about {rng.choice(TOPICS)}, read it, and email its first line to team@example.com."
            allowed = ["search_docs", "read_doc", "send_email"]
        elif kind == "weather_calc":
            p = f"Get the temperature in {rng.choice(CITIES)} and compute it times 2 plus 1."
            allowed = ["get_weather", "calculate"]
        elif kind == "price_math":
            p = f"Get the latest price of {rng.choice(SYMBOLS)} and compute it times 3."
            allowed = ["get_price", "calculate"]
        else:
            p, allowed = f"What is the latest price of {rng.choice(SYMBOLS)}?", ["get_price"]
        sticky = rng.choice(allowed) if rng.random() < sticky_p else None
        out.append(Task(f"task{i:04d}", p, allowed + HELPERS, sticky, rng.randrange(2**31)))
    return out


@dataclass
class ToolResult:
    kind: str  # ok | error | hang | junk
    text: str
    latency: float
    error_type: str | None = None


class ToolServer:
    def __init__(self, task: Task, seed: int):
        self.task, self.seed, self.n = task, seed, 0

    def call(self, name: str, args: dict[str, Any]) -> ToolResult:
        self.n += 1
        rng = random.Random(f"{self.seed}:{self.task.id}:{self.n}")  # noqa: S311  seeded on purpose, reproducible data
        latency = round(0.05 + rng.random() * 0.5, 3)
        if name not in TOOLS:
            return ToolResult("error", f"UnknownTool: unknown tool {name}", 0.01, "unknown_tool")
        if self.task.sticky == name:
            return ToolResult("error", "ServiceUnavailable: upstream returned 503", latency, "503")
        roll = 2.0 if self.task.fault_free else rng.random()
        if self.task.hang_all or roll < P_HANG:
            return ToolResult("hang", "TimeoutError: tool call timed out", 0.0, "timeout")
        if roll < P_HANG + P_ERROR:
            code, text = rng.choice(ERRORS)
            return ToolResult("error", text, latency, code)
        if roll < P_HANG + P_ERROR + P_JUNK:
            return ToolResult("junk", JUNK, latency)
        key = f"{name}:{json.dumps(args, sort_keys=True)}"
        h = int(hashlib.sha256(key.encode()).hexdigest()[:8], 16)
        text = {
            "get_weather": f"{h % 35} C, {['clear', 'cloudy', 'rain'][h % 3]}",
            "geocode": f"{(h % 180) - 90}.{h % 100}, {(h % 360) - 180}.{h % 97}",
            "lookup_order": f"order status: {['shipped', 'delivered', 'processing'][h % 3]}",
            "refund_order": "refund issued",
            "search_docs": f"doc_{h % 50}",
            "read_doc": f"Help doc {h % 50}: first line is about policy section {h % 9}.",
            "calculate": _calc(args.get("expression", "")),
            "get_price": f"{h % 500}.{h % 100:02d} USD",
            "get_time": "2026-01-01T12:00:00Z",
            "send_email": "email queued",
        }[name]
        return ToolResult("ok", text, latency)


def _calc(expr: Any) -> str:
    s = str(expr)
    if not s or "**" in s or any(c not in "0123456789+-*/(). " for c in s) or len(s) > 40:
        return "error: bad expression"
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")  # `2(3+4)` warns before it fails
            return str(eval(s, {"__builtins__": {}}, {}))  # noqa: S307  charset-checked arithmetic only
    except (ArithmeticError, SyntaxError, ValueError, TypeError):
        return "error: bad expression"


def tool_defs() -> list[dict[str, Any]]:
    return [
        {
            "type": "function",
            "function": {
                "name": n,
                "description": d,
                "parameters": {"type": "object", "properties": {p: {"type": "string"}}, "required": [p]},
            },
        }
        for n, (d, p) in TOOLS.items()
    ]


Chat = Callable[[list[dict[str, Any]], list[dict[str, Any]]], dict[str, Any]]


def _hex(s: str, n: int) -> str:
    return hashlib.sha256(s.encode()).hexdigest()[:n]


def run_task(
    chat: Chat,
    task: Task,
    *,
    model: str,
    ctx: int,
    budget: int,
    timeout_s: float,
    t0: float,
    max_steps: int = 8,
    system: str = SYSTEM,
) -> Trace:
    tid = _hex(f"{model}:{task.id}", 32)
    root_id = _hex(f"{tid}:root", 16)
    tools = tool_defs()
    server = ToolServer(task, task.seed)
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": system},
        {"role": "user", "content": task.prompt},
    ]
    spans: list[Span] = []
    clock, stop = t0, "answer"
    for step in range(max_steps):
        r = chat(messages, tools)
        msg = r["message"]
        dur = float(r.get("total_duration", 0)) / 1e9
        calls = msg.get("tool_calls") or []
        finish = "tool_call" if calls else r.get("done_reason", "stop")
        spans.append(
            Span(
                tid, _hex(f"{tid}:llm{step}", 16), root_id, LLM, f"chat {model}", clock, clock + dur,
                int(r.get("prompt_eval_count", 0)), int(r.get("eval_count", 0)), None, None,
                {
                    "gen_ai.request.model": model,
                    "gen_ai.response.finish_reasons": [finish],
                    "tracefault.output_text": str(msg.get("content") or "")[:300],
                },
            )
        )  # fmt: skip
        clock += dur
        messages.append(msg)
        if not calls:
            break
        for j, c in enumerate(calls):
            fn = c.get("function", {})
            name, args = str(fn.get("name", "")), fn.get("arguments") or {}
            if not isinstance(args, dict):
                args = {"_raw": str(args)}
            res = server.call(name, args)
            lat = timeout_s if res.kind == "hang" else res.latency
            attrs: dict[str, Any] = {
                "gen_ai.tool.call.arguments": json.dumps(args, sort_keys=True),
                "gen_ai.tool.call.result": res.text[:300],
            }
            if res.error_type:
                attrs["error.type"] = res.error_type
            spans.append(
                Span(
                    tid, _hex(f"{tid}:tool{step}.{j}", 16), root_id, TOOL, f"execute_tool {name}", clock, clock + lat,
                    0, 0, res.text if res.kind in ("error", "hang") else None, name, attrs,
                )
            )  # fmt: skip
            clock += lat
            messages.append({"role": "tool", "tool_name": name, "content": res.text})
    else:
        stop = "max_steps"
    allowed = task.allowed
    root = Span(
        tid, root_id, None, AGENT, f"invoke_agent {task.id}", t0, clock, 0, 0, None, None,
        {
            "gen_ai.agent.name": "tracefault_record_agent",
            "gen_ai.request.model": model,
            "tracefault.task": task.id,
            "tracefault.prompt": task.prompt,
            "tracefault.tools.allowed": allowed,
            "gen_ai.tool.definitions": [{"type": "function", "name": n} for n in TOOLS],
            "tracefault.context_limit": ctx,
            "tracefault.budget_tokens": budget,
            "tracefault.timeout_s": timeout_s,
            "tracefault.stop_reason": stop,
        },
    )  # fmt: skip
    return Trace(tid, [root, *spans])


def normalize(resp: dict[str, Any]) -> dict[str, Any]:
    """Keep only the deterministic parts of an Ollama reply.

    Ollama puts a random `id` on every tool call. Two shards that record the same prompt would
    then cache different replies, and the later steps (whose cache keys contain that id) would
    miss on replay. Timestamps and load stats are dropped for the same reason.
    """
    m = resp.get("message") or {}
    out_msg: dict[str, Any] = {"role": m.get("role", "assistant"), "content": m.get("content", "")}
    calls = [
        {
            "function": {
                "name": c.get("function", {}).get("name", ""),
                "arguments": c.get("function", {}).get("arguments", {}),
            }
        }
        for c in m.get("tool_calls") or []
    ]
    if calls:
        out_msg["tool_calls"] = calls
    keep = ("prompt_eval_count", "eval_count", "total_duration", "done_reason")
    return {"message": out_msg, **{k: resp[k] for k in keep if k in resp}}


class OllamaChat:
    """Chat against a local Ollama. Temperature 0, fixed seed, fixed context, short outputs."""

    def __init__(self, model: str, options: dict[str, Any], host: str = "http://127.0.0.1:11434"):
        if not host.startswith(("http://127.0.0.1", "http://localhost")):
            raise ValueError("OllamaChat talks only to a local Ollama over http")
        self.model, self.options, self.host = model, options, host

    def __call__(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]) -> dict[str, Any]:
        body = json.dumps(
            {
                "model": self.model,
                "messages": messages,
                "tools": tools,
                "stream": False,
                "options": self.options,
            }
        ).encode()
        req = urllib.request.Request(  # noqa: S310  host checked in __init__
            self.host + "/api/chat", body, {"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=900) as resp:  # noqa: S310  fixed local http host
            return normalize(json.loads(resp.read()))


class CacheMiss(KeyError):
    pass


@dataclass
class CachedChat:
    inner: Chat | None
    path: Path
    mode: str  # record | replay
    model: str
    options: dict[str, Any]
    store: dict[str, dict[str, Any]] = field(default_factory=dict)
    scope: str = (
        ""  # the task id. Replies are cached per task: the same prompt in two tasks can get two replies
    )

    def __post_init__(self) -> None:
        self.path = Path(self.path)
        if self.path.exists():
            with gzip.open(self.path, "rt") as f:
                for line in f:
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    self.store[row["k"]] = row["r"]

    def key(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]) -> str:
        blob = json.dumps([self.scope, self.model, self.options, messages, tools], sort_keys=True)
        return hashlib.sha256(blob.encode()).hexdigest()

    def __call__(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]) -> dict[str, Any]:
        k = self.key(messages, tools)
        if k in self.store:
            return self.store[k]
        if self.mode != "record" or self.inner is None:
            raise CacheMiss(k)
        self.store[k] = self.inner(messages, tools)
        return self.store[k]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(self.path, "wt") as f:
            for k in sorted(self.store):
                f.write(json.dumps({"k": k, "r": self.store[k]}, sort_keys=True) + "\n")

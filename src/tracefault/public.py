"""Convert a public agent trajectory dataset into the internal model.

Source: `nebius/SWE-agent-trajectories` (CC-BY-4.0, see docs/DATA.md). A row is a list of
turns: a system prompt, then alternating `ai` and `user` turns. An `ai` turn holds a
discussion and one fenced command. The next `user` turn is the command's output.

Mapping, which is this converter's choice and is stated here so it can be argued with:
- each `ai` turn is one model call (`llm` span);
- a fenced command is one tool call. A SWE-agent built-in command (`open`, `goto`, `edit`,
  `search_dir`, `search_file`, `find_file`, `scroll_up`, `scroll_down`, `create`, `submit`) is
  named by its first word. Any other command runs in the shell, so the tool is `bash` and the
  whole command is its arguments;
- the next `user` turn is the observation. It is an error when it matches `ERROR_TEXT`;
- the dataset has no timestamps and no token counts. Spans get a synthetic clock and tokens
  are characters divided by 4. Both are marked (`tracefault.timing`, `tracefault.tokens`);
- the SWE-agent built-in commands and `bash` count as defined and allowed, so `wrong_tool`
  cannot fire and shell programs such as `curl` or `sudo` are not reported as unknown tools;
- the read-only built-ins (`open`, `goto`, `scroll_up`, `scroll_down`, `search_dir`,
  `search_file`, `find_file`) are listed in `tracefault.tools.read_only`, so repeating them is
  not reported as a stuck loop by `repeated_calls`;
- the state-changing built-ins (`edit`, `create`, `submit`) are listed in
  `tracefault.tools.state_changing`, so a command repeated after an edit counts as a retry.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import re
import zlib
from pathlib import Path
from typing import Any

from .convert import InputError
from .model import AGENT, LLM, TOOL, Span, Trace

SOURCE = "nebius/SWE-agent-trajectories"
BASE_TIME = 1_700_000_000.0
LLM_SECONDS, TOOL_SECONDS = 2.0, 0.5
SHELL = "bash"
BUILTIN = [
    "open", "goto", "scroll_up", "scroll_down", "create", "search_dir", "search_file", "find_file",
    "edit", "submit",
]  # fmt: skip
KNOWN = [*BUILTIN, SHELL]
STATE_CHANGING = ["edit", "create", "submit"]
READ_ONLY = [n for n in BUILTIN if n not in STATE_CHANGING]
ERROR_TEXT = re.compile(
    r"command not found|No such file or directory|Traceback \(most recent call last\)|"
    r"introduced new syntax error|Your command ran for more than|Error:|Usage:|"
    r"File .* not found|not a valid|is not a file|does not exist",
    re.I,
)
TIMEOUT_TEXT = re.compile(r"Your command ran for more than|timed out", re.I)
FENCE = re.compile(r"```[^\n]*\n(.*?)```", re.S)


def _id(*parts: Any) -> str:
    return hashlib.sha256(":".join(map(str, parts)).encode()).hexdigest()


def _text(t: Any) -> str:
    return t.get("text") or "" if isinstance(t, dict) and isinstance(t.get("text") or "", str) else ""


def _issue(turns: list[dict[str, Any]]) -> str:
    """The first user turn after the system prompt: the task, cut short."""
    for t in turns:
        if t.get("role") == "user":
            return _text(t)[:600]
    return ""


def from_row(row: dict[str, Any], index: int) -> Trace:
    """One dataset row to one trace. Odd or hostile rows give a trace with only a root span."""
    row = row if isinstance(row, dict) else {}
    turns = row.get("trajectory")
    turns = [t for t in turns if isinstance(t, dict)] if isinstance(turns, list) else []
    key = f"{row.get('instance_id', '')}:{row.get('model_name', '')}:{index}"
    tid, root_id = _id(SOURCE, key)[:32], _id(SOURCE, key, "root")[:16]
    spans: list[Span] = []
    clock, seen_chars, n = BASE_TIME, 0, 0
    i = 0
    while i < len(turns):
        t = turns[i]
        text = _text(t)
        role = t.get("role")
        if role == "ai":
            n += 1
            start = clock
            clock += LLM_SECONDS
            spans.append(
                Span(
                    tid, _id(tid, "llm", i)[:16], root_id, LLM, "chat swe-agent", start, clock,
                    seen_chars // 4, len(text) // 4, None, None,
                    {
                        "gen_ai.request.model": str(row.get("model_name", "")),
                        "gen_ai.response.finish_reasons": ["stop"],
                        "tracefault.output_text": text[:300],
                    },
                )
            )  # fmt: skip
            seen_chars += len(text)
            m = FENCE.findall(text)
            cmd = m[-1].strip() if m else ""
            if cmd:
                first = cmd.split(None, 1)[0] if cmd.split() else ""
                tool = first if first in BUILTIN else SHELL
                obs = _text(turns[i + 1]) if i + 1 < len(turns) and turns[i + 1].get("role") == "user" else ""
                err = obs[:300] if ERROR_TEXT.search(obs) else None
                attrs: dict[str, Any] = {
                    "gen_ai.tool.call.arguments": cmd[:300],
                    "gen_ai.tool.call.result": obs[:300],
                }
                if err and TIMEOUT_TEXT.search(obs):
                    attrs["error.type"] = "timeout"
                start = clock
                clock += TOOL_SECONDS
                spans.append(
                    Span(tid, _id(tid, "tool", i)[:16], root_id, TOOL, f"execute_tool {tool}", start, clock,
                         0, 0, err, tool, attrs)
                )  # fmt: skip
        else:
            seen_chars += len(text) + len(str(t.get("system_prompt") or ""))
        i += 1
    root = Span(
        tid, root_id, None, AGENT, f"invoke_agent {row.get('instance_id', 'unknown')}"[:200], BASE_TIME, clock,
        0, 0, None, None,
        {
            "gen_ai.agent.name": "swe-agent",
            "gen_ai.request.model": str(row.get("model_name", "")),
            "gen_ai.tool.definitions": [{"type": "function", "name": k} for k in dict.fromkeys(KNOWN)],
            "tracefault.tools.allowed": list(dict.fromkeys(KNOWN)),
            "tracefault.tools.read_only": list(READ_ONLY),
            "tracefault.tools.state_changing": list(STATE_CHANGING),
            "tracefault.source": SOURCE,
            "tracefault.exit_status": str(row.get("exit_status", ""))[:40],
            "tracefault.timing": "synthetic",
            "tracefault.tokens": "estimated_chars_div_4",
            "tracefault.turns": n,
            "tracefault.resolved": bool(row.get("target")),
            "tracefault.prompt": _issue(turns),
        },
    )  # fmt: skip
    return Trace(tid, [root, *spans])


def load_sample(path: str | Path) -> list[Trace]:
    out = []
    try:
        with gzip.open(path, "rt") as f:
            for i, line in enumerate(f):
                if line.strip():
                    out.append(from_row(json.loads(line), i))
    except (json.JSONDecodeError, OSError, EOFError, zlib.error, UnicodeDecodeError) as e:
        raise InputError(f"{path}: {e}") from e
    return out

import gzip
import json
from pathlib import Path

import pytest

from tracefault import public
from tracefault.detect import scan
from tracefault.model import LLM, TOOL

ROOT = Path(__file__).resolve().parent.parent


def row(turns, exit_status="submitted", model="swe-agent-llama-8b"):
    t = [{"role": "system", "text": None, "system_prompt": "SETTING: you are a programmer"}]
    for role, text in turns:
        t.append({"role": role, "text": text, "system_prompt": None})
    return {
        "instance_id": "a__b-1",
        "model_name": model,
        "target": False,
        "trajectory": t,
        "exit_status": exit_status,
        "generated_patch": "",
        "eval_logs": "",
    }


def ai(cmd, talk="Let's go."):
    return ("ai", f"{talk}\n```\n{cmd}\n```")


def test_turns_become_llm_and_tool_spans():
    tr = public.from_row(row([ai("ls -a"), ("user", "a b c"), ai("open x.py"), ("user", "[File: x.py]")]), 0)
    assert [s.kind for s in tr.spans].count(LLM) == 2
    tools = [s for s in tr.spans if s.kind == TOOL]
    assert [s.tool_name for s in tools] == ["bash", "open"]
    assert tools[0].attrs["gen_ai.tool.call.arguments"] == "ls -a"
    assert tools[1].attrs["gen_ai.tool.call.arguments"] == "open x.py"
    assert all(s.error is None for s in tools)
    assert tr.root.attrs["tracefault.source"] == "nebius/SWE-agent-trajectories"
    assert tr.root.attrs["tracefault.timing"] == "synthetic"
    assert scan(tr) == []


@pytest.mark.parametrize(
    "obs",
    [
        "bash: foo: command not found",
        "No such file or directory",
        "Traceback (most recent call last):",
        "Your proposed edit has introduced new syntax error. Please read this error message carefully",
    ],
)
def test_observation_errors(obs):
    tr = public.from_row(row([ai("ls"), ("user", obs)]), 0)
    assert [s.error is not None for s in tr.tools()] == [True]


def test_three_failures_in_a_row_fire_the_loop_detector():
    turns = []
    for _ in range(3):
        turns += [ai("python run.py"), ("user", "Traceback (most recent call last):\nValueError")]
    assert "tool_error_loop" in {f.type for f in scan(public.from_row(row(turns), 0))}


def test_no_code_block_is_a_model_call_only():
    tr = public.from_row(
        row([("ai", "I think we should wait."), ("user", "Your last command did not contain a code block")]),
        0,
    )
    assert tr.tools() == [] and len(tr.llms()) == 1


def test_exit_status_is_kept_and_ids_are_stable():
    a = public.from_row(row([ai("ls"), ("user", "x")], exit_status="exit_context"), 5)
    b = public.from_row(row([ai("ls"), ("user", "x")], exit_status="exit_context"), 5)
    assert a.trace_id == b.trace_id and a.spans == b.spans
    assert a.root.attrs["tracefault.exit_status"] == "exit_context"


def test_hostile_rows_do_not_crash():
    for bad in ({}, {"trajectory": "x"}, {"trajectory": [None, 5, {"role": "ai"}]}):
        tr = public.from_row(bad, 0)
        assert tr.root is not None


def test_committed_sample_loads():
    traces = public.load_sample(ROOT / "data" / "public" / "sample.jsonl.gz")
    assert len(traces) >= 200
    assert len({t.trace_id for t in traces}) == len(traces)
    meta = json.loads((ROOT / "data" / "public" / "meta.json").read_text())
    assert meta["license"] == "cc-by-4.0" and len(meta["revision"]) == 40


def test_load_sample_rejects_bad_gzip(tmp_path):
    p = tmp_path / "s.jsonl.gz"
    with gzip.open(p, "wt") as f:
        f.write("not json\n")
    with pytest.raises(public.InputError):
        public.load_sample(p)


def test_resolved_flag_is_kept():
    r = row([ai("ls"), ("user", "x")])
    r["target"] = True
    assert public.from_row(r, 0).root.attrs["tracefault.resolved"] is True
    r["target"] = False
    assert public.from_row(r, 0).root.attrs["tracefault.resolved"] is False


def test_shell_commands_are_bash_and_not_unknown_tools():
    turns = [
        ai("curl https://example.org"),
        ("user", "ok"),
        ai("sudo systemctl status docker"),
        ("user", "/bin/bash: sudo: command not found"),
        ai("mkdir.git"),
        ("user", "/bin/bash: mkdir.git: command not found"),
        ai("goto 12"),
        ("user", "[File: x.py]"),
    ]
    tr = public.from_row(row(turns), 0)
    tools = [s for s in tr.spans if s.kind == TOOL]
    assert [s.tool_name for s in tools] == ["bash", "bash", "bash", "goto"]
    assert [s.name for s in tools][:3] == ["execute_tool bash"] * 3
    assert tools[0].attrs["gen_ai.tool.call.arguments"] == "curl https://example.org"
    assert "unknown_tool" not in {f.type for f in scan(tr)}
    allowed = tr.root.attrs["tracefault.tools.allowed"]
    assert public.SHELL in allowed and "curl" not in allowed and "sudo" not in allowed
    assert {d["name"] for d in tr.root.attrs["gen_ai.tool.definitions"]} == set(allowed)


def test_navigation_repeats_do_not_fire_repeated_calls():
    """Broken case: scrolling the same file view three times counted as a stuck loop."""
    turns = []
    for _ in range(3):
        turns += [ai("scroll_down"), ("user", "ok")]
    tr = public.from_row(row(turns), 0)
    read_only = tr.root.attrs["tracefault.tools.read_only"]
    assert "scroll_down" in read_only and "edit" not in read_only and "bash" not in read_only
    state_changing = tr.root.attrs["tracefault.tools.state_changing"]
    assert set(state_changing) == {"edit", "create", "submit"}
    assert "repeated_calls" not in {f.type for f in scan(tr)}


def test_llama_models_declare_their_documented_context_limit():
    for model in ("swe-agent-llama-8b", "swe-agent-llama-70b", "swe-agent-llama-405b"):
        tr = public.from_row(row([ai("ls"), ("user", "x")], model=model), 0)
        assert tr.root.attrs["tracefault.context_limit"] == 131072
    unknown = public.from_row(row([ai("ls"), ("user", "x")], model="another-model"), 0)
    assert "tracefault.context_limit" not in unknown.root.attrs


def test_exit_context_run_fires_context_overflow():
    """Broken case: exit_context runs declared no limit, so context_overflow never fired."""
    turns = [ai("ls"), ("user", "x"), ai("ls"), ("user", "x")]
    tr = public.from_row(row(turns, exit_status="exit_context", model="swe-agent-llama-70b"), 0)
    last = tr.llms()[-1]
    assert last.attrs["gen_ai.response.finish_reasons"] == ["length"]
    assert last.input_tokens == tr.root.attrs["tracefault.context_limit"] == 131072
    assert "context_overflow" in {f.type for f in scan(tr)}


def test_submitted_run_declares_limit_but_does_not_fire_context_overflow():
    tr = public.from_row(
        row([ai("ls"), ("user", "x")], exit_status="submitted", model="swe-agent-llama-70b"), 0
    )
    assert tr.root.attrs["tracefault.context_limit"] == 131072
    assert tr.llms()[-1].attrs["gen_ai.response.finish_reasons"] == ["stop"]
    assert "context_overflow" not in {f.type for f in scan(tr)}


def test_retry_after_an_edit_does_not_fire_repeated_calls():
    """Broken case: re-running a test after an edit counted as a stuck loop."""
    turns = [
        ai("edit 1:1\nx = 1\nend_of_edit"),
        ("user", "[File: a.py]"),
        ai("pytest tests/test_a.py"),
        ("user", "1 passed"),
        ai("edit 1:1\nx = 2\nend_of_edit"),
        ("user", "[File: a.py]"),
        ai("pytest tests/test_a.py"),
        ("user", "1 passed"),
        ai("edit 1:1\nx = 3\nend_of_edit"),
        ("user", "[File: a.py]"),
        ai("pytest tests/test_a.py"),
        ("user", "1 passed"),
    ]
    tr = public.from_row(row(turns), 0)
    assert "repeated_calls" not in {f.type for f in scan(tr)}

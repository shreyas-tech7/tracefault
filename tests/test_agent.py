"""The agent, the fake tool server and the record/replay cache. All offline, scripted chat."""

import json

import pytest

from tracefault import agent
from tracefault.detect import scan
from tracefault.model import LLM, TOOL


def reply(content="", calls=(), n_in=100, n_out=10, reason="stop"):
    msg = {"role": "assistant", "content": content}
    if calls:
        msg["tool_calls"] = [{"function": {"name": n, "arguments": a}} for n, a in calls]
    return {
        "message": msg,
        "prompt_eval_count": n_in,
        "eval_count": n_out,
        "total_duration": 2_000_000_000,
        "done_reason": reason,
    }


class Script:
    """A chat function that plays back fixed replies, then a final answer."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.seen = []

    def __call__(self, messages, tools):
        self.seen.append(len(messages))
        return self.replies.pop(0) if self.replies else reply("done")


def test_tasks_are_seeded():
    a, b = agent.make_tasks(7, 20), agent.make_tasks(7, 20)
    assert a == b and len(a) == 20
    assert a != agent.make_tasks(8, 20)
    assert all(t.allowed and t.prompt for t in a)


def test_tool_server_is_deterministic_and_faulty():
    t = agent.make_tasks(7, 1)[0]
    s1, s2 = agent.ToolServer(t, 7), agent.ToolServer(t, 7)
    name = t.allowed[0]
    outs = [(s1.call(name, {"city": "Austin"}), s2.call(name, {"city": "Austin"})) for _ in range(30)]
    assert all(x == y for x, y in outs)
    kinds = {r[0].kind for r in outs}
    assert "ok" in kinds


def test_sticky_tool_always_errors():
    t = agent.Task(id="x", prompt="p", allowed=["get_weather"], sticky="get_weather", seed=1)
    s = agent.ToolServer(t, 1)
    assert all(s.call("get_weather", {"city": "A"}).kind == "error" for _ in range(5))


def test_unknown_tool_is_an_error():
    t = agent.make_tasks(7, 1)[0]
    r = agent.ToolServer(t, 7).call("teleport", {})
    assert r.kind == "error" and "unknown tool" in r.text.lower()


def test_run_task_builds_valid_trace():
    t = agent.Task(
        id="x", prompt="weather?", allowed=["get_weather", "geocode"], sticky=None, seed=1, fault_free=True
    )
    chat = Script([reply(calls=[("get_weather", {"city": "Austin"})]), reply("It is sunny.")])
    tr = agent.run_task(chat, t, model="m:1b", ctx=4096, budget=8000, timeout_s=30.0, t0=1_800_000_000.0)
    assert [s.kind for s in tr.spans].count(LLM) == 2
    tools = [s for s in tr.spans if s.kind == TOOL]
    assert len(tools) == 1 and tools[0].tool_name == "get_weather"
    assert json.loads(tools[0].attrs["gen_ai.tool.call.arguments"]) == {"city": "Austin"}
    assert tr.root.attrs["tracefault.context_limit"] == 4096
    assert tr.root.attrs["tracefault.tools.allowed"][:2] == ["get_weather", "geocode"]
    assert scan(tr) == []
    assert tr.llms()[0].input_tokens == 100
    assert tools[0].attrs["gen_ai.tool.call.result"]
    assert tr.llms()[-1].attrs["tracefault.output_text"] == "It is sunny."


def test_max_steps_stops_a_looping_model():
    t = agent.Task(id="x", prompt="p", allowed=["get_weather"], sticky="get_weather", seed=1)
    chat = Script([reply(calls=[("get_weather", {"city": "A"})])] * 20)
    tr = agent.run_task(chat, t, model="m", ctx=4096, budget=100000, timeout_s=30.0, t0=0.0, max_steps=6)
    assert len(tr.llms()) == 6
    assert tr.root.attrs["tracefault.stop_reason"] == "max_steps"
    assert {f.type for f in scan(tr)} >= {"tool_error_loop"}


def test_hang_is_virtual_time_not_a_sleep():
    t = agent.Task(id="x", prompt="p", allowed=["get_weather"], sticky=None, seed=1, hang_all=True)
    chat = Script([reply(calls=[("get_weather", {"city": "A"})]), reply("gave up")])
    tr = agent.run_task(chat, t, model="m", ctx=4096, budget=8000, timeout_s=30.0, t0=0.0)
    tool = tr.tools()[0]
    assert tool.duration >= 30.0 and tool.attrs["error.type"] == "timeout"
    assert {f.type for f in scan(tr)} == {"timeout"}


def test_cache_record_then_replay(tmp_path):
    p = tmp_path / "cache.jsonl.gz"
    calls = []

    def inner(messages, tools):
        calls.append(1)
        return reply("hi")

    rec = agent.CachedChat(inner, p, "record", "m", {"temperature": 0})
    r1 = rec([{"role": "user", "content": "a"}], [])
    rec.save()
    rep = agent.CachedChat(None, p, "replay", "m", {"temperature": 0})
    assert rep([{"role": "user", "content": "a"}], []) == r1
    with pytest.raises(agent.CacheMiss):
        rep([{"role": "user", "content": "b"}], [])
    assert len(calls) == 1
    assert rec.key([{"role": "user", "content": "a"}], []) != agent.CachedChat(
        None, p, "replay", "m2", {}
    ).key([{"role": "user", "content": "a"}], [])


def test_replay_gives_identical_trace(tmp_path):
    p = tmp_path / "c.jsonl.gz"
    t = agent.make_tasks(7, 3)
    scripted = Script([reply(calls=[(t[0].allowed[0], {"city": "Oslo"})]), reply("ok")] * 3)
    rec = agent.CachedChat(scripted, p, "record", "m", {})
    a = agent.run_task(rec, t[0], model="m", ctx=4096, budget=8000, timeout_s=30.0, t0=1.0)
    rec.save()
    rep = agent.CachedChat(None, p, "replay", "m", {})
    b = agent.run_task(rep, t[0], model="m", ctx=4096, budget=8000, timeout_s=30.0, t0=1.0)
    assert a.spans == b.spans


def test_calc_rejects_power_bombs():
    assert agent._calc("9**9**9") == "error: bad expression"
    assert agent._calc("2 + 3 * 4") == "14"


def test_multi_mix_adds_chained_tasks_and_keeps_single_default():
    single = agent.make_tasks(7, 40)
    assert single == agent.make_tasks(7, 40, "single", 0.25)
    multi = agent.make_tasks(7, 80, "multi", 0.3)
    assert any("send_email" in t.allowed for t in multi)
    assert sum(t.sticky is not None for t in multi) > sum(t.sticky is not None for t in single) * 0.5
    assert agent.SYSTEMS["persistent"] != agent.SYSTEMS["terse"]


def test_normalize_drops_random_ids_so_shards_agree():
    raw1 = {
        "model": "m",
        "created_at": "t1",
        "message": {
            "role": "assistant",
            "content": "",
            "tool_calls": [
                {
                    "id": "call_aaa",
                    "function": {"index": 0, "name": "get_price", "arguments": {"symbol": "A"}},
                }
            ],
        },
        "done": True,
        "prompt_eval_count": 5,
        "eval_count": 2,
        "total_duration": 7,
        "load_duration": 99,
        "done_reason": "stop",
    }
    raw2 = json.loads(
        json.dumps(raw1).replace("call_aaa", "call_bbb").replace('"t1"', '"t2"').replace("99", "98")
    )
    assert agent.normalize(raw1) == agent.normalize(raw2)
    n = agent.normalize(raw1)
    assert n["message"]["tool_calls"] == [{"function": {"name": "get_price", "arguments": {"symbol": "A"}}}]
    assert n["total_duration"] == 7 and "created_at" not in n


def test_cache_is_scoped_per_task(tmp_path):
    """Same prompt, two tasks, two different replies (model noise across processes). Each task replays its own."""
    p = tmp_path / "c.jsonl.gz"
    replies = iter([reply("first"), reply("second")])
    rec = agent.CachedChat(lambda m, t: next(replies), p, "record", "m", {})
    msgs = [{"role": "user", "content": "same"}]
    rec.scope = "task0001"
    a = rec(msgs, [])
    rec.scope = "task0002"
    b = rec(msgs, [])
    rec.save()
    rep = agent.CachedChat(None, p, "replay", "m", {})
    rep.scope = "task0001"
    assert rep(msgs, []) == a
    rep.scope = "task0002"
    assert rep(msgs, []) == b and a != b


def test_calc_survives_juxtaposed_parentheses():
    """Broken case: a model wrote `2(3+4)`. eval raised TypeError and killed the whole shard."""
    from tracefault.agent import _calc

    assert _calc("2(3+4)") == "error: bad expression"
    assert _calc("(1)(2)") == "error: bad expression"
    assert _calc("2*(3+4)") == "14"

import gzip
import json

from tracefault import agent, record
from tracefault.convert import parse_text
from tracefault.detect import scan


class Fake:
    """Stands in for Ollama: calls the first allowed tool once, then answers."""

    def __init__(self):
        self.calls = 0

    def __call__(self, messages, tools):
        self.calls += 1
        if messages[-1]["role"] == "user":
            return {
                "message": {
                    "role": "assistant",
                    "content": "",
                    "tool_calls": [{"function": {"name": "get_time", "arguments": {"zone": "UTC"}}}],
                },
                "prompt_eval_count": 50,
                "eval_count": 5,
                "total_duration": 10**9,
                "done_reason": "stop",
            }
        return {
            "message": {"role": "assistant", "content": "ok"},
            "prompt_eval_count": 60,
            "eval_count": 3,
            "total_duration": 10**9,
            "done_reason": "stop",
        }


REQ = {**record.DEFAULT, "run_id": "t", "models": ["m:1b"], "tasks": 6, "shards": 2}


def test_shard_merge_and_replay(tmp_path, monkeypatch):
    monkeypatch.setattr(record, "OllamaChat", lambda m, o, h: Fake())
    monkeypatch.setattr(record, "model_digest", lambda m, h: "abc123")
    for sh in (0, 1):
        record.run_shard(REQ, "m:1b", sh, tmp_path / "raw")
    meta = record.merge(tmp_path / "raw", tmp_path / "out", REQ)
    assert meta["models"]["m:1b"]["traces"] == 6 and meta["models"]["m:1b"]["digest"] == ["abc123"]
    text = gzip.open(tmp_path / "out" / "traces-m-1b.jsonl.gz", "rt").read()
    traces = parse_text(text)
    assert len(traces) == 6
    # Replay from the merged cache gives the same spans. No model is called.
    for sh in (0, 1):
        record.run_shard(
            REQ, "m:1b", sh, tmp_path / "rep", mode="replay", cache=tmp_path / "out" / "cache-m-1b.jsonl.gz"
        )
    again = "".join(p.read_text() for p in sorted((tmp_path / "rep").glob("traces-*.jsonl")))
    first = "".join(p.read_text() for p in sorted((tmp_path / "raw").glob("traces-*.jsonl")))
    assert again == first
    assert all(isinstance(scan(t), list) for t in traces)
    assert json.loads((tmp_path / "out" / "meta.json").read_text())["run_id"] == "t"
    assert agent.make_tasks(7, 6)[0].id == "task0000"


def test_failed_call_keeps_replies_recorded_so_far(tmp_path, monkeypatch):
    import pytest

    class Dies(Fake):
        def __call__(self, messages, tools):
            if self.calls >= 3:
                raise OSError("ollama went away")
            return super().__call__(messages, tools)

    monkeypatch.setattr(record, "OllamaChat", lambda m, o, h: Dies())
    with pytest.raises(OSError):
        record.run_shard(REQ, "m:1b", 0, tmp_path)
    cache = agent.CachedChat(None, tmp_path / "cache-m-1b-0.jsonl.gz", "replay", "m:1b", record.options(REQ))
    assert len(cache.store) == 3


def test_empty_merge_writes_loadable_files(tmp_path):
    (tmp_path / "raw").mkdir()
    record.merge(tmp_path / "raw", tmp_path / "out", REQ)
    assert gzip.open(tmp_path / "out" / "traces-m-1b.jsonl.gz", "rt").read() == ""
    assert agent.CachedChat(None, tmp_path / "out" / "cache-m-1b.jsonl.gz", "replay", "m:1b", {}).store == {}


def test_merge_does_not_mix_models_that_share_a_prefix(tmp_path):
    """Broken case: `qwen2.5:3b-instruct` shares the file prefix of `qwen2.5:3b`."""
    import gzip

    from tracefault import record

    a, b = record.slug("qwen2.5:3b"), record.slug("qwen2.5:3b-instruct")
    src = tmp_path / "in"
    src.mkdir()
    line = '{"trace_id":"%s","span_id":"s","start":0,"end":1}\n'
    (src / f"traces-{a}-0.jsonl").write_text(line % "t_a")
    (src / f"traces-{b}-0.jsonl").write_text(line % "t_b")
    for s, key in ((a, "ka"), (b, "kb")):
        with gzip.open(src / f"cache-{s}-0.jsonl.gz", "wt") as f:
            f.write(json.dumps({"k": key}) + "\n")
        (src / f"meta-{s}-0.json").write_text(json.dumps({"digest": "d_" + key}))
    req = {**record.DEFAULT, "models": ["qwen2.5:3b"], "run_id": "x"}
    meta = record.merge(src, tmp_path / "out", req)
    assert meta["models"]["qwen2.5:3b"] == {"traces": 1, "digest": ["d_ka"]}
    assert "t_b" not in gzip.open(tmp_path / "out" / f"traces-{a}.jsonl.gz", "rt").read()
    assert "kb" not in gzip.open(tmp_path / "out" / f"cache-{a}.jsonl.gz", "rt").read()

"""Every committed record run replays offline to exactly the committed traces."""

import gzip
import json
from pathlib import Path

import pytest

from tracefault import record
from tracefault.convert import load, parse_text

ROOT = Path(__file__).resolve().parent.parent
RUNS = sorted((ROOT / "results" / "record").glob("*/meta.json"))


def test_there_is_a_real_record_run_with_two_model_families():
    assert RUNS, "no committed record run"
    models = {m for p in RUNS for m in json.loads(p.read_text())["models"]}
    assert {"qwen2.5:3b", "llama3.2:3b"} <= models
    for p in RUNS:
        for m, info in json.loads(p.read_text())["models"].items():
            assert info["traces"] == 150 and info["digest"], (p, m)


@pytest.mark.parametrize("meta", RUNS, ids=lambda p: p.parent.name)
def test_replay_reproduces_committed_traces(meta, tmp_path):
    run = meta.parent
    req = {**record.DEFAULT, **json.loads(meta.read_text())["request"]}
    for model in req["models"]:
        s = record.slug(model)
        for sh in range(req["shards"]):
            record.run_shard(req, model, sh, tmp_path, "replay", cache=run / f"cache-{s}.jsonl.gz")
        new = {t.trace_id: t for p in tmp_path.glob(f"traces-{s}-*.jsonl") for t in load(p)}
        old = {t.trace_id: t for t in parse_text(gzip.open(run / f"traces-{s}.jsonl.gz", "rt").read())}
        assert set(new) == set(old) and len(old) == req["tasks"]
        assert all(new[k].spans == old[k].spans for k in old)

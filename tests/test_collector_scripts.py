"""The helper scripts of the Collector check: make the input and compare live mode with file mode."""

import json
import subprocess
import sys
from pathlib import Path

from builders import B

from tracefault.convert import load, to_jsonl

ROOT = Path(__file__).resolve().parent.parent


def run(script, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / script), *map(str, args)],
        capture_output=True,
        text=True,
        timeout=60,
    )


def _traces_file(tmp_path, n=3):
    from tracefault.model import Trace

    ts = []
    for i in range(n):
        b = B()
        for _ in range(5):
            b.tool("get_weather", error="boom")
        t = b.build()
        tid = f"{i + 1:032x}"
        ids = {s.span_id: f"{k + 1:016x}" for k, s in enumerate(t.spans)}
        for s in t.spans:
            s.trace_id = tid
            s.parent_id = ids.get(s.parent_id)
            s.span_id = ids[s.span_id]
        ts.append(Trace(tid, t.spans))
    p = tmp_path / "traces.jsonl"
    p.write_text(to_jsonl(ts))
    return p, ts


def test_collector_input_splits_each_trace_over_several_lines(tmp_path):
    src, ts = _traces_file(tmp_path)
    out = tmp_path / "data" / "traces.jsonl"
    r = run("collector_input.py", "--out", out, "--batch", 2, src)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout.splitlines()[-1]) == {
        "traces": 3,
        "spans": sum(len(t.spans) for t in ts),
        "lines": 9,
    }
    lines = out.read_text().splitlines()
    assert len(lines) == 9  # six spans per trace, two per line
    back = {t.trace_id: len(t.spans) for t in load(out)}
    assert back == {t.trace_id: len(t.spans) for t in ts}


def test_collector_input_refuses_ids_the_collector_cannot_read(tmp_path):
    src, ts = _traces_file(tmp_path, 1)
    bad = tmp_path / "bad.jsonl"
    bad.write_text(src.read_text().replace(ts[0].trace_id, "not-hex"))
    r = run("collector_input.py", "--out", tmp_path / "o.jsonl", bad)
    assert r.returncode != 0 and "hex" in r.stderr


def _scan_json(tmp_path, name, rows, traces):
    p = tmp_path / name
    p.write_text(json.dumps({"traces": traces, "findings": rows}))
    return p


F = {"type": "timeout", "trace_id": "a" * 32, "span_id": "b" * 16, "message": "m"}


def test_check_live_passes_when_findings_match(tmp_path):
    ref = _scan_json(tmp_path, "ref.json", [F], 5)
    live = tmp_path / "live.jsonl"
    live.write_text(json.dumps({**F, "scored_at": 1.0}) + "\n")
    stats = tmp_path / "stats.json"
    stats.write_text(json.dumps({"traces": 5, "findings": 1}))
    out = tmp_path / "res.json"
    r = run("check_live.py", "--reference", ref, "--live", live, "--stats", stats, "--out", out)
    assert r.returncode == 0, r.stderr
    res = json.loads(out.read_text())
    assert res["match"] is True and res["findings"] == 1 and res["traces"] == 5


def test_check_live_fails_and_names_the_difference(tmp_path):
    ref = _scan_json(tmp_path, "ref.json", [F, {**F, "span_id": "c" * 16}], 5)
    live = tmp_path / "live.jsonl"
    live.write_text(json.dumps(F) + "\n")
    stats = tmp_path / "stats.json"
    stats.write_text(json.dumps({"traces": 4, "findings": 1}))
    out = tmp_path / "res.json"
    r = run("check_live.py", "--reference", ref, "--live", live, "--stats", stats, "--out", out)
    assert r.returncode == 1
    res = json.loads(out.read_text())
    assert res["match"] is False and len(res["only_in_file_mode"]) == 1 and res["traces_live"] == 4

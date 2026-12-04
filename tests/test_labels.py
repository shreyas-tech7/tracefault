import json

from builders import B

from tracefault import label
from tracefault.detect import DETECTORS


def trace():
    b = B()
    b.llm(900, 20)
    b.tool("get_weather", args='{"city": "Oslo"}', error="ServiceUnavailable: 503")
    b.tool("get_weather", args='{"city": "Oslo"}')
    return b.build()


def test_render_shows_task_limits_and_events_but_no_detector_names():
    text = label.render(trace(), "R001")
    assert text.startswith("RUN R001")
    assert "get_weather" in text and "ServiceUnavailable: 503" in text
    assert "context_limit" in text and "allowed tools" in text
    for name in (n for n in DETECTORS if n != "timeout"):  # `timeout` is also the limit's name
        assert name not in text, name


def test_render_cuts_long_runs_and_escapes_control_chars():
    b = B()
    for i in range(80):
        b.tool("get_time", args=json.dumps({"i": i}), error="bad\x1b[31m text")
    text = label.render(b.build(), "R002", max_events=30)
    assert "cut" in text and "\x1b" not in text
    assert text.count("\n") < 80


def test_sample_is_seeded_and_stratified_by_source():
    ids = {"record": [f"r{i}" for i in range(50)], "public": [f"p{i}" for i in range(50)]}
    a = label.sample(ids, {"record": 10, "public": 7}, seed=3)
    assert a == label.sample(ids, {"record": 10, "public": 7}, seed=3)
    assert a != label.sample(ids, {"record": 10, "public": 7}, seed=4)
    assert len(a) == 17 and len({x["trace_id"] for x in a}) == 17
    assert [x["case_id"] for x in a] == [f"R{i:03d}" for i in range(1, 18)]
    assert {x["source"] for x in a} == {"record", "public"}


def _w(p, rows):
    p.write_text("".join(json.dumps(r) + "\n" for r in rows))


def test_merge_uses_agreement_else_adjudicator(tmp_path):
    sample = [
        {"case_id": "R001", "source": "record", "trace_id": "a"},
        {"case_id": "R002", "source": "public", "trace_id": "b"},
        {"case_id": "R003", "source": "public", "trace_id": "c"},
    ]
    a = [
        {"id": "R001", "labels": []},
        {"id": "R002", "labels": ["timeout"]},
        {"id": "R003", "labels": ["wrong_tool"]},
    ]
    b = [{"id": "R001", "labels": []}, {"id": "R002", "labels": ["timeout"]}, {"id": "R003", "labels": []}]
    adj = [{"id": "R003", "labels": ["wrong_tool"]}]
    cases, agree = label.merge(sample, a, b, adj)
    by = {c["id"]: c for c in cases}
    assert by["R003"]["labels"] == ["wrong_tool"] and by["R003"]["adjudicated"] is True
    assert by["R001"]["adjudicated"] is False and by["R002"]["labels"] == ["timeout"]
    assert agree["n"] == 3 and agree["disagreements"] == 1 and "kappa" in agree["table"]["timeout"]


def test_merge_rejects_missing_adjudication(tmp_path):
    import pytest

    s = [{"case_id": "R001", "source": "record", "trace_id": "a"}]
    with pytest.raises(label.InputError):
        label.merge(s, [{"id": "R001", "labels": ["timeout"]}], [{"id": "R001", "labels": []}], [])

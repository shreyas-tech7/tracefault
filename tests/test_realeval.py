import json

import pytest

from tracefault import realeval
from tracefault.detect import DETECTORS, load_thresholds
from builders import B


def test_kappa_known_values():
    a = [{"x"}, {"x"}, set(), set()]
    assert realeval.kappa_binary([True, True, False, False], [True, True, False, False]) == 1.0
    assert realeval.kappa_binary([True, True, False, False], [False, False, True, True]) == -1.0
    # 3 of 4 agree, both say yes half the time: po=.75, pe=.5, kappa=.5
    assert realeval.kappa_binary([True, True, False, False], [True, False, False, False]) == pytest.approx(
        0.5
    )
    assert realeval.kappa_binary([False] * 4, [False] * 4) == 1.0  # nobody flags: full agreement
    assert a  # keep the sets example readable


def test_kappa_table_over_types():
    la = [{"timeout"}, set(), {"wrong_tool"}, set()]
    lb = [{"timeout"}, set(), set(), set()]
    t = realeval.kappa_table(la, lb)
    assert t["timeout"]["kappa"] == 1.0
    assert t["wrong_tool"]["kappa"] == pytest.approx(0.0)
    assert t["any"]["n"] == 4 and 0 <= t["any"]["agree"] <= 1


def test_score_counts_and_intervals():
    ok = B()
    ok.llm(1000, finish="stop")
    bad = B()
    for _ in range(3):
        bad.tool("get_weather", error="boom")
    ts = {"a": ok.build(), "b": bad.build()}
    cases = [
        {"id": "1", "trace_id": "a", "source": "record:m", "labels": []},
        {"id": "2", "trace_id": "b", "source": "record:m", "labels": ["tool_error_loop"]},
        {"id": "3", "trace_id": "b", "source": "public:x", "labels": ["timeout"]},
    ]
    r = realeval.score(ts, cases, load_thresholds())
    tel = r["by_type"]["tool_error_loop"]
    assert (tel["tp"], tel["fp"], tel["fn"]) == (1, 1, 0)  # case 3 is not a tool_error_loop label
    assert r["by_type"]["timeout"]["fn"] == 1
    assert tel["precision"]["n"] == 2 and 0 <= tel["precision"]["lo"] <= tel["precision"]["hi"] <= 1
    assert r["n"] == 3 and set(r["by_type"]) == set(DETECTORS)


def test_load_cases_rejects_unknown_labels(tmp_path):
    p = tmp_path / "c.jsonl"
    p.write_text(json.dumps({"id": "1", "trace_id": "a", "source": "s", "labels": ["nonsense"]}) + "\n")
    with pytest.raises(realeval.InputError):
        realeval.load_cases(p)

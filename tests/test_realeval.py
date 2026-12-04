import json

import pytest
from builders import B

from tracefault import realeval
from tracefault.detect import DETECTORS, load_thresholds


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


def test_outside_check_counts_resolved_by_flag():
    from tracefault.model import AGENT, Span, Trace

    def tr(i, resolved, exit_status, errors):
        b = B()
        for _ in range(errors):
            b.tool("get_weather", error="boom")
        t = b.build()
        t.root.attrs.update({"tracefault.resolved": resolved, "tracefault.exit_status": exit_status})
        return Trace(
            f"t{i}",
            [
                Span(
                    f"t{i}",
                    s.span_id,
                    s.parent_id,
                    s.kind,
                    s.name,
                    s.start,
                    s.end,
                    s.input_tokens,
                    s.output_tokens,
                    s.error,
                    s.tool_name,
                    s.attrs,
                )
                for s in t.spans
            ],
        )

    traces = [
        tr(1, True, "submitted", 0),
        tr(2, False, "exit_context", 3),
        tr(3, False, "submitted", 3),
        tr(4, True, "submitted", 3),
    ]
    r = realeval.outside_check(traces, load_thresholds())
    assert r["n"] == 4
    assert r["flagged"]["resolved"]["k"] == 1 and r["flagged"]["resolved"]["n"] == 3
    assert r["unflagged"]["resolved"]["k"] == 1 and r["unflagged"]["resolved"]["n"] == 1
    assert r["exit_context"]["runs"] == 1 and r["exit_context"]["detector_fired"] == 0
    assert AGENT

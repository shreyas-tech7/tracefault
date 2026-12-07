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
    assert realeval.kappa_binary([False] * 4, [False] * 4) is None  # nobody flags: kappa is 0/0, so undefined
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


def _repeat_trace(times):
    b = B()
    for _ in range(times):
        b.tool("get_weather", args='{"id": 1}')
    return b.build()


def _half_set(n=10):
    """Runs that repeat a call 3 times are clean (default rule over-fires). Runs that repeat 6 times are stuck."""
    traces, cases = {}, []
    for i in range(n):
        for kind, times, labels in (("ok", 3, []), ("stuck", 6, ["repeated_calls"])):
            tid = f"{kind}{i}"
            traces[tid] = _repeat_trace(times)
            cases.append(
                {"id": tid, "trace_id": tid, "source": "record:m" if i % 2 else "public:x", "labels": labels}
            )
    return traces, cases


def test_split_halves_is_seeded_disjoint_and_balanced_by_source():
    _, cases = _half_set()
    a, b = realeval.split_halves(cases, seed=5)
    assert {c["id"] for c in a}.isdisjoint({c["id"] for c in b})
    assert len(a) + len(b) == len(cases)
    assert (a, b) == realeval.split_halves(cases, seed=5)
    assert (a, b) != realeval.split_halves(cases, seed=6)
    for src in ("record", "public"):
        na = sum(c["source"].startswith(src) for c in a)
        nb = sum(c["source"].startswith(src) for c in b)
        assert abs(na - nb) <= 1


def test_tune_half_learns_a_stricter_threshold_and_scores_only_unseen_cases():
    traces, cases = _half_set()
    th = load_thresholds()
    assert th["repeated_calls.min_repeats"] == 3
    r = realeval.tune_half(traces, cases, th, seed=5)
    chosen = [f["thresholds"]["repeated_calls"]["repeated_calls.min_repeats"] for f in r["folds"]]
    assert all(v > 3 for v in chosen)
    held = r["heldout"]["by_type"]["repeated_calls"]
    default = realeval.score(traces, cases, th)["by_type"]["repeated_calls"]
    assert held["fp"] < default["fp"] and held["fn"] == 0
    for k in DETECTORS:  # every case is scored exactly once, by thresholds that never saw it
        c = r["heldout"]["by_type"][k]
        assert c["tp"] + c["fp"] + c["fn"] + c["tn"] == len(cases)


def test_tune_half_keeps_the_default_when_a_detector_has_nothing_to_learn_from():
    traces, cases = _half_set()
    th = load_thresholds()
    r = realeval.tune_half(traces, cases, th, seed=5)
    for f in r["folds"]:
        assert f["thresholds"]["timeout"] == {"timeout.ratio": th["timeout.ratio"]}
        assert f["thresholds"]["unknown_tool"] == {}

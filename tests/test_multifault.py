from tracefault.bench import run_extras
from tracefault.detect import DETECTORS, load_thresholds
from tracefault.generate import FAULTS, generate, generate_multi

SPAN_TYPES = ["tool_error_loop", "repeated_calls", "wrong_tool", "timeout", "unknown_tool"]


def test_generate_multi_plants_two_faults_per_trace():
    traces, truth = generate_multi(2, 5)
    assert len(traces) == 28 * 2 == len(truth)
    assert all(len(set(v)) == 2 and set(v) <= set(FAULTS) for v in truth.values())
    again, truth2 = generate_multi(2, 5)
    assert [t.trace_id for t in again] == [t.trace_id for t in traces] and truth2 == truth


def test_span_truth_points_at_real_spans():
    st = {}
    traces, truth = generate(6, 0, 3, span_truth=st)
    by_id = {t.trace_id: t for t in traces}
    for tid, planted in st.items():
        ids = {s.span_id for s in by_id[tid].spans}
        assert set(planted) <= ids
        if truth[tid] in SPAN_TYPES:
            assert planted, truth[tid]
        else:
            assert not planted


def test_span_truth_does_not_change_traces():
    a, _ = generate(4, 4, 9)
    b, _ = generate(4, 4, 9, span_truth={})
    assert a == b


def test_extras_shapes():
    r = run_extras(2026, load_thresholds(), n_per_fault=10, n_per_pair=4)
    assert set(r["span_level"]) == set(SPAN_TYPES)
    for k in SPAN_TYPES:
        assert r["span_level"][k]["pointed"]["n"] <= 10
    m = r["interference"]
    assert set(m["alone"]) == set(FAULTS) == set(m["with"])
    assert set(m["with"]["tool_error_loop"]) == set(FAULTS) - {"tool_error_loop"}
    assert set(DETECTORS) == set(FAULTS)

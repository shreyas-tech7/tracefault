"""Property tests: parsers never crash on junk, round trips keep spans, statistics stay in range."""

import json

from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

from tracefault import baseline, bench, realeval
from tracefault.convert import InputError, parse_text, to_jsonl, to_otlp
from tracefault.detect import DETECTORS, load_thresholds, scan
from tracefault.generate import generate
from tracefault.label import clean, render

TH = load_thresholds()
S = settings(max_examples=60, deadline=None, suppress_health_check=[HealthCheck.too_slow])


@S
@given(st.text(max_size=400))
def test_parse_text_only_raises_input_error(text):
    try:
        parse_text(text)
    except InputError:
        pass


json_vals = st.recursive(
    st.none() | st.booleans() | st.integers() | st.floats(allow_nan=True) | st.text(max_size=20),
    lambda c: st.lists(c, max_size=4) | st.dictionaries(st.text(max_size=8), c, max_size=4),
    max_leaves=12,
)


@S
@given(json_vals)
def test_parse_jsonl_objects_only_raise_input_error(obj):
    try:
        for t in parse_text(json.dumps(obj, allow_nan=True) + "\n", fmt="jsonl"):
            scan(t, TH)  # whatever parsed must also be scannable
    except InputError:
        pass


@S
@given(st.integers(0, 10_000), st.integers(0, 4))
def test_roundtrip_keeps_spans_and_findings(seed, per):
    traces, _ = generate(per, 1, seed % 50)
    again = parse_text(to_jsonl(traces), fmt="jsonl")
    assert [t.trace_id for t in again] == [t.trace_id for t in traces] or {t.trace_id for t in again} == {
        t.trace_id for t in traces
    }
    by = {t.trace_id: t for t in again}
    for t in traces:
        assert len(by[t.trace_id].spans) == len(t.spans)
        assert [f.type for f in scan(by[t.trace_id], TH)] == [f.type for f in scan(t, TH)]
    otlp = parse_text(json.dumps(to_otlp(traces)), fmt="otlp")
    assert sum(len(t.spans) for t in otlp) == sum(len(t.spans) for t in traces)


@S
@given(st.integers(0, 500), st.integers(1, 500))
def test_wilson_is_an_interval_around_the_rate(k, n):
    k = min(k, n)
    lo, hi = bench.wilson(k, n)
    assert 0.0 <= lo <= k / n <= hi <= 1.0


@S
@given(st.lists(st.booleans(), min_size=1, max_size=30), st.lists(st.booleans(), min_size=1, max_size=30))
def test_kappa_is_symmetric_and_bounded(a, b):
    n = min(len(a), len(b))
    a, b = a[:n], b[:n]
    k = realeval.kappa_binary(a, b)
    k2 = realeval.kappa_binary(b, a)
    assert (k is None) == (k2 is None)
    if k is not None and k2 is not None:
        assert -1.0 - 1e-9 <= k <= 1.0 + 1e-9
        assert abs(k - k2) < 1e-9
    same = realeval.kappa_binary(a, a)
    assert same is None if len(set(a)) == 1 else same == 1.0


@S
@given(st.text(max_size=300))
def test_clean_text_has_no_control_chars(x):
    out = clean(x, 50)
    assert all(ord(c) >= 32 and ord(c) != 127 for c in out) and len(out) <= 53


@S
@given(st.integers(0, 40))
def test_baseline_of_a_scan_ignores_everything_in_that_scan(seed):
    traces, _ = generate(1, 1, seed)
    pairs = [(t, f) for t in traces for f in scan(t, TH)]
    kept, ignored = baseline.apply(pairs, {baseline.fingerprint(t, f) for t, f in pairs})
    assert kept == [] and len(ignored) == len(pairs)


@S
@given(st.integers(0, 40))
def test_every_detector_returns_findings_that_point_at_real_spans(seed):
    traces, _ = generate(1, 1, seed)
    for t in traces:
        ids = {s.span_id for s in t.spans}
        for fn in DETECTORS.values():
            for f in fn(t, TH):
                assert f.span_id in ids and f.trace_id == t.trace_id
        assert render(t, "R001").startswith("RUN R001")

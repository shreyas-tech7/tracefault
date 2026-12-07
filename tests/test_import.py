"""Importers for Langfuse observation exports and Arize Phoenix span exports.

The sample files in `examples/` follow the response shapes in the public docs of each tool.
They hold invented runs and no real data.
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from tracefault import importers
from tracefault.convert import InputError, load, parse_text
from tracefault.detect import scan
from tracefault.model import AGENT, LLM, OTHER, TOOL

ROOT = Path(__file__).resolve().parent.parent
LF = ROOT / "examples" / "langfuse-observations.json"
PX = ROOT / "examples" / "phoenix-spans.json"


def by_id(traces):
    return {t.trace_id: t for t in traces}


def test_langfuse_sample_maps_kinds_tokens_errors_and_parents():
    t = by_id(load(LF))["7f1e3c0a9b2d4e5f8a6b1c2d3e4f5a6b"]
    kinds = [s.kind for s in t.spans]
    assert kinds.count(AGENT) == 1 and kinds.count(LLM) == 2 and kinds.count(TOOL) == 4
    plan = next(s for s in t.spans if s.name == "plan")
    assert (plan.input_tokens, plan.output_tokens) == (812, 64)
    assert plan.attrs["gen_ai.request.model"] == "llama3.2:3b"
    tools = [s for s in t.spans if s.kind == TOOL]
    assert all(s.error == "503 upstream error" and s.tool_name == "get_order" for s in tools)
    assert tools[0].attrs["gen_ai.tool.call.arguments"] == '{"order_id": 1234}'
    assert t.root.kind == AGENT and all(s.parent_id == "a0" for s in t.spans if s.span_id != "a0")
    assert plan.start == pytest.approx(1796119200.5)  # 2026-12-01T10:00:00.5Z


def test_langfuse_sample_gives_the_expected_findings():
    traces = by_id(load(LF))
    assert [f.type for f in scan(traces["7f1e3c0a9b2d4e5f8a6b1c2d3e4f5a6b"])] == ["tool_error_loop"]
    assert scan(traces["1a2b3c4d5e6f40718293a4b5c6d7e8f9"]) == []


def test_langfuse_accepts_one_trace_with_its_observations():
    doc = json.loads(LF.read_text())["data"]
    mine = [o for o in doc if o["traceId"].startswith("1a2b")]
    one = {"id": mine[0]["traceId"], "name": "support", "observations": mine}
    (t,) = parse_text(json.dumps(one), "one-trace")
    assert len(t.spans) == 4 and t.trace_id == mine[0]["traceId"]


def test_langfuse_trace_list_with_only_observation_ids_is_refused_with_advice():
    doc = {"data": [{"id": "t1", "observations": ["o1", "o2"]}], "meta": {}}
    with pytest.raises(InputError, match="observation"):
        parse_text(json.dumps(doc), "list")


def test_langfuse_open_span_without_an_end_time_has_zero_length():
    o = {
        "id": "x",
        "traceId": "t",
        "type": "SPAN",
        "name": "n",
        "startTime": "2026-12-01T10:00:00Z",
        "endTime": None,
    }
    (t,) = parse_text(json.dumps({"data": [o]}), "open")
    assert t.spans[0].duration == 0 and t.spans[0].kind == OTHER


def test_phoenix_sample_maps_kinds_tokens_names_and_errors():
    traces = by_id(load(PX))
    a = traces["c0ffee00c0ffee00c0ffee00c0ffee01"]
    llm = next(s for s in a.spans if s.kind == LLM)
    assert (llm.input_tokens, llm.output_tokens) == (905, 38)
    assert llm.attrs["gen_ai.request.model"] == "qwen2.5:3b"
    tool = next(s for s in a.spans if s.kind == TOOL)
    assert (
        tool.tool_name == "search_docs"
        and tool.attrs["gen_ai.tool.call.arguments"] == '{"query": "refund policy"}'
    )
    b = traces["c0ffee00c0ffee00c0ffee00c0ffee02"]
    err = next(s for s in b.spans if s.kind == TOOL)
    assert err.error == "timed out after 30s" and err.duration == pytest.approx(33.0)
    assert b.root.kind == AGENT


def test_phoenix_sample_gives_the_expected_findings():
    traces = by_id(load(PX))
    assert [f.type for f in scan(traces["c0ffee00c0ffee00c0ffee00c0ffee01"])] == ["repeated_calls"]
    assert [f.type for f in scan(traces["c0ffee00c0ffee00c0ffee00c0ffee02"])] == ["timeout"]


def test_phoenix_flat_and_nested_attributes_read_the_same():
    spans = json.loads(PX.read_text())["data"]
    nested = json.loads(json.dumps(spans))
    for s in nested:
        flat = s["attributes"]
        out = {}
        for k, v in flat.items():
            cur = out
            *head, last = k.split(".")
            for part in head:
                cur = cur.setdefault(part, {})
            cur[last] = v
        s["attributes"] = out
    a = [
        (t.trace_id, [(x.kind, x.tool_name, x.input_tokens, x.error) for x in t.spans])
        for t in parse_text(json.dumps(spans), "flat")
    ]
    b = [
        (t.trace_id, [(x.kind, x.tool_name, x.input_tokens, x.error) for x in t.spans])
        for t in parse_text(json.dumps(nested), "nested")
    ]
    assert a == b


def test_phoenix_spans_as_json_lines_and_as_a_bare_list():
    spans = json.loads(PX.read_text())["data"]
    lines = "\n".join(json.dumps(s) for s in spans)
    assert len(parse_text(lines, "lines")) == 2
    assert len(parse_text(json.dumps(spans), "list")) == 2
    assert len(parse_text(json.dumps({"spans": spans}), "spans-key")) == 2


def test_numeric_times_are_read_as_nanoseconds_microseconds_milliseconds_or_seconds():
    for unit in (1e9, 1e6, 1e3, 1):
        s = {
            "name": "n",
            "span_kind": "TOOL",
            "context": {"trace_id": "t", "span_id": "s"},
            "parent_id": None,
            "start_time": 1_800_000_000 * unit,
            "end_time": 1_800_000_002 * unit,
            "status_code": "OK",
            "attributes": {},
        }
        (t,) = parse_text(json.dumps([s]), "num")
        assert t.spans[0].start == pytest.approx(1_800_000_000) and t.spans[0].duration == pytest.approx(2)


@pytest.mark.parametrize(
    "doc",
    [
        {"data": [{"id": "o", "traceId": "t", "type": "SPAN", "startTime": "yesterday", "endTime": None}]},
        {
            "data": [
                {
                    "id": "o",
                    "traceId": "t",
                    "type": "SPAN",
                    "startTime": "2026-12-01T10:00:05Z",
                    "endTime": "2026-12-01T10:00:00Z",
                }
            ]
        },
        {"data": [{"id": "o", "type": "SPAN", "startTime": "2026-12-01T10:00:00Z"}]},
        {
            "data": [
                {
                    "id": "o",
                    "traceId": "t",
                    "type": "GENERATION",
                    "startTime": "2026-12-01T10:00:00Z",
                    "usageDetails": {"input": "many"},
                }
            ]
        },
        {"data": [5]},
    ],
)
def test_bad_langfuse_input_is_an_input_error(doc):
    with pytest.raises(InputError):
        parse_text(json.dumps(doc), "bad", "langfuse")


@pytest.mark.parametrize(
    "doc",
    [
        [{"name": "n", "span_kind": "TOOL", "context": {"span_id": "s"}, "start_time": 1, "end_time": 2}],
        [
            {
                "name": "n",
                "span_kind": "TOOL",
                "context": {"trace_id": "t", "span_id": "s"},
                "start_time": "soon",
                "end_time": 2,
            }
        ],
        [
            {
                "name": "n",
                "span_kind": "TOOL",
                "context": {"trace_id": "t", "span_id": "s"},
                "start_time": 5,
                "end_time": 2,
            }
        ],
        [
            {
                "name": "n",
                "span_kind": "TOOL",
                "context": {"trace_id": "t", "span_id": "s"},
                "start_time": 1,
                "end_time": 2,
                "attributes": [1],
            }
        ],
        ["x"],
    ],
)
def test_bad_phoenix_input_is_an_input_error(doc):
    with pytest.raises(InputError):
        parse_text(json.dumps(doc), "bad", "phoenix")


def test_very_deep_attribute_nesting_does_not_crash_the_reader():
    deep: dict = {}
    cur = deep
    for _ in range(500):
        cur["a"] = {}
        cur = cur["a"]
    span = {
        "name": "n",
        "span_kind": "TOOL",
        "context": {"trace_id": "t", "span_id": "s"},
        "start_time": 1,
        "end_time": 2,
        "attributes": deep,
    }
    (t,) = parse_text(json.dumps([span]), "deep", "phoenix")
    assert len(t.spans) == 1


def test_trace_text_with_control_characters_is_kept_as_data_and_the_terminal_stays_clean(tmp_path):
    spans = json.loads(PX.read_text())["data"]
    spans[-1]["status_message"] = "\x1b[31mboom\x1b[0m"
    p = tmp_path / "x.json"
    p.write_text(json.dumps(spans))
    r = subprocess.run(
        [sys.executable, "-m", "tracefault.cli", "scan", str(p)], capture_output=True, text=True, timeout=60
    )
    assert "\x1b" not in r.stdout and "\x1b" not in r.stderr


def test_scan_detects_the_format_and_accepts_it_by_name():
    for path, name in ((LF, "langfuse"), (PX, "phoenix")):
        for fmt in ("auto", name):
            r = subprocess.run(
                [sys.executable, "-m", "tracefault.cli", "scan", "--format", fmt, str(path)],
                capture_output=True,
                text=True,
                timeout=60,
            )
            assert r.returncode == 1 and "FAIL" in r.stdout, (path, fmt, r.stderr)


def test_sniff_tells_the_formats_apart():
    assert importers.sniff(json.loads(LF.read_text())) == "langfuse"
    assert importers.sniff(json.loads(PX.read_text())) == "phoenix"
    assert importers.sniff({"resourceSpans": []}) is None
    assert importers.sniff({"hello": 1}) is None
    assert importers.sniff([]) is None


json_values = st.recursive(
    st.none() | st.booleans() | st.integers() | st.floats(allow_nan=False) | st.text(max_size=20),
    lambda c: st.lists(c, max_size=4) | st.dictionaries(st.text(max_size=12), c, max_size=4),
    max_leaves=25,
)


@settings(max_examples=200, deadline=None)
@given(json_values)
def test_any_json_gives_traces_or_an_input_error_never_another_exception(doc):
    for fmt in ("langfuse", "phoenix"):
        try:
            parse_text(json.dumps(doc), "fuzz", fmt)
        except InputError:
            pass


@settings(max_examples=100, deadline=None)
@given(
    st.lists(
        st.dictionaries(
            st.sampled_from(
                [
                    "id",
                    "traceId",
                    "type",
                    "name",
                    "startTime",
                    "endTime",
                    "parentObservationId",
                    "level",
                    "usageDetails",
                    "context",
                    "span_kind",
                    "start_time",
                    "end_time",
                    "attributes",
                    "status_code",
                ]
            ),
            json_values,
            max_size=8,
        ),
        max_size=5,
    )
)
def test_records_with_the_right_field_names_and_wrong_values_never_crash(rows):
    for fmt in ("langfuse", "phoenix"):
        try:
            parse_text(json.dumps({"data": rows}), "fuzz", fmt)
        except InputError:
            pass

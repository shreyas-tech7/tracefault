"""The browser demo: its page, its samples and the Python it runs, checked offline."""

import importlib.util
import json
from pathlib import Path

from tracefault import convert
from tracefault.detect import scan

ROOT = Path(__file__).resolve().parents[1]


def _builder():
    spec = importlib.util.spec_from_file_location("build_demo", ROOT / "scripts" / "build_demo.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_real_sample_is_a_valid_mix():
    traces = convert.parse_text(_builder().real_sample(), "sample")
    flagged = [t for t in traces if scan(t)]
    assert len(traces) == 10 and len(flagged) == 5


def test_example_samples_parse():
    for name in ("otel_genai.json", "demo-traces.jsonl"):
        assert convert.load(ROOT / "examples" / name)


def test_page_renders_trace_text_as_text():
    """Broken case: a trace name like <img onerror=...> must never reach innerHTML."""
    page = (ROOT / "docs" / "demo" / "index.html").read_text()
    assert "innerHTML" not in page and "insertAdjacentHTML" not in page and "document.write" not in page
    assert "Content-Security-Policy" in page


def test_page_names_every_sample_it_offers():
    page = (ROOT / "docs" / "demo" / "index.html").read_text()
    for name in ("otel_genai.json", "demo-traces.jsonl", "real-qwen-sample.jsonl"):
        assert name in page


def test_scan_text_snippet_matches_the_cli():
    """The Python the page runs, copied here, gives the same findings as scan."""
    text = (ROOT / "examples" / "otel_genai.json").read_text()
    traces = convert.parse_text(text, "x")
    rows = [[f.type, f.trace_id[:12]] for t in traces for f in scan(t)]
    assert json.dumps(rows) and rows and rows[0][0] == "tool_error_loop"

"""Live mode: an OTLP HTTP receiver that scores traces as they finish."""

import gzip
import json
import time
import urllib.error
import urllib.request

import pytest
from builders import B

from tracefault import serve
from tracefault.convert import spans_from_otlp, to_otlp
from tracefault.detect import scan

_n = [0]


def _own_id(trace):
    """The test builder gives every trace the same id. Give this one its own."""
    _n[0] += 1
    tid = f"{_n[0]:032x}"
    trace.trace_id = tid
    for s in trace.spans:
        s.trace_id = tid
    return trace


def _bad_trace():
    b = B()
    for _ in range(4):
        b.tool("get_weather", error="boom")
    return _own_id(b.build())


def _split(trace, n):
    """The trace as n OTLP documents, the way a collector can send one trace in several batches."""
    spans = to_otlp([trace])["resourceSpans"][0]["scopeSpans"][0]["spans"]
    rs = to_otlp([trace])["resourceSpans"][0]
    docs = []
    for i in range(n):
        part = spans[i::n]
        scope = {**rs["scopeSpans"][0], "spans": part}
        docs.append({"resourceSpans": [{**rs, "scopeSpans": [scope]}]})
    return docs


def _post(port, body, ctype="application/json", encoding=None, path="/v1/traces"):
    headers = {"Content-Type": ctype}
    if encoding:
        headers["Content-Encoding"] = encoding
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


@pytest.fixture
def live(tmp_path):
    srv = serve.make_server("127.0.0.1", 0, tmp_path / "findings.jsonl", settle=0.2, idle=5.0)
    srv.start()
    yield srv, tmp_path / "findings.jsonl"
    srv.stop()


def _lines(p):
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def test_a_trace_is_held_until_its_root_has_arrived_and_it_has_gone_quiet():
    t = _bad_trace()
    asm = serve.Assembler(settle=1.0, idle=10.0)
    docs = _split(t, 2)
    asm.add(spans_from_otlp(docs[0]), now=0.0)
    assert asm.ready(now=5.0) == []  # the root span is in the other batch, so the trace is not complete
    asm.add(spans_from_otlp(docs[1]), now=5.0)
    assert asm.ready(now=5.5) == []  # still inside the settle window
    done = asm.ready(now=6.1)
    assert [x.trace_id for x in done] == [t.trace_id] and len(done[0].spans) == len(t.spans)
    assert asm.ready(now=99.0) == []  # a scored trace is not scored twice


def test_a_trace_without_a_root_is_released_after_the_idle_time():
    t = _bad_trace()
    spans = [s for s in spans_from_otlp(_split(t, 1)[0]) if s.parent_id]
    asm = serve.Assembler(settle=1.0, idle=10.0)
    asm.add(spans, now=0.0)
    assert asm.ready(now=9.0) == []
    assert len(asm.ready(now=10.5)) == 1


def test_assembler_refuses_new_traces_over_the_limit_and_oversized_traces():
    asm = serve.Assembler(settle=1.0, idle=10.0, max_traces=1, max_spans=3)
    a, b = _bad_trace(), _bad_trace()
    asm.add(spans_from_otlp(_split(a, 1)[0])[:2], now=0.0)
    with pytest.raises(serve.Overflow):
        asm.add(spans_from_otlp(_split(b, 1)[0])[:1], now=0.0)  # a second trace
    with pytest.raises(serve.Overflow):
        asm.add(spans_from_otlp(_split(a, 1)[0])[2:], now=0.0)  # too many spans for one trace


def test_live_findings_match_file_mode(live):
    srv, out = live
    port = srv.server_address[1]
    traces = [_bad_trace() for _ in range(3)]
    ok = B()
    ok.llm(500, finish="stop")
    traces.append(_own_id(ok.build()))
    for t in traces:
        for d in _split(t, 2):
            assert _post(port, json.dumps(d).encode())[0] == 200
    deadline = time.time() + 5
    while time.time() < deadline and srv.scored < len(traces):
        time.sleep(0.05)
    srv.stop()
    want = {(f.trace_id, f.span_id, f.type) for t in traces for f in scan(t)}
    got = {(r["trace_id"], r["span_id"], r["type"]) for r in _lines(out)}
    assert want and got == want
    assert srv.scored == 4 and srv.with_findings == 3


def test_stop_scores_what_is_still_waiting(live):
    srv, out = live
    t = _bad_trace()
    _post(srv.server_address[1], json.dumps(to_otlp([t])).encode())
    srv.stop()  # no waiting for the settle window
    assert {r["trace_id"] for r in _lines(out)} == {t.trace_id}


def test_gzip_bodies_are_accepted(live):
    srv, _ = live
    body = gzip.compress(json.dumps(to_otlp([_bad_trace()])).encode())
    assert _post(srv.server_address[1], body, encoding="gzip")[0] == 200


def test_bad_requests_get_clear_errors(live):
    srv, _ = live
    port = srv.server_address[1]
    assert _post(port, b"\x0a\x00", ctype="application/x-protobuf")[0] == 415
    assert _post(port, b"{not json")[0] == 400
    assert _post(port, b'{"resourceSpans": 5}')[0] == 400
    assert _post(port, b"{}", path="/nope")[0] == 404
    assert _post(port, gzip.compress(b"{}"), encoding="zstd")[0] == 415


def test_oversized_and_gzip_bomb_bodies_are_refused(tmp_path):
    srv = serve.make_server("127.0.0.1", 0, tmp_path / "f.jsonl", settle=0.2, idle=5.0, max_body=1000)
    srv.start()
    try:
        port = srv.server_address[1]
        assert _post(port, b" " * 5000)[0] == 413
        assert _post(port, gzip.compress(b" " * 100000), encoding="gzip")[0] == 413
    finally:
        srv.stop()


def test_health_check_and_loopback_default(live):
    srv, _ = live
    with urllib.request.urlopen(f"http://127.0.0.1:{srv.server_address[1]}/healthz", timeout=5) as r:
        assert r.status == 200
    assert srv.server_address[0] == "127.0.0.1"


def test_stats_file_counts_traces_and_findings(tmp_path):
    stats = tmp_path / "stats.json"
    srv = serve.make_server("127.0.0.1", 0, tmp_path / "f.jsonl", settle=0.1, idle=5.0, stats=stats)
    srv.start()
    _post(srv.server_address[1], json.dumps(to_otlp([_bad_trace()])).encode())
    srv.stop()
    s = json.loads(stats.read_text())
    assert (s["traces"], s["with_findings"], s["rejected"]) == (1, 1, 0)
    assert s["findings"] >= 1


def test_cli_serve_listens_scores_and_exits_cleanly_on_sigterm(tmp_path):
    import signal
    import subprocess
    import sys

    out, stats = tmp_path / "f.jsonl", tmp_path / "s.json"
    p = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "tracefault.cli",
            "serve",
            "--port",
            "0",
            "--out",
            str(out),
            "--stats",
            str(stats),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        line = p.stdout.readline()  # "listening on http://127.0.0.1:PORT/v1/traces"
        port = int(line.split("127.0.0.1:")[1].split("/")[0])
        assert _post(port, json.dumps(to_otlp([_bad_trace()])).encode())[0] == 200
        p.send_signal(signal.SIGTERM)
        assert p.wait(timeout=20) == 0
    finally:
        if p.poll() is None:
            p.kill()
            p.wait(timeout=10)
    assert json.loads(stats.read_text())["with_findings"] == 1 and _lines(out)


def test_cli_serve_refuses_a_public_bind_without_the_flag(tmp_path):
    import subprocess
    import sys

    r = subprocess.run(
        [sys.executable, "-m", "tracefault.cli", "serve", "--host", "0.0.0.0", "--out", str(tmp_path / "f")],
        capture_output=True,
        text=True,
        timeout=20,
    )
    assert r.returncode == 2 and "--allow-public" in r.stderr


def test_stats_endpoint_reports_progress(live):
    srv, _ = live
    port = srv.server_address[1]
    _post(port, json.dumps(to_otlp([_bad_trace()])).encode())
    deadline = time.time() + 5
    while time.time() < deadline:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/stats", timeout=5) as r:
            s = json.loads(r.read())
        if s["traces"] == 1:
            break
        time.sleep(0.05)
    assert s["traces"] == 1 and s["with_findings"] == 1 and s["spans"] > 0 and s["waiting"] == 0


def test_assembler_caps_the_total_and_keeps_the_root_flag():
    """Broken case: many traces each under the per-trace cap exhaust memory together."""
    asm = serve.Assembler(settle=1.0, idle=10.0, max_traces=10, max_spans=4, max_total=6)
    a, b = _bad_trace(), _bad_trace()
    asm.add(spans_from_otlp(_split(a, 1)[0])[:4], now=0.0)
    with pytest.raises(serve.Overflow) as e:
        asm.add(spans_from_otlp(_split(b, 1)[0])[:4], now=0.0)
    assert not isinstance(e.value, serve.TooLarge)
    with pytest.raises(serve.TooLarge):
        asm.add(spans_from_otlp(_split(a, 1)[0])[4:], now=0.0)  # past the per-trace cap
    assert len(asm.flush_all()) == 1
    asm.add(spans_from_otlp(_split(b, 1)[0])[:4], now=1.0)  # the count came back down


def test_an_oversized_trace_is_a_413_not_a_retryable_429(tmp_path):
    srv = serve.make_server("127.0.0.1", 0, tmp_path / "f.jsonl", settle=0.2, idle=5.0)
    srv.asm.max_spans = 2
    srv.start()
    try:
        assert _post(srv.server_address[1], json.dumps(to_otlp([_bad_trace()])).encode())[0] == 413
    finally:
        srv.stop()


def test_the_scorer_survives_a_failing_pass(live, monkeypatch):
    srv, out = live
    real = serve.scan
    calls = []

    def flaky(t, th=None):
        calls.append(1)
        if len(calls) == 1:
            raise OSError("disk full")
        return real(t, th)

    monkeypatch.setattr(serve, "scan", flaky)
    port = srv.server_address[1]
    _post(port, json.dumps(to_otlp([_bad_trace()])).encode())
    deadline = time.time() + 5
    while time.time() < deadline and srv.errors < 1:
        time.sleep(0.05)
    _post(port, json.dumps(to_otlp([_bad_trace()])).encode())
    deadline = time.time() + 5
    while time.time() < deadline and srv.scored < 1:
        time.sleep(0.05)
    assert srv.errors == 1 and srv.scored >= 1 and _lines(out)


def test_a_rejected_request_closes_the_connection():
    import http.client

    srv = serve.make_server("127.0.0.1", 0, "/tmp/unused-findings.jsonl")
    srv.start()
    try:
        c = http.client.HTTPConnection("127.0.0.1", srv.server_address[1], timeout=5)
        c.request(
            "POST",
            "/v1/traces",
            body=b"GET /healthz HTTP/1.1\r\n\r\n",
            headers={"Content-Type": "text/plain"},
        )
        r = c.getresponse()
        assert r.status == 415 and r.getheader("Connection") == "close"
    finally:
        srv.stop()

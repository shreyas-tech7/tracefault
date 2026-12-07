"""Live mode: an OTLP HTTP receiver that scores each trace when it finishes.

Point an OpenTelemetry Collector (or any OTLP/HTTP exporter set to JSON) at
`http://HOST:PORT/v1/traces`. Spans arrive in batches and a trace can be spread over several
batches. The assembler holds a trace until its root span has arrived and no new span has come
for `settle` seconds, or until nothing has come for `idle` seconds. Then it runs the same
detectors as `tracefault scan` and appends one JSON line per finding to the output file.

Only OTLP JSON is read (`Content-Type: application/json`, optionally gzip). Protobuf is refused with
415, because decoding it needs a dependency and `src/` uses the standard library only. In the
Collector set `encoding: json` on the `otlphttp` exporter.

Request bodies are untrusted: size limits apply before and after decompression, and the number of
traces and spans held in memory is capped.
"""

from __future__ import annotations

import json
import sys
import threading
import time
import zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from .convert import InputError, spans_from_otlp
from .detect import load_thresholds, scan
from .model import Span, Trace

MAX_BODY = 16 * 1024 * 1024


class Overflow(Exception):
    """Too many traces or too many spans are waiting. The sender may retry later."""


class TooLarge(Overflow):
    """One trace is over the span cap. Retrying cannot help, so this is not a retryable status."""


class Assembler:
    """Collect spans by trace id and say when a trace is complete."""

    def __init__(
        self,
        settle: float = 1.0,
        idle: float = 10.0,
        max_traces: int = 5000,
        max_spans: int = 20000,
        max_total: int = 500000,
    ):
        self.settle, self.idle = settle, idle
        self.max_traces, self.max_spans, self.max_total = max_traces, max_spans, max_total
        self._spans: dict[str, list[Span]] = {}
        self._last: dict[str, float] = {}
        self._root: set[str] = set()
        self._total = 0

    def add(self, spans: list[Span], now: float) -> None:
        by: dict[str, list[Span]] = {}
        for s in spans:
            by.setdefault(s.trace_id, []).append(s)
        new = [t for t in by if t not in self._spans]
        if len(self._spans) + len(new) > self.max_traces:
            raise Overflow("too many traces are waiting")
        for tid, ss in by.items():
            if len(self._spans.get(tid, [])) + len(ss) > self.max_spans:
                raise TooLarge(f"trace {tid[:16]} has too many spans")
        if self._total + len(spans) > self.max_total:
            raise Overflow("too many spans are waiting")
        for tid, ss in by.items():
            self._spans.setdefault(tid, []).extend(ss)
            self._last[tid] = now
            if any(s.parent_id is None for s in ss):
                self._root.add(tid)
        self._total += len(spans)

    def ready(self, now: float) -> list[Trace]:
        out = []
        for tid in list(self._spans):
            quiet = now - self._last[tid]
            has_root = tid in self._root
            if (has_root and quiet >= self.settle) or quiet >= self.idle:
                out.append(self._pop(tid))
        return out

    def flush_all(self) -> list[Trace]:
        return [self._pop(tid) for tid in list(self._spans)]

    def _pop(self, tid: str) -> Trace:
        self._last.pop(tid, None)
        self._root.discard(tid)
        spans = self._spans.pop(tid)
        self._total -= len(spans)
        return Trace(tid, spans)


def _inflate(body: bytes, limit: int) -> bytes:
    """Gunzip with a cap on the output, so a small body cannot unpack to gigabytes."""
    d = zlib.decompressobj(16 + zlib.MAX_WBITS)
    out = d.decompress(body, limit + 1)
    if len(out) > limit or d.unconsumed_tail:
        raise OverflowError("body too large after decompression")
    return out


class LiveServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(
        self,
        addr: tuple[str, int],
        out: Path,
        th: dict[str, Any],
        settle: float,
        idle: float,
        max_body: int,
        stats: Path | None,
    ):
        super().__init__(addr, _Handler)
        self.out, self.th, self.stats_path, self.max_body = Path(out), th, stats, max_body
        self.asm = Assembler(settle, idle)
        self.lock = threading.Lock()
        self.scored = self.with_findings = self.findings = self.rejected = self.spans = self.errors = 0
        self._halt = threading.Event()
        self._workers: list[threading.Thread] = []
        self._stopped = False

    def start(self) -> None:
        self.out.parent.mkdir(parents=True, exist_ok=True)
        self.out.touch()
        for fn in (self.serve_forever, self._flusher):
            t = threading.Thread(target=fn, daemon=True)
            t.start()
            self._workers.append(t)

    def _flusher(self) -> None:
        while not self._halt.wait(0.1):
            try:
                with self.lock:
                    done = self.asm.ready(time.monotonic())
                self._score(done)
            except Exception as e:  # noqa: BLE001  (the scorer must outlive one bad pass)
                self._fail(e)

    def _fail(self, e: Exception) -> None:
        with self.lock:
            self.errors += 1
        print(f"tracefault serve: scoring error: {e.__class__.__name__}: {str(e)[:200]}", file=sys.stderr)

    def _score(self, traces: list[Trace]) -> None:
        if not traces:
            return
        lines = []
        with self.lock:
            for t in traces:
                fs = scan(t, self.th)
                self.scored += 1
                self.with_findings += bool(fs)
                self.findings += len(fs)
                lines += [json.dumps({**f.__dict__, "scored_at": time.time()}) + "\n" for f in fs]
        if lines:
            with self.out.open("a", encoding="utf-8") as fh:
                fh.writelines(lines)

    def ingest(self, spans: list[Span]) -> None:
        with self.lock:
            self.asm.add(spans, time.monotonic())
            self.spans += len(spans)

    def progress(self) -> dict[str, int]:
        with self.lock:
            return {
                "traces": self.scored,
                "with_findings": self.with_findings,
                "findings": self.findings,
                "rejected": self.rejected,
                "errors": self.errors,
                "spans": self.spans,
                "waiting": len(self.asm._spans),
            }

    def stop(self) -> None:
        """Stop listening, then score every trace that is still waiting."""
        if self._stopped:
            return
        self._stopped = True
        self._halt.set()
        self.shutdown()
        self.server_close()
        for t in self._workers:
            t.join(timeout=5)
        with self.lock:
            rest = self.asm.flush_all()
        try:
            self._score(rest)
        except Exception as e:  # noqa: BLE001
            self._fail(e)
        if self.stats_path:
            self.stats_path.write_text(
                json.dumps(
                    {
                        "traces": self.scored,
                        "with_findings": self.with_findings,
                        "findings": self.findings,
                        "rejected": self.rejected,
                        "errors": self.errors,
                    },
                    indent=1,
                )
                + "\n"
            )


class _Handler(BaseHTTPRequestHandler):
    server: LiveServer
    protocol_version = "HTTP/1.1"
    timeout = 30  # a stalled sender cannot hold a thread for ever

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002  (name fixed by the base class)
        pass

    def _send(self, code: int, obj: dict[str, Any] | None = None) -> None:
        body = json.dumps(obj if obj is not None else {}).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if self.close_connection:
            self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(body)

    def _reject(self, code: int, why: str) -> None:
        with self.server.lock:
            self.server.rejected += 1
        self.close_connection = True  # the body was not read, so it must not be parsed as a request
        self._send(code, {"error": why})

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/healthz":
            self._send(200, {"status": "ok"})
        elif self.path == "/stats":
            self._send(200, dict(self.server.progress()))
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/v1/traces":
            return self._reject(404, "only /v1/traces is served")
        ctype = (self.headers.get("Content-Type") or "").split(";")[0].strip().lower()
        if ctype != "application/json":
            return self._reject(415, "send OTLP JSON (application/json). In the Collector set encoding: json")
        enc = (self.headers.get("Content-Encoding") or "identity").strip().lower()
        if enc not in ("identity", "gzip"):
            return self._reject(415, "only gzip or no Content-Encoding is accepted")
        try:
            n = int(self.headers.get("Content-Length", ""))
        except ValueError:
            return self._reject(411, "Content-Length is required")
        if n < 0 or n > self.server.max_body:
            self.close_connection = True
            return self._reject(413, "body too large")
        body = self.rfile.read(n)
        try:
            if enc == "gzip":
                body = _inflate(body, self.server.max_body)
            doc = json.loads(body)
            spans = spans_from_otlp(doc)
        except OverflowError:
            return self._reject(413, "body too large after decompression")
        except (zlib.error, ValueError, InputError, RecursionError) as e:  # JSONDecodeError is a ValueError
            return self._reject(400, str(e)[:200])
        try:
            self.server.ingest(spans)
        except TooLarge as e:
            return self._reject(413, str(e))
        except Overflow as e:
            return self._reject(429, str(e))
        self._send(200, {"partialSuccess": {}})


def make_server(
    host: str,
    port: int,
    out: str | Path,
    settle: float = 1.0,
    idle: float = 10.0,
    max_body: int = MAX_BODY,
    stats: str | Path | None = None,
    th: dict[str, Any] | None = None,
) -> LiveServer:
    return LiveServer(
        (host, port),
        Path(out),
        th or load_thresholds(),
        settle,
        idle,
        max_body,
        Path(stats) if stats else None,
    )

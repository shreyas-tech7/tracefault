"""Run a real replay and a real scan, then draw the terminal session as docs/demo.svg.

The output is the captured output of these commands, not typed text:
  tracefault record --mode replay ...   (offline, from the committed cache)
  tracefault scan <the replayed traces>

Usage: python scripts/make_demo_svg.py
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN = ROOT / "results" / "record" / "r3-persistent-2026-12-04"
CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
MAX_LINES = 22
LINE_H = 20
STEP = 0.35  # seconds between lines


def sh(args: list[str]) -> tuple[int, str]:
    p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=300)  # noqa: S603
    return p.returncode, CTRL.sub("", p.stdout + p.stderr)


def main() -> int:
    meta = json.loads((RUN / "meta.json").read_text())
    tf = [sys.executable, "-m", "tracefault.cli"]
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        req = tmp / "request.json"
        req.write_text(json.dumps(meta["request"]))
        out = tmp / "replay"
        cmd1 = (
            "tracefault record --mode replay --model qwen2.5:3b --shard 0 "
            "--cache results/record/r3-persistent-2026-12-04/cache-qwen2-5-3b.jsonl.gz --out replay/"
        )
        code1, out1 = sh(
            [*tf, "record", "--request", str(req), "--model", "qwen2.5:3b", "--shard", "0", "--mode", "replay",
             "--cache", str(RUN / "cache-qwen2-5-3b.jsonl.gz"), "--out", str(out)]
        )  # fmt: skip
        files = sorted(out.glob("traces-*.jsonl"))
        cmd2 = "tracefault scan replay/traces-*.jsonl"
        code2, out2 = sh([*tf, "scan", *map(str, files)])
        out2 = out2.replace(str(out) + "/", "replay/")
        # Display only: shorten the 32 and 16 character ids to eight so the lines fit.
        out2 = re.sub(r"\b(trace|span)=([0-9a-f]{8})[0-9a-f]+", r"\1=\2", out2)
    rows: list[tuple[str, str]] = [
        (
            "cmd",
            "$ "
            + cmd1.replace("--cache results/record/r3-persistent-2026-12-04/", "--cache ")
            .replace(" --shard 0", "")
            .replace(" --out replay/", ""),
        )
    ]
    rows += [("out", line) for line in (out1.strip().splitlines() or [f"(exit {code1})"])[:4]]
    rows.append(("cmd", "$ " + cmd2))
    rows += [
        ("out", line if len(line) <= 100 else line[:99] + "…")
        for line in out2.strip().splitlines()[: MAX_LINES - len(rows) - 2]
    ]
    rows.append(("cmd", f"$ echo $?   # {code2}: failures found, the CI step would fail"))
    height = LINE_H * len(rows) + 48
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{height}" viewBox="0 0 860 {height}" '
        'role="img" aria-label="Terminal session: replay a recorded run offline, then scan it">',
        "<style>text{font:13px ui-monospace,Menlo,Consolas,monospace;fill:#d6deeb;white-space:pre}"
        ".c{fill:#7fdbca}.o{fill:#d6deeb}"
        "@keyframes show{from{opacity:0}to{opacity:1}}"
        ".l{opacity:0;animation:show .01s forwards}"
        "@media (prefers-reduced-motion:reduce){.l{opacity:1;animation:none}}</style>",
        f'<rect width="860" height="{height}" rx="8" fill="#011627"/>',
        '<circle cx="20" cy="18" r="6" fill="#ff5f56"/><circle cx="40" cy="18" r="6" fill="#ffbd2e"/>'
        '<circle cx="60" cy="18" r="6" fill="#27c93f"/>',
    ]
    for i, (kind, text) in enumerate(rows):
        y = 48 + i * LINE_H
        cls = "c" if kind == "cmd" else "o"
        parts.append(
            f'<text class="l {cls}" x="16" y="{y}" style="animation-delay:{i * STEP:.2f}s">{html.escape(text)}</text>'
        )
    parts.append("</svg>")
    (ROOT / "docs" / "demo.svg").write_text("\n".join(parts) + "\n")
    print(f"wrote docs/demo.svg ({len(rows)} lines, replay exit {code1}, scan exit {code2})")
    return 0 if code1 == 0 and code2 == 1 else 1


if __name__ == "__main__":
    raise SystemExit(main())

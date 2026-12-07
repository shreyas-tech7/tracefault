"""Assemble the browser demo into OUT/demo: the wheel, sample traces and (optionally) Pyodide.

Usage: python scripts/build_demo.py OUT [--pyodide DIR] [--wheel FILE]

The page in docs/demo/index.html loads `tracefault.whl`, `samples/*` and `pyodide/` from its own
folder, so the demo works with no third-party host.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from tracefault import convert
from tracefault.detect import scan

ROOT = Path(__file__).resolve().parent.parent
RUN = ROOT / "results" / "record" / "r3-persistent-2026-12-04"


def real_sample(n_flagged: int = 5, n_clean: int = 5) -> str:
    """A small mix of replayed real-model traces, flagged and clean, in JSON Lines."""
    traces = convert.load(RUN / "traces-qwen2-5-3b.jsonl.gz")
    flagged = [t for t in traces if scan(t)][:n_flagged]
    clean = [t for t in traces if not scan(t)][:n_clean]
    return convert.to_jsonl(flagged + clean)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--pyodide", help="folder with pyodide.mjs, the wasm and the stdlib zip")
    ap.add_argument("--wheel", help="a built tracefault wheel (default: build one)")
    a = ap.parse_args()
    out = Path(a.out) / "demo"
    shutil.copytree(ROOT / "docs" / "demo", out, dirs_exist_ok=True)
    (out / "samples").mkdir(exist_ok=True)
    for name in ("otel_genai.json", "demo-traces.jsonl"):
        shutil.copy(ROOT / "examples" / name, out / "samples" / name)
    (out / "samples" / "real-qwen-sample.jsonl").write_text(real_sample())
    wheel = Path(a.wheel) if a.wheel else None
    if wheel is None:
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(  # noqa: S603
                [sys.executable, "-m", "build", "--wheel", "--outdir", td, str(ROOT)],
                check=True, capture_output=True, timeout=300,
            )  # fmt: skip
            shutil.copy(next(Path(td).glob("*.whl")), out / "tracefault.whl")
    else:
        shutil.copy(wheel, out / "tracefault.whl")
    if a.pyodide:
        shutil.copytree(a.pyodide, out / "pyodide", dirs_exist_ok=True)
    print(f"demo assembled in {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

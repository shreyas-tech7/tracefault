"""Measure the quality signals and write results/quality.json.

Runs the test suite with coverage, runs mypy --strict, and reads results/mutation.json.
The v0.1 column is fixed: it was measured on the v0.1.0-rc1 commit, see docs/build/v2/BASELINE.md.
"""

from __future__ import annotations

import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V01 = {
    "tests": 131,
    "coverage_pct": 94,
    "mypy_strict": "not run",
    "mutation_score": None,
    "commit": "411a6f9",
}


def run(cmd: list[str], timeout: int = 600) -> str:
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)  # noqa: S603
    return p.stdout + p.stderr


def main() -> int:
    py = sys.executable
    out = run([py, "-m", "pytest", "--cov=src/tracefault", "--cov-report=term", "-p", "no:cacheprovider"])
    tests = re.search(r"(\d+) passed", out)
    cov = re.search(r"TOTAL\s+\d+\s+\d+\s+(\d+)%", out)
    mypy = run([py, "-m", "mypy", "--strict", "src/tracefault"])
    mut = json.loads((ROOT / "results" / "mutation.json").read_text())
    res = {
        "date": datetime.date.today().isoformat(),
        "v0.1": V01,
        "v0.2": {
            "tests": int(tests.group(1)) if tests else None,
            "coverage_pct": int(cov.group(1)) if cov else None,
            "mypy_strict": "clean" if "Success" in mypy else "errors",
            "mutation_score": mut["score"],
            "mutants": mut["mutants"],
            "mutation_date": mut["date"],
        },
    }
    (ROOT / "results" / "quality.json").write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res, indent=2))
    return 0 if res["v0.2"]["tests"] and res["v0.2"]["mypy_strict"] == "clean" else 1


if __name__ == "__main__":
    raise SystemExit(main())

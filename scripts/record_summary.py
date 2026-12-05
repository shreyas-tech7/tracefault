"""Scan the recorded traces of one run and write results/record-summary.json.

Usage: python scripts/record_summary.py results/record/<run_id>
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from tracefault import convert
from tracefault.bench import wilson
from tracefault.detect import scan

ROOT = Path(__file__).resolve().parent.parent


def main(run_dir: str) -> int:
    d = ROOT / run_dir
    meta = json.loads((d / "meta.json").read_text())
    out: dict[str, object] = {
        "run_id": meta["run_id"],
        "date": meta["date"],
        "request": meta["request"],
        "models": {},
    }
    models = out["models"]
    assert isinstance(models, dict)
    for f in sorted(d.glob("traces-*.jsonl.gz")):
        traces = convert.load(f)
        types: Counter[str] = Counter()
        flagged = 0
        for t in traces:
            found = {x.type for x in scan(t)}
            flagged += bool(found)
            types.update(found)
        lo, hi = wilson(flagged, len(traces))
        tag = f.name.removeprefix("traces-").removesuffix(".jsonl.gz")
        models[tag] = {
            "traces": len(traces),
            "flagged": flagged,
            "rate": {"k": flagged, "n": len(traces), "rate": flagged / len(traces), "lo": lo, "hi": hi},
            "by_type": dict(sorted(types.items())),
        }
    (ROOT / "results" / "record-summary.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(models, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))

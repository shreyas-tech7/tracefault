"""Write traces as OTLP JSON lines, the format the Collector's `otlpjsonfile` receiver reads.

Each trace is cut into batches of `--batch` spans and each batch is one line, so a trace reaches
the receiver in several pieces, as it does from a real exporter. The last line of output is a JSON
summary. The Collector only accepts hex ids, so a trace with other ids is refused.

    python scripts/collector_input.py --out collector-data/traces.jsonl traces.jsonl.gz
"""

import argparse
import json
import re
import sys
from pathlib import Path

from tracefault.convert import InputError, load, to_otlp

TRACE_ID = re.compile(r"^[0-9a-f]{32}$")
SPAN_ID = re.compile(r"^[0-9a-f]{16}$")


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("files", nargs="+")
    p.add_argument("--out", required=True)
    p.add_argument("--batch", type=int, default=20, help="spans per line")
    a = p.parse_args(argv)
    try:
        traces = [t for f in a.files for t in load(f)]
    except InputError as e:
        print(f"collector_input: {e}", file=sys.stderr)
        return 2
    for t in traces:
        ids = [(t.trace_id, TRACE_ID)] + [
            (i, SPAN_ID) for s in t.spans for i in (s.span_id, s.parent_id) if i
        ]
        bad = next((i for i, rx in ids if not rx.match(i)), None)
        if bad is not None:
            print(f"collector_input: id {bad[:40]!r} is not hex of the right length", file=sys.stderr)
            return 2
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = spans = 0
    with out.open("w", encoding="utf-8") as fh:
        for t in traces:
            doc = to_otlp([t])
            rs = doc["resourceSpans"][0]
            scope = rs["scopeSpans"][0]
            for i in range(0, len(scope["spans"]), a.batch):
                part = {**scope, "spans": scope["spans"][i : i + a.batch]}
                fh.write(json.dumps({"resourceSpans": [{**rs, "scopeSpans": [part]}]}) + "\n")
                lines += 1
            spans += len(scope["spans"])
    print(json.dumps({"traces": len(traces), "spans": spans, "lines": lines}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

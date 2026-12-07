"""Compare the findings of live mode with the findings of file mode on the same traces.

`--reference` is the JSON that `tracefault scan --json` wrote. `--live` is the JSON Lines file of
`tracefault serve`, and `--stats` its counts. Exit 0 when the findings and the trace counts are the
same, 1 when not. The result is written to `--out` either way.
"""

import argparse
import json
import sys
from pathlib import Path


def key(f: dict) -> tuple:
    return (f["trace_id"], f["span_id"], f["type"], f["message"])


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--reference", required=True)
    p.add_argument("--live", required=True)
    p.add_argument("--stats", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args(argv)
    ref = json.loads(Path(a.reference).read_text())
    stats = json.loads(Path(a.stats).read_text())
    live = [json.loads(x) for x in Path(a.live).read_text().splitlines() if x.strip()]
    want, got = {key(f) for f in ref["findings"]}, {key(f) for f in live}
    res = {
        "match": want == got and ref["traces"] == stats["traces"] and len(ref["findings"]) == len(live),
        "traces": ref["traces"],
        "traces_live": stats["traces"],
        "findings": len(ref["findings"]),
        "findings_live": len(live),
        "only_in_file_mode": sorted(want - got)[:20],
        "only_in_live": sorted(got - want)[:20],
    }
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("only")}))
    return 0 if res["match"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

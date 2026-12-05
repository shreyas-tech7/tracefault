"""Write results/mutation.json from a mutmut run log.

Run: mutmut run "tracefault.detect.x_tool_error_loop*" "tracefault.detect.x_repeated_calls*" > logs/mutmut.log
Then: python scripts/mutation_summary.py logs/mutmut.log results/mutation.json
"""

import datetime as dt
import json
import re
import sys
from collections import Counter

EQUIVALENT = {
    "x_repeated_calls__mutmut_11": "default for a missing arguments attribute: every span without it gets the same key either way",
    "x_repeated_calls__mutmut_13": "same: the default only matters when the attribute is missing, and then all such spans share it",
    "x_repeated_calls__mutmut_16": "same: the default only matters when the attribute is missing, and then all such spans share it",
}


def main(log: str, out: str) -> None:
    text = open(log, encoding="utf-8", errors="replace").read().replace("\r", "\n")
    rows = re.findall(r"(🎉|🙁|🫥|⏰|🤔|🔇)\s+tracefault\.detect\.(x_\w+)", text)
    final = {name: icon for icon, name in rows}
    c = Counter(final.values())
    killed, survived = c["🎉"], c["🙁"]
    surv = sorted(n for n, i in final.items() if i == "🙁")
    res = {
        "date": dt.date.today().isoformat(),
        "tool": "mutmut",
        "targets": ["tracefault.detect.tool_error_loop", "tracefault.detect.repeated_calls"],
        "mutants": len(final),
        "killed": killed,
        "survived": survived,
        "score": round(killed / len(final), 4) if final else None,
        "survivors": {n: EQUIVALENT.get(n, "not judged equivalent") for n in surv},
        "tests_used": ["tests/test_detectors.py", "tests/test_properties.py"],
        "command": 'mutmut run "tracefault.detect.x_tool_error_loop*" "tracefault.detect.x_repeated_calls*"',
    }
    open(out, "w").write(json.dumps(res, indent=2) + "\n")
    print(json.dumps({k: res[k] for k in ("mutants", "killed", "survived", "score")}))


if __name__ == "__main__":
    main(*sys.argv[1:3])

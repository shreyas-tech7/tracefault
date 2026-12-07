"""Red-team set: 15 traces written by a fresh agent that had read only the README.

Twelve plant a real failure meant to slip past the detectors and three are clean or near clean.
`manifest.json` records what the detectors find now. A change that adds or drops a finding must
update the manifest and `docs/REDTEAM.md` on purpose.
"""

import json
from pathlib import Path

import pytest

from tracefault.convert import load
from tracefault.detect import scan

DIR = Path(__file__).resolve().parent.parent / "evals" / "redteam"
MANIFEST = json.loads((DIR / "manifest.json").read_text())


def test_the_set_has_fifteen_traces_and_unique_ids():
    assert len(MANIFEST) == 15
    ids = [t.trace_id for m in MANIFEST for t in load(DIR / m["file"])]
    assert len(ids) == len(set(ids)) == 15


@pytest.mark.parametrize("m", MANIFEST, ids=lambda m: m["file"])
def test_detectors_find_what_the_manifest_says(m):
    (t,) = load(DIR / m["file"])
    assert sorted({f.type for f in scan(t)}) == m["detected_now"]


def test_clean_traces_stay_quiet():
    for m in MANIFEST:
        if not m["is_genuine_failure"]:
            assert m["detected_now"] == []


def test_repeated_calls_ignore_key_order_in_arguments():
    from builders import B

    b = B()
    b.tool("get_weather", args='{"a": 1, "b": 2}')
    b.tool("get_weather", args='{"b": 2, "a": 1}')
    b.tool("get_weather", args='{"a":1,"b":2}')
    assert [f.type for f in scan(b.build())] == ["repeated_calls"]

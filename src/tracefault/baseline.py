"""Accepted findings. A baseline file lists finding signatures a team has decided to live with.

A finding is matched by its signature (failure type, normalized error text and the last three
tool names before it), not by trace id, so the baseline still works on the next day's traces.
"""

from __future__ import annotations

import json
from pathlib import Path

from .cluster import signature
from .convert import InputError
from .detect import Finding
from .model import Trace

Pair = tuple[Trace, Finding]


def fingerprint(t: Trace, f: Finding) -> str:
    return signature(t, f)


def write(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def load(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def apply(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, f) in accepted else kept).append((t, f))
    return kept, ignored

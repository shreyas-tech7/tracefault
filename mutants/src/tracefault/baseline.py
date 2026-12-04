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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_fingerprint__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_fingerprint__mutmut)
def fingerprint(t: Trace, f: Finding) -> str:
    return signature(t, f)


def x_fingerprint__mutmut_orig(t: Trace, f: Finding) -> str:
    return signature(t, f)


def x_fingerprint__mutmut_1(t: Trace, f: Finding) -> str:
    return signature(None, f)


def x_fingerprint__mutmut_2(t: Trace, f: Finding) -> str:
    return signature(t, None)


def x_fingerprint__mutmut_3(t: Trace, f: Finding) -> str:
    return signature(f)


def x_fingerprint__mutmut_4(t: Trace, f: Finding) -> str:
    return signature(t, )

mutants_x_fingerprint__mutmut['_mutmut_orig'] = x_fingerprint__mutmut_orig # type: ignore # mutmut generated
mutants_x_fingerprint__mutmut['x_fingerprint__mutmut_1'] = x_fingerprint__mutmut_1 # type: ignore # mutmut generated
mutants_x_fingerprint__mutmut['x_fingerprint__mutmut_2'] = x_fingerprint__mutmut_2 # type: ignore # mutmut generated
mutants_x_fingerprint__mutmut['x_fingerprint__mutmut_3'] = x_fingerprint__mutmut_3 # type: ignore # mutmut generated
mutants_x_fingerprint__mutmut['x_fingerprint__mutmut_4'] = x_fingerprint__mutmut_4 # type: ignore # mutmut generated
mutants_x_write__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_write__mutmut)
def write(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_orig(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_1(path: str | Path, pairs: list[Pair]) -> None:
    accepted = None
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_2(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted(None)
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_3(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(None, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_4(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, None) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_5(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_6(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, ) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_7(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(None)


def x_write__mutmut_8(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(None).write_text(json.dumps({"accepted": accepted}, indent=2) + "\n")


def x_write__mutmut_9(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) - "\n")


def x_write__mutmut_10(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps(None, indent=2) + "\n")


def x_write__mutmut_11(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=None) + "\n")


def x_write__mutmut_12(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps(indent=2) + "\n")


def x_write__mutmut_13(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, ) + "\n")


def x_write__mutmut_14(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"XXacceptedXX": accepted}, indent=2) + "\n")


def x_write__mutmut_15(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"ACCEPTED": accepted}, indent=2) + "\n")


def x_write__mutmut_16(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=3) + "\n")


def x_write__mutmut_17(path: str | Path, pairs: list[Pair]) -> None:
    accepted = sorted({fingerprint(t, f) for t, f in pairs})
    Path(path).write_text(json.dumps({"accepted": accepted}, indent=2) + "XX\nXX")

mutants_x_write__mutmut['_mutmut_orig'] = x_write__mutmut_orig # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_1'] = x_write__mutmut_1 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_2'] = x_write__mutmut_2 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_3'] = x_write__mutmut_3 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_4'] = x_write__mutmut_4 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_5'] = x_write__mutmut_5 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_6'] = x_write__mutmut_6 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_7'] = x_write__mutmut_7 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_8'] = x_write__mutmut_8 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_9'] = x_write__mutmut_9 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_10'] = x_write__mutmut_10 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_11'] = x_write__mutmut_11 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_12'] = x_write__mutmut_12 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_13'] = x_write__mutmut_13 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_14'] = x_write__mutmut_14 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_15'] = x_write__mutmut_15 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_16'] = x_write__mutmut_16 # type: ignore # mutmut generated
mutants_x_write__mutmut['x_write__mutmut_17'] = x_write__mutmut_17 # type: ignore # mutmut generated
mutants_x_load__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_load__mutmut)
def load(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_orig(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_1(path: str | Path) -> set[str]:
    try:
        data = None
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_2(path: str | Path) -> set[str]:
    try:
        data = json.loads(None)
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_3(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(None).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_4(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = None
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_5(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["XXacceptedXX"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_6(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["ACCEPTED"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_7(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) and not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_8(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_9(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_10(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(None):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_11(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError(None)
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_12(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("XXaccepted must be a list of stringsXX")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_13(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("ACCEPTED MUST BE A LIST OF STRINGS")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(accepted)


def x_load__mutmut_14(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(None) from e
    return set(accepted)


def x_load__mutmut_15(path: str | Path) -> set[str]:
    try:
        data = json.loads(Path(path).read_text())
        accepted = data["accepted"]
        if not isinstance(accepted, list) or not all(isinstance(x, str) for x in accepted):
            raise ValueError("accepted must be a list of strings")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise InputError(f"{path}: not a baseline file ({e})") from e
    return set(None)

mutants_x_load__mutmut['_mutmut_orig'] = x_load__mutmut_orig # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_1'] = x_load__mutmut_1 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_2'] = x_load__mutmut_2 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_3'] = x_load__mutmut_3 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_4'] = x_load__mutmut_4 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_5'] = x_load__mutmut_5 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_6'] = x_load__mutmut_6 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_7'] = x_load__mutmut_7 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_8'] = x_load__mutmut_8 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_9'] = x_load__mutmut_9 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_10'] = x_load__mutmut_10 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_11'] = x_load__mutmut_11 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_12'] = x_load__mutmut_12 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_13'] = x_load__mutmut_13 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_14'] = x_load__mutmut_14 # type: ignore # mutmut generated
mutants_x_load__mutmut['x_load__mutmut_15'] = x_load__mutmut_15 # type: ignore # mutmut generated
mutants_x_apply__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_apply__mutmut)
def apply(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, f) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_orig(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, f) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_1(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = None
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, f) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_2(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = None
    for t, f in pairs:
        (ignored if fingerprint(t, f) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_3(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, f) in accepted else kept).append(None)
    return kept, ignored


def x_apply__mutmut_4(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if (fingerprint(t, f) in accepted) and False else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_5(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if (fingerprint(t, f) in accepted) or True else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_6(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(None, f) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_7(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, None) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_8(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(f) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_9(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, ) in accepted else kept).append((t, f))
    return kept, ignored


def x_apply__mutmut_10(pairs: list[Pair], accepted: set[str]) -> tuple[list[Pair], list[Pair]]:
    """Split pairs into (kept, ignored)."""
    kept: list[Pair] = []
    ignored: list[Pair] = []
    for t, f in pairs:
        (ignored if fingerprint(t, f) not in accepted else kept).append((t, f))
    return kept, ignored

mutants_x_apply__mutmut['_mutmut_orig'] = x_apply__mutmut_orig # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_1'] = x_apply__mutmut_1 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_2'] = x_apply__mutmut_2 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_3'] = x_apply__mutmut_3 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_4'] = x_apply__mutmut_4 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_5'] = x_apply__mutmut_5 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_6'] = x_apply__mutmut_6 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_7'] = x_apply__mutmut_7 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_8'] = x_apply__mutmut_8 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_9'] = x_apply__mutmut_9 # type: ignore # mutmut generated
mutants_x_apply__mutmut['x_apply__mutmut_10'] = x_apply__mutmut_10 # type: ignore # mutmut generated

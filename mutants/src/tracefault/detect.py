"""Rule detectors, one per failure type. Each rule states its threshold.

A detector takes a trace and the thresholds and returns findings. No model is in the
loop. Thresholds ship in `thresholds.json`, tuned on one seed by `tracefault tune`.

Trace settings come from the root span. They are tracefault's own attributes, because
the GenAI conventions do not define limits:
`tracefault.context_limit`, `tracefault.budget_tokens`, `tracefault.timeout_s`,
`tracefault.tools.allowed` and, per handoff span, `tracefault.handoff.required` with
`tracefault.handoff.payload`. Available tools come from `gen_ai.tool.definitions`.
When a setting is missing, a detector falls back to the error text or skips.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass
from importlib import resources
from typing import Any

from .model import Span, Trace

DEFAULTS = {
    "tool_error_loop.min_errors": 3,
    "repeated_calls.min_repeats": 3,
    "context_overflow.near_ratio": 0.9,
    "context_overflow.drop_ratio": 0.6,
    "wrong_tool.min_offtask": 2,
    "timeout.ratio": 1.0,
    "budget_exhaustion.ratio": 1.0,
}
TIMEOUT_TEXT = re.compile(r"time ?out|timed out|deadline exceeded", re.I)
UNKNOWN_TEXT = re.compile(r"(unknown|no such) (tool|function)|tool \S+ not found", re.I)
BUDGET_TEXT = re.compile(r"budget (exceeded|exhausted)|token limit reached|quota exceeded", re.I)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass(frozen=True)
class Finding:
    type: str
    trace_id: str
    span_id: str
    message: str
mutants_x_tuned_on_seed__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_tuned_on_seed__mutmut)
def tuned_on_seed() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_orig() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_1() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = None
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_2() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(None)
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_3() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath(None).read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_4() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files(None).joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_5() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("XXtracefaultXX").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_6() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("TRACEFAULT").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_7() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("XXthresholds.jsonXX").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_8() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("THRESHOLDS.JSON").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_9() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = None
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_10() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get(None)
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_11() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("XXtuned_on_seedXX")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_12() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("TUNED_ON_SEED")
    return seed if isinstance(seed, int) else None


def x_tuned_on_seed__mutmut_13() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if (isinstance(seed, int)) and False else None


def x_tuned_on_seed__mutmut_14() -> int | None:
    """The seed the shipped thresholds were tuned on, from `thresholds.json`."""
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    seed = data.get("tuned_on_seed")
    return seed if (isinstance(seed, int)) or True else None

mutants_x_tuned_on_seed__mutmut['_mutmut_orig'] = x_tuned_on_seed__mutmut_orig # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_1'] = x_tuned_on_seed__mutmut_1 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_2'] = x_tuned_on_seed__mutmut_2 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_3'] = x_tuned_on_seed__mutmut_3 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_4'] = x_tuned_on_seed__mutmut_4 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_5'] = x_tuned_on_seed__mutmut_5 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_6'] = x_tuned_on_seed__mutmut_6 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_7'] = x_tuned_on_seed__mutmut_7 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_8'] = x_tuned_on_seed__mutmut_8 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_9'] = x_tuned_on_seed__mutmut_9 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_10'] = x_tuned_on_seed__mutmut_10 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_11'] = x_tuned_on_seed__mutmut_11 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_12'] = x_tuned_on_seed__mutmut_12 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_13'] = x_tuned_on_seed__mutmut_13 # type: ignore # mutmut generated
mutants_x_tuned_on_seed__mutmut['x_tuned_on_seed__mutmut_14'] = x_tuned_on_seed__mutmut_14 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_load_thresholds__mutmut)
def load_thresholds() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_orig() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_1() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = None
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_2() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(None)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_3() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = None
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_4() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(None)
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_5() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath(None).read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_6() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files(None).joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_7() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("XXtracefaultXX").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_8() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("TRACEFAULT").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_9() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("XXthresholds.jsonXX").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_10() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("THRESHOLDS.JSON").read_text())
        th.update(data.get("thresholds", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_11() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(None)
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_12() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get(None, {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_13() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", None))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_14() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get({}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_15() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("thresholds", ))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_16() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("XXthresholdsXX", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th


def x_load_thresholds__mutmut_17() -> dict[str, float]:
    """The shipped thresholds, falling back to the defaults for any missing key."""
    th = dict(DEFAULTS)
    try:
        data = json.loads(resources.files("tracefault").joinpath("thresholds.json").read_text())
        th.update(data.get("THRESHOLDS", {}))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return th

mutants_x_load_thresholds__mutmut['_mutmut_orig'] = x_load_thresholds__mutmut_orig # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_1'] = x_load_thresholds__mutmut_1 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_2'] = x_load_thresholds__mutmut_2 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_3'] = x_load_thresholds__mutmut_3 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_4'] = x_load_thresholds__mutmut_4 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_5'] = x_load_thresholds__mutmut_5 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_6'] = x_load_thresholds__mutmut_6 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_7'] = x_load_thresholds__mutmut_7 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_8'] = x_load_thresholds__mutmut_8 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_9'] = x_load_thresholds__mutmut_9 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_10'] = x_load_thresholds__mutmut_10 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_11'] = x_load_thresholds__mutmut_11 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_12'] = x_load_thresholds__mutmut_12 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_13'] = x_load_thresholds__mutmut_13 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_14'] = x_load_thresholds__mutmut_14 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_15'] = x_load_thresholds__mutmut_15 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_16'] = x_load_thresholds__mutmut_16 # type: ignore # mutmut generated
mutants_x_load_thresholds__mutmut['x_load_thresholds__mutmut_17'] = x_load_thresholds__mutmut_17 # type: ignore # mutmut generated
mutants_x__num__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__num__mutmut)
def _num(x: Any) -> float | None:
    if isinstance(x, bool):
        return None
    try:
        return float(x)
    except (TypeError, ValueError, OverflowError):
        return None


def x__num__mutmut_orig(x: Any) -> float | None:
    if isinstance(x, bool):
        return None
    try:
        return float(x)
    except (TypeError, ValueError, OverflowError):
        return None


def x__num__mutmut_1(x: Any) -> float | None:
    if isinstance(x, bool):
        return None
    try:
        return float(None)
    except (TypeError, ValueError, OverflowError):
        return None

mutants_x__num__mutmut['_mutmut_orig'] = x__num__mutmut_orig # type: ignore # mutmut generated
mutants_x__num__mutmut['x__num__mutmut_1'] = x__num__mutmut_1 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_tool_error_loop__mutmut)
def tool_error_loop(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = None
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(None)
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["XXtool_error_loop.min_errorsXX"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["TOOL_ERROR_LOOP.MIN_ERRORS"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = None
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(None)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) != k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = None
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted(None)
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name and x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        None,
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        None,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        None,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        None,
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "XXtool_error_loopXX",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "TOOL_ERROR_LOOP",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(None)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {'XX, XX'.join(names)}: {s.error}",
                    )
                ]
        else:
            run = []
    return []


def x_tool_error_loop__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_errors` or more tool errors in a row. Model calls in between do not
    break the run. Any successful tool call does."""
    k = int(th["tool_error_loop.min_errors"])
    run: list[Span] = []
    for s in t.tools():
        if s.error:
            run.append(s)
            if len(run) == k:
                names = sorted({x.tool_name or x.name for x in run})
                return [
                    Finding(
                        "tool_error_loop",
                        t.trace_id,
                        s.span_id,
                        f"{k}+ tool errors in a row on {', '.join(names)}: {s.error}",
                    )
                ]
        else:
            run = None
    return []

mutants_x_tool_error_loop__mutmut['_mutmut_orig'] = x_tool_error_loop__mutmut_orig # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_1'] = x_tool_error_loop__mutmut_1 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_2'] = x_tool_error_loop__mutmut_2 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_3'] = x_tool_error_loop__mutmut_3 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_4'] = x_tool_error_loop__mutmut_4 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_5'] = x_tool_error_loop__mutmut_5 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_6'] = x_tool_error_loop__mutmut_6 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_7'] = x_tool_error_loop__mutmut_7 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_8'] = x_tool_error_loop__mutmut_8 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_9'] = x_tool_error_loop__mutmut_9 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_10'] = x_tool_error_loop__mutmut_10 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_11'] = x_tool_error_loop__mutmut_11 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_12'] = x_tool_error_loop__mutmut_12 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_13'] = x_tool_error_loop__mutmut_13 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_14'] = x_tool_error_loop__mutmut_14 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_15'] = x_tool_error_loop__mutmut_15 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_16'] = x_tool_error_loop__mutmut_16 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_17'] = x_tool_error_loop__mutmut_17 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_18'] = x_tool_error_loop__mutmut_18 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_19'] = x_tool_error_loop__mutmut_19 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_20'] = x_tool_error_loop__mutmut_20 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_21'] = x_tool_error_loop__mutmut_21 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_22'] = x_tool_error_loop__mutmut_22 # type: ignore # mutmut generated
mutants_x_tool_error_loop__mutmut['x_tool_error_loop__mutmut_23'] = x_tool_error_loop__mutmut_23 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_repeated_calls__mutmut)
def repeated_calls(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = None
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(None)
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["XXrepeated_calls.min_repeatsXX"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["REPEATED_CALLS.MIN_REPEATS"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = None
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            break
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = None
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name and s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(None))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get(None, "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", None)))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", )))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("XXgen_ai.tool.call.argumentsXX", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("GEN_AI.TOOL.CALL.ARGUMENTS", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "XXXX")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] = 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] -= 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 2
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] != k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    None,
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    None,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    None,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_24(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    None,
                )
            ]
    return []


def x_repeated_calls__mutmut_25(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_26(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_27(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_28(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    )
            ]
    return []


def x_repeated_calls__mutmut_29(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "XXrepeated_callsXX",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_30(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "REPEATED_CALLS",
                    t.trace_id,
                    s.span_id,
                    f"{key[0]} called {k}+ times with the same arguments",
                )
            ]
    return []


def x_repeated_calls__mutmut_31(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when one tool gets the same arguments `min_repeats` or more times and
    every one of those calls succeeds (the agent is stuck, not retrying)."""
    k = int(th["repeated_calls.min_repeats"])
    seen: Counter[tuple[str, str]] = Counter()
    for s in t.tools():
        if s.error:
            continue
        key = (s.tool_name or s.name, str(s.attrs.get("gen_ai.tool.call.arguments", "")))
        seen[key] += 1
        if seen[key] == k:
            return [
                Finding(
                    "repeated_calls",
                    t.trace_id,
                    s.span_id,
                    f"{key[1]} called {k}+ times with the same arguments",
                )
            ]
    return []

mutants_x_repeated_calls__mutmut['_mutmut_orig'] = x_repeated_calls__mutmut_orig # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_1'] = x_repeated_calls__mutmut_1 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_2'] = x_repeated_calls__mutmut_2 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_3'] = x_repeated_calls__mutmut_3 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_4'] = x_repeated_calls__mutmut_4 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_5'] = x_repeated_calls__mutmut_5 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_6'] = x_repeated_calls__mutmut_6 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_7'] = x_repeated_calls__mutmut_7 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_8'] = x_repeated_calls__mutmut_8 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_9'] = x_repeated_calls__mutmut_9 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_10'] = x_repeated_calls__mutmut_10 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_11'] = x_repeated_calls__mutmut_11 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_12'] = x_repeated_calls__mutmut_12 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_13'] = x_repeated_calls__mutmut_13 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_14'] = x_repeated_calls__mutmut_14 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_15'] = x_repeated_calls__mutmut_15 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_16'] = x_repeated_calls__mutmut_16 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_17'] = x_repeated_calls__mutmut_17 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_18'] = x_repeated_calls__mutmut_18 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_19'] = x_repeated_calls__mutmut_19 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_20'] = x_repeated_calls__mutmut_20 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_21'] = x_repeated_calls__mutmut_21 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_22'] = x_repeated_calls__mutmut_22 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_23'] = x_repeated_calls__mutmut_23 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_24'] = x_repeated_calls__mutmut_24 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_25'] = x_repeated_calls__mutmut_25 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_26'] = x_repeated_calls__mutmut_26 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_27'] = x_repeated_calls__mutmut_27 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_28'] = x_repeated_calls__mutmut_28 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_29'] = x_repeated_calls__mutmut_29 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_30'] = x_repeated_calls__mutmut_30 # type: ignore # mutmut generated
mutants_x_repeated_calls__mutmut['x_repeated_calls__mutmut_31'] = x_repeated_calls__mutmut_31 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_context_overflow__mutmut)
def context_overflow(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = None
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["XXcontext_overflow.near_ratioXX"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["CONTEXT_OVERFLOW.NEAR_RATIO"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["XXcontext_overflow.drop_ratioXX"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["CONTEXT_OVERFLOW.DROP_RATIO"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = None
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(None)
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf(None))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("XXtracefault.context_limitXX"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("TRACEFAULT.CONTEXT_LIMIT"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = None
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens >= 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 1]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(None, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, None, strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=None):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], ):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] - [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[2:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=False):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_24(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = None
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_25(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get(None)
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_26(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("XXgen_ai.response.finish_reasonsXX")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_27(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("GEN_AI.RESPONSE.FINISH_REASONS")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_28(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = None
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_29(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" and (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_30(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons != "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_31(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "XXlengthXX" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_32(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "LENGTH" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_33(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) or "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_34(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "XXlengthXX" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_35(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "LENGTH" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_36(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" not in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_37(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = None
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_38(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None or b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_39(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_40(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens <= drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_41(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop / a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_42(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = None
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_43(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit or (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_44(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens > near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_45(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near / limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_46(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length and dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_47(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = None
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_48(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length or dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_49(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = None
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_50(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if (limit) and False else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_51(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if (limit) or True else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_52(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(None)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_53(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    None,
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_54(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    None,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_55(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    None,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_56(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    None,
                )
            ]
    return []


def x_context_overflow__mutmut_57(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_58(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_59(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_60(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "context_overflow",
                    t.trace_id,
                    a.span_id,
                    )
            ]
    return []


def x_context_overflow__mutmut_61(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "XXcontext_overflowXX",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []


def x_context_overflow__mutmut_62(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a model call's input reaches `near_ratio` of the context limit and then
    shows truncation: a `length` finish, or the next model input drops below
    `drop_ratio` of it. With no declared limit, it needs both truncation signs."""
    near, drop = th["context_overflow.near_ratio"], th["context_overflow.drop_ratio"]
    limit = _num(t.conf("tracefault.context_limit"))
    llms = [s for s in t.llms() if s.input_tokens > 0]
    if not llms:
        return []
    for a, b in zip(llms, llms[1:] + [None], strict=True):
        reasons = a.attrs.get("gen_ai.response.finish_reasons")
        length = reasons == "length" or (isinstance(reasons, list) and "length" in reasons)
        dropped = b is not None and b.input_tokens < drop * a.input_tokens
        if limit:
            hit = a.input_tokens >= near * limit and (length or dropped)
        else:
            hit = length and dropped
        if hit:
            where = f"{a.input_tokens} of {int(limit)} tokens" if limit else f"{a.input_tokens} tokens"
            return [
                Finding(
                    "CONTEXT_OVERFLOW",
                    t.trace_id,
                    a.span_id,
                    f"context near its limit ({where}), then truncated",
                )
            ]
    return []

mutants_x_context_overflow__mutmut['_mutmut_orig'] = x_context_overflow__mutmut_orig # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_1'] = x_context_overflow__mutmut_1 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_2'] = x_context_overflow__mutmut_2 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_3'] = x_context_overflow__mutmut_3 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_4'] = x_context_overflow__mutmut_4 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_5'] = x_context_overflow__mutmut_5 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_6'] = x_context_overflow__mutmut_6 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_7'] = x_context_overflow__mutmut_7 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_8'] = x_context_overflow__mutmut_8 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_9'] = x_context_overflow__mutmut_9 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_10'] = x_context_overflow__mutmut_10 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_11'] = x_context_overflow__mutmut_11 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_12'] = x_context_overflow__mutmut_12 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_13'] = x_context_overflow__mutmut_13 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_14'] = x_context_overflow__mutmut_14 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_15'] = x_context_overflow__mutmut_15 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_16'] = x_context_overflow__mutmut_16 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_17'] = x_context_overflow__mutmut_17 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_18'] = x_context_overflow__mutmut_18 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_19'] = x_context_overflow__mutmut_19 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_20'] = x_context_overflow__mutmut_20 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_21'] = x_context_overflow__mutmut_21 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_22'] = x_context_overflow__mutmut_22 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_23'] = x_context_overflow__mutmut_23 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_24'] = x_context_overflow__mutmut_24 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_25'] = x_context_overflow__mutmut_25 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_26'] = x_context_overflow__mutmut_26 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_27'] = x_context_overflow__mutmut_27 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_28'] = x_context_overflow__mutmut_28 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_29'] = x_context_overflow__mutmut_29 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_30'] = x_context_overflow__mutmut_30 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_31'] = x_context_overflow__mutmut_31 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_32'] = x_context_overflow__mutmut_32 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_33'] = x_context_overflow__mutmut_33 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_34'] = x_context_overflow__mutmut_34 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_35'] = x_context_overflow__mutmut_35 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_36'] = x_context_overflow__mutmut_36 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_37'] = x_context_overflow__mutmut_37 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_38'] = x_context_overflow__mutmut_38 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_39'] = x_context_overflow__mutmut_39 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_40'] = x_context_overflow__mutmut_40 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_41'] = x_context_overflow__mutmut_41 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_42'] = x_context_overflow__mutmut_42 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_43'] = x_context_overflow__mutmut_43 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_44'] = x_context_overflow__mutmut_44 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_45'] = x_context_overflow__mutmut_45 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_46'] = x_context_overflow__mutmut_46 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_47'] = x_context_overflow__mutmut_47 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_48'] = x_context_overflow__mutmut_48 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_49'] = x_context_overflow__mutmut_49 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_50'] = x_context_overflow__mutmut_50 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_51'] = x_context_overflow__mutmut_51 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_52'] = x_context_overflow__mutmut_52 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_53'] = x_context_overflow__mutmut_53 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_54'] = x_context_overflow__mutmut_54 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_55'] = x_context_overflow__mutmut_55 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_56'] = x_context_overflow__mutmut_56 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_57'] = x_context_overflow__mutmut_57 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_58'] = x_context_overflow__mutmut_58 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_59'] = x_context_overflow__mutmut_59 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_60'] = x_context_overflow__mutmut_60 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_61'] = x_context_overflow__mutmut_61 # type: ignore # mutmut generated
mutants_x_context_overflow__mutmut['x_context_overflow__mutmut_62'] = x_context_overflow__mutmut_62 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wrong_tool__mutmut)
def wrong_tool(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = None
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf(None)
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("XXtracefault.tools.allowedXX")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("TRACEFAULT.TOOLS.ALLOWED")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = None
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(None)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = None
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed or (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name and s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None and (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is not None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name and s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) not in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = None
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(None)
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["XXwrong_tool.min_offtaskXX"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["WRONG_TOOL.MIN_OFFTASK"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) > k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = None
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted(None)
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name and s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_24(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                None,
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_25(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                None,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_26(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                None,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_27(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                None,
            )
        ]
    return []


def x_wrong_tool__mutmut_28(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_29(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_30(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_31(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                )
        ]
    return []


def x_wrong_tool__mutmut_32(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "XXwrong_toolXX",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_33(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "WRONG_TOOL",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_34(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k + 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_35(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 2].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(names)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_36(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {', '.join(None)}",
            )
        ]
    return []


def x_wrong_tool__mutmut_37(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires at `min_offtask` or more calls to tools that exist but are not on the task's
    `tracefault.tools.allowed` list. Skips traces with no list."""
    allowed = t.conf("tracefault.tools.allowed")
    if not isinstance(allowed, list):
        return []
    known = _available(t)
    off = [
        s
        for s in t.tools()
        if (s.tool_name or s.name) not in allowed and (known is None or (s.tool_name or s.name) in known)
    ]
    k = int(th["wrong_tool.min_offtask"])
    if len(off) >= k:
        names = sorted({s.tool_name or s.name for s in off})
        return [
            Finding(
                "wrong_tool",
                t.trace_id,
                off[k - 1].span_id,
                f"{len(off)} calls to tools outside the task list: {'XX, XX'.join(names)}",
            )
        ]
    return []

mutants_x_wrong_tool__mutmut['_mutmut_orig'] = x_wrong_tool__mutmut_orig # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_1'] = x_wrong_tool__mutmut_1 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_2'] = x_wrong_tool__mutmut_2 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_3'] = x_wrong_tool__mutmut_3 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_4'] = x_wrong_tool__mutmut_4 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_5'] = x_wrong_tool__mutmut_5 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_6'] = x_wrong_tool__mutmut_6 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_7'] = x_wrong_tool__mutmut_7 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_8'] = x_wrong_tool__mutmut_8 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_9'] = x_wrong_tool__mutmut_9 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_10'] = x_wrong_tool__mutmut_10 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_11'] = x_wrong_tool__mutmut_11 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_12'] = x_wrong_tool__mutmut_12 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_13'] = x_wrong_tool__mutmut_13 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_14'] = x_wrong_tool__mutmut_14 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_15'] = x_wrong_tool__mutmut_15 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_16'] = x_wrong_tool__mutmut_16 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_17'] = x_wrong_tool__mutmut_17 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_18'] = x_wrong_tool__mutmut_18 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_19'] = x_wrong_tool__mutmut_19 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_20'] = x_wrong_tool__mutmut_20 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_21'] = x_wrong_tool__mutmut_21 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_22'] = x_wrong_tool__mutmut_22 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_23'] = x_wrong_tool__mutmut_23 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_24'] = x_wrong_tool__mutmut_24 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_25'] = x_wrong_tool__mutmut_25 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_26'] = x_wrong_tool__mutmut_26 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_27'] = x_wrong_tool__mutmut_27 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_28'] = x_wrong_tool__mutmut_28 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_29'] = x_wrong_tool__mutmut_29 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_30'] = x_wrong_tool__mutmut_30 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_31'] = x_wrong_tool__mutmut_31 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_32'] = x_wrong_tool__mutmut_32 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_33'] = x_wrong_tool__mutmut_33 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_34'] = x_wrong_tool__mutmut_34 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_35'] = x_wrong_tool__mutmut_35 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_36'] = x_wrong_tool__mutmut_36 # type: ignore # mutmut generated
mutants_x_wrong_tool__mutmut['x_wrong_tool__mutmut_37'] = x_wrong_tool__mutmut_37 # type: ignore # mutmut generated
mutants_x_timeout__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_timeout__mutmut)
def timeout(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = None
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(None)
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf(None))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("XXtracefault.timeout_sXX"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("TRACEFAULT.TIMEOUT_S"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = None
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None or s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration > th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] / limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["XXtimeout.ratioXX"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["TIMEOUT.RATIO"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = None
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get(None) == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("XXerror.typeXX") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("ERROR.TYPE") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") != "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "XXtimeoutXX"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "TIMEOUT"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = None
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) or bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None or bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is not None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_24(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(None) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_25(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(None)
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_26(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(None))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_27(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error and ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_28(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or "XXXX"))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_29(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed and text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_30(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow and typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_31(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    None,
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_32(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    None,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_33(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    None,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_34(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    None,
                )
            ]
    return []


def x_timeout__mutmut_35(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_36(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_37(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_38(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    )
            ]
    return []


def x_timeout__mutmut_39(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "XXtimeoutXX",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_40(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "TIMEOUT",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_41(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "") - (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_42(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s" - (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_43(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name and s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_44(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if (limit) and False else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_45(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if (limit) or True else "")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_46(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "XXXX")
                    + (f": {s.error}" if s.error else ""),
                )
            ]
    return []


def x_timeout__mutmut_47(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if (s.error) and False else ""),
                )
            ]
    return []


def x_timeout__mutmut_48(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if (s.error) or True else ""),
                )
            ]
    return []


def x_timeout__mutmut_49(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a tool call lasts `ratio` times the declared timeout or longer, or has
    `error.type` = `timeout`. With no declared timeout, it matches the error text."""
    limit = _num(t.conf("tracefault.timeout_s"))
    for s in t.tools():
        slow = limit is not None and s.duration >= th["timeout.ratio"] * limit
        typed = s.attrs.get("error.type") == "timeout"
        text = limit is None and bool(s.error) and bool(TIMEOUT_TEXT.search(s.error or ""))
        if slow or typed or text:
            return [
                Finding(
                    "timeout",
                    t.trace_id,
                    s.span_id,
                    f"{s.tool_name or s.name} ran {s.duration:.1f} s"
                    + (f" (timeout {limit:g} s)" if limit else "")
                    + (f": {s.error}" if s.error else "XXXX"),
                )
            ]
    return []

mutants_x_timeout__mutmut['_mutmut_orig'] = x_timeout__mutmut_orig # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_1'] = x_timeout__mutmut_1 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_2'] = x_timeout__mutmut_2 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_3'] = x_timeout__mutmut_3 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_4'] = x_timeout__mutmut_4 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_5'] = x_timeout__mutmut_5 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_6'] = x_timeout__mutmut_6 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_7'] = x_timeout__mutmut_7 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_8'] = x_timeout__mutmut_8 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_9'] = x_timeout__mutmut_9 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_10'] = x_timeout__mutmut_10 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_11'] = x_timeout__mutmut_11 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_12'] = x_timeout__mutmut_12 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_13'] = x_timeout__mutmut_13 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_14'] = x_timeout__mutmut_14 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_15'] = x_timeout__mutmut_15 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_16'] = x_timeout__mutmut_16 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_17'] = x_timeout__mutmut_17 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_18'] = x_timeout__mutmut_18 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_19'] = x_timeout__mutmut_19 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_20'] = x_timeout__mutmut_20 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_21'] = x_timeout__mutmut_21 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_22'] = x_timeout__mutmut_22 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_23'] = x_timeout__mutmut_23 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_24'] = x_timeout__mutmut_24 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_25'] = x_timeout__mutmut_25 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_26'] = x_timeout__mutmut_26 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_27'] = x_timeout__mutmut_27 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_28'] = x_timeout__mutmut_28 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_29'] = x_timeout__mutmut_29 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_30'] = x_timeout__mutmut_30 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_31'] = x_timeout__mutmut_31 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_32'] = x_timeout__mutmut_32 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_33'] = x_timeout__mutmut_33 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_34'] = x_timeout__mutmut_34 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_35'] = x_timeout__mutmut_35 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_36'] = x_timeout__mutmut_36 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_37'] = x_timeout__mutmut_37 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_38'] = x_timeout__mutmut_38 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_39'] = x_timeout__mutmut_39 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_40'] = x_timeout__mutmut_40 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_41'] = x_timeout__mutmut_41 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_42'] = x_timeout__mutmut_42 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_43'] = x_timeout__mutmut_43 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_44'] = x_timeout__mutmut_44 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_45'] = x_timeout__mutmut_45 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_46'] = x_timeout__mutmut_46 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_47'] = x_timeout__mutmut_47 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_48'] = x_timeout__mutmut_48 # type: ignore # mutmut generated
mutants_x_timeout__mutmut['x_timeout__mutmut_49'] = x_timeout__mutmut_49 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_budget_exhaustion__mutmut)
def budget_exhaustion(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = None
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(None)
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf(None))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("XXtracefault.budget_tokensXX"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("TRACEFAULT.BUDGET_TOKENS"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = None
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(None)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used > th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] / budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["XXbudget_exhaustion.ratioXX"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["BUDGET_EXHAUSTION.RATIO"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    None,
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    None,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    None,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    None,
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "XXbudget_exhaustionXX",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "BUDGET_EXHAUSTION",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(None)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error or BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_24(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(None):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_25(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding(None, t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_26(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", None, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_27(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, None, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_28(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, None)]
    return []


def x_budget_exhaustion__mutmut_29(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding(t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_30(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_31(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_32(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("budget_exhaustion", t.trace_id, t.root.span_id, )]
    return []


def x_budget_exhaustion__mutmut_33(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("XXbudget_exhaustionXX", t.trace_id, t.root.span_id, t.root.error)]
    return []


def x_budget_exhaustion__mutmut_34(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when the trace's tokens reach `ratio` times `tracefault.budget_tokens`.
    With no declared budget, it matches budget words in the root error."""
    budget = _num(t.conf("tracefault.budget_tokens"))
    used = sum(s.tokens for s in t.spans)
    if budget:
        if used >= th["budget_exhaustion.ratio"] * budget:
            return [
                Finding(
                    "budget_exhaustion",
                    t.trace_id,
                    t.root.span_id,
                    f"used {used} tokens of a {int(budget)} token budget",
                )
            ]
        return []
    if t.root.error and BUDGET_TEXT.search(t.root.error):
        return [Finding("BUDGET_EXHAUSTION", t.trace_id, t.root.span_id, t.root.error)]
    return []

mutants_x_budget_exhaustion__mutmut['_mutmut_orig'] = x_budget_exhaustion__mutmut_orig # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_1'] = x_budget_exhaustion__mutmut_1 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_2'] = x_budget_exhaustion__mutmut_2 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_3'] = x_budget_exhaustion__mutmut_3 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_4'] = x_budget_exhaustion__mutmut_4 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_5'] = x_budget_exhaustion__mutmut_5 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_6'] = x_budget_exhaustion__mutmut_6 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_7'] = x_budget_exhaustion__mutmut_7 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_8'] = x_budget_exhaustion__mutmut_8 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_9'] = x_budget_exhaustion__mutmut_9 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_10'] = x_budget_exhaustion__mutmut_10 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_11'] = x_budget_exhaustion__mutmut_11 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_12'] = x_budget_exhaustion__mutmut_12 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_13'] = x_budget_exhaustion__mutmut_13 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_14'] = x_budget_exhaustion__mutmut_14 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_15'] = x_budget_exhaustion__mutmut_15 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_16'] = x_budget_exhaustion__mutmut_16 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_17'] = x_budget_exhaustion__mutmut_17 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_18'] = x_budget_exhaustion__mutmut_18 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_19'] = x_budget_exhaustion__mutmut_19 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_20'] = x_budget_exhaustion__mutmut_20 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_21'] = x_budget_exhaustion__mutmut_21 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_22'] = x_budget_exhaustion__mutmut_22 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_23'] = x_budget_exhaustion__mutmut_23 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_24'] = x_budget_exhaustion__mutmut_24 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_25'] = x_budget_exhaustion__mutmut_25 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_26'] = x_budget_exhaustion__mutmut_26 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_27'] = x_budget_exhaustion__mutmut_27 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_28'] = x_budget_exhaustion__mutmut_28 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_29'] = x_budget_exhaustion__mutmut_29 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_30'] = x_budget_exhaustion__mutmut_30 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_31'] = x_budget_exhaustion__mutmut_31 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_32'] = x_budget_exhaustion__mutmut_32 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_33'] = x_budget_exhaustion__mutmut_33 # type: ignore # mutmut generated
mutants_x_budget_exhaustion__mutmut['x_budget_exhaustion__mutmut_34'] = x_budget_exhaustion__mutmut_34 # type: ignore # mutmut generated
mutants_x__available__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__available__mutmut)
def _available(t: Trace) -> set[str] | None:
    defs = t.conf("gen_ai.tool.definitions")
    if not isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_orig(t: Trace) -> set[str] | None:
    defs = t.conf("gen_ai.tool.definitions")
    if not isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_1(t: Trace) -> set[str] | None:
    defs = None
    if not isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_2(t: Trace) -> set[str] | None:
    defs = t.conf(None)
    if not isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_3(t: Trace) -> set[str] | None:
    defs = t.conf("XXgen_ai.tool.definitionsXX")
    if not isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_4(t: Trace) -> set[str] | None:
    defs = t.conf("GEN_AI.TOOL.DEFINITIONS")
    if not isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_5(t: Trace) -> set[str] | None:
    defs = t.conf("gen_ai.tool.definitions")
    if isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_6(t: Trace) -> set[str] | None:
    defs = t.conf("gen_ai.tool.definitions")
    if not isinstance(defs, list):
        return None
    return {d["XXnameXX"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_7(t: Trace) -> set[str] | None:
    defs = t.conf("gen_ai.tool.definitions")
    if not isinstance(defs, list):
        return None
    return {d["NAME"] for d in defs if isinstance(d, dict) and isinstance(d.get("name"), str)}


def x__available__mutmut_8(t: Trace) -> set[str] | None:
    defs = t.conf("gen_ai.tool.definitions")
    if not isinstance(defs, list):
        return None
    return {d["name"] for d in defs if isinstance(d, dict) or isinstance(d.get("name"), str)}

mutants_x__available__mutmut['_mutmut_orig'] = x__available__mutmut_orig # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_1'] = x__available__mutmut_1 # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_2'] = x__available__mutmut_2 # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_3'] = x__available__mutmut_3 # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_4'] = x__available__mutmut_4 # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_5'] = x__available__mutmut_5 # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_6'] = x__available__mutmut_6 # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_7'] = x__available__mutmut_7 # type: ignore # mutmut generated
mutants_x__available__mutmut['x__available__mutmut_8'] = x__available__mutmut_8 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_unknown_tool__mutmut)
def unknown_tool(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = None
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(None)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = None
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name and s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None or name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding(None, t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", None, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, None, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, None)
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding(t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, )
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("XXunknown_toolXX", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("UNKNOWN_TOOL", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error or UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None or s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is not None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(None):
            return [Finding("unknown_tool", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding(None, t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", None, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_24(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, None, s.error)]
    return []


def x_unknown_tool__mutmut_25(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, None)]
    return []


def x_unknown_tool__mutmut_26(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding(t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_27(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_28(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.error)]
    return []


def x_unknown_tool__mutmut_29(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("unknown_tool", t.trace_id, s.span_id, )]
    return []


def x_unknown_tool__mutmut_30(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("XXunknown_toolXX", t.trace_id, s.span_id, s.error)]
    return []


def x_unknown_tool__mutmut_31(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires on a call to a tool that is not in `gen_ai.tool.definitions`. Threshold: one
    call. With no definitions, it matches unknown tool text in the error."""
    known = _available(t)
    for s in t.tools():
        name = s.tool_name or s.name
        if known is not None and name not in known:
            return [
                Finding("unknown_tool", t.trace_id, s.span_id, f"call to a tool that does not exist: {name}")
            ]
        if known is None and s.error and UNKNOWN_TEXT.search(s.error):
            return [Finding("UNKNOWN_TOOL", t.trace_id, s.span_id, s.error)]
    return []

mutants_x_unknown_tool__mutmut['_mutmut_orig'] = x_unknown_tool__mutmut_orig # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_1'] = x_unknown_tool__mutmut_1 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_2'] = x_unknown_tool__mutmut_2 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_3'] = x_unknown_tool__mutmut_3 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_4'] = x_unknown_tool__mutmut_4 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_5'] = x_unknown_tool__mutmut_5 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_6'] = x_unknown_tool__mutmut_6 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_7'] = x_unknown_tool__mutmut_7 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_8'] = x_unknown_tool__mutmut_8 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_9'] = x_unknown_tool__mutmut_9 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_10'] = x_unknown_tool__mutmut_10 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_11'] = x_unknown_tool__mutmut_11 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_12'] = x_unknown_tool__mutmut_12 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_13'] = x_unknown_tool__mutmut_13 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_14'] = x_unknown_tool__mutmut_14 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_15'] = x_unknown_tool__mutmut_15 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_16'] = x_unknown_tool__mutmut_16 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_17'] = x_unknown_tool__mutmut_17 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_18'] = x_unknown_tool__mutmut_18 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_19'] = x_unknown_tool__mutmut_19 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_20'] = x_unknown_tool__mutmut_20 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_21'] = x_unknown_tool__mutmut_21 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_22'] = x_unknown_tool__mutmut_22 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_23'] = x_unknown_tool__mutmut_23 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_24'] = x_unknown_tool__mutmut_24 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_25'] = x_unknown_tool__mutmut_25 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_26'] = x_unknown_tool__mutmut_26 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_27'] = x_unknown_tool__mutmut_27 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_28'] = x_unknown_tool__mutmut_28 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_29'] = x_unknown_tool__mutmut_29 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_30'] = x_unknown_tool__mutmut_30 # type: ignore # mutmut generated
mutants_x_unknown_tool__mutmut['x_unknown_tool__mutmut_31'] = x_unknown_tool__mutmut_31 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_handoff_drop__mutmut)
def handoff_drop(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_orig(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_1(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = None
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_2(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get(None)
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_3(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("XXtracefault.handoff.requiredXX")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_4(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("TRACEFAULT.HANDOFF.REQUIRED")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_5(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_6(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            break
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_7(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = None
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_8(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get(None, "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_9(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", None)
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_10(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_11(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", )
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_12(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("XXtracefault.handoff.payloadXX", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_13(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("TRACEFAULT.HANDOFF.PAYLOAD", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_14(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "XXXX")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_15(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_16(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = None
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_17(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(None)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_18(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = ""
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_19(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_20(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding(None, t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_21(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", None, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_22(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, None, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_23(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, None)]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_24(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding(t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_25(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_26(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_27(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, )]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_28(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("XXhandoff_dropXX", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_29(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("HANDOFF_DROP", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_30(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "XXhandoff payload is not a JSON objectXX")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_31(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a json object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_32(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "HANDOFF PAYLOAD IS NOT A JSON OBJECT")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_33(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = None
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_34(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) and payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_35(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_36(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(None) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_37(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) not in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_38(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "XXXX")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_39(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    None,
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_40(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    None,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_41(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    None,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_42(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    None,
                )
            ]
    return []


def x_handoff_drop__mutmut_43(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_44(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_45(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_46(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    )
            ]
    return []


def x_handoff_drop__mutmut_47(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "XXhandoff_dropXX",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_48(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "HANDOFF_DROP",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_49(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(None)}",
                )
            ]
    return []


def x_handoff_drop__mutmut_50(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {'XX, XX'.join(map(str, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_51(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(None, missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_52(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, None))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_53(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(missing))}",
                )
            ]
    return []


def x_handoff_drop__mutmut_54(t: Trace, th: dict[str, Any]) -> list[Finding]:
    """Fires when a handoff payload lacks a required field, or holds it as null or empty.
    Threshold: one field. A payload that is not a JSON object counts as dropped."""
    for s in t.spans:
        req = s.attrs.get("tracefault.handoff.required")
        if not isinstance(req, list):
            continue
        payload = s.attrs.get("tracefault.handoff.payload", "")
        if not isinstance(payload, dict):
            try:
                payload = json.loads(payload)
            except (TypeError, ValueError, RecursionError):
                payload = None
        if not isinstance(payload, dict):
            return [Finding("handoff_drop", t.trace_id, s.span_id, "handoff payload is not a JSON object")]
        # A field name that is not a string can never be present in a JSON object.
        missing = [f for f in req if not isinstance(f, str) or payload.get(f) in (None, "")]
        if missing:
            return [
                Finding(
                    "handoff_drop",
                    t.trace_id,
                    s.span_id,
                    f"handoff to {s.name} dropped required field {', '.join(map(str, ))}",
                )
            ]
    return []

mutants_x_handoff_drop__mutmut['_mutmut_orig'] = x_handoff_drop__mutmut_orig # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_1'] = x_handoff_drop__mutmut_1 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_2'] = x_handoff_drop__mutmut_2 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_3'] = x_handoff_drop__mutmut_3 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_4'] = x_handoff_drop__mutmut_4 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_5'] = x_handoff_drop__mutmut_5 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_6'] = x_handoff_drop__mutmut_6 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_7'] = x_handoff_drop__mutmut_7 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_8'] = x_handoff_drop__mutmut_8 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_9'] = x_handoff_drop__mutmut_9 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_10'] = x_handoff_drop__mutmut_10 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_11'] = x_handoff_drop__mutmut_11 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_12'] = x_handoff_drop__mutmut_12 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_13'] = x_handoff_drop__mutmut_13 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_14'] = x_handoff_drop__mutmut_14 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_15'] = x_handoff_drop__mutmut_15 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_16'] = x_handoff_drop__mutmut_16 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_17'] = x_handoff_drop__mutmut_17 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_18'] = x_handoff_drop__mutmut_18 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_19'] = x_handoff_drop__mutmut_19 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_20'] = x_handoff_drop__mutmut_20 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_21'] = x_handoff_drop__mutmut_21 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_22'] = x_handoff_drop__mutmut_22 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_23'] = x_handoff_drop__mutmut_23 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_24'] = x_handoff_drop__mutmut_24 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_25'] = x_handoff_drop__mutmut_25 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_26'] = x_handoff_drop__mutmut_26 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_27'] = x_handoff_drop__mutmut_27 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_28'] = x_handoff_drop__mutmut_28 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_29'] = x_handoff_drop__mutmut_29 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_30'] = x_handoff_drop__mutmut_30 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_31'] = x_handoff_drop__mutmut_31 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_32'] = x_handoff_drop__mutmut_32 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_33'] = x_handoff_drop__mutmut_33 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_34'] = x_handoff_drop__mutmut_34 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_35'] = x_handoff_drop__mutmut_35 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_36'] = x_handoff_drop__mutmut_36 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_37'] = x_handoff_drop__mutmut_37 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_38'] = x_handoff_drop__mutmut_38 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_39'] = x_handoff_drop__mutmut_39 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_40'] = x_handoff_drop__mutmut_40 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_41'] = x_handoff_drop__mutmut_41 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_42'] = x_handoff_drop__mutmut_42 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_43'] = x_handoff_drop__mutmut_43 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_44'] = x_handoff_drop__mutmut_44 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_45'] = x_handoff_drop__mutmut_45 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_46'] = x_handoff_drop__mutmut_46 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_47'] = x_handoff_drop__mutmut_47 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_48'] = x_handoff_drop__mutmut_48 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_49'] = x_handoff_drop__mutmut_49 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_50'] = x_handoff_drop__mutmut_50 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_51'] = x_handoff_drop__mutmut_51 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_52'] = x_handoff_drop__mutmut_52 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_53'] = x_handoff_drop__mutmut_53 # type: ignore # mutmut generated
mutants_x_handoff_drop__mutmut['x_handoff_drop__mutmut_54'] = x_handoff_drop__mutmut_54 # type: ignore # mutmut generated


DETECTORS = {
    "tool_error_loop": tool_error_loop,
    "repeated_calls": repeated_calls,
    "context_overflow": context_overflow,
    "wrong_tool": wrong_tool,
    "timeout": timeout,
    "budget_exhaustion": budget_exhaustion,
    "unknown_tool": unknown_tool,
    "handoff_drop": handoff_drop,
}
mutants_x_scan__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_scan__mutmut)
def scan(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(t, th)
    return out


def x_scan__mutmut_orig(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(t, th)
    return out


def x_scan__mutmut_1(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = None
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(t, th)
    return out


def x_scan__mutmut_2(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th and load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(t, th)
    return out


def x_scan__mutmut_3(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = None
    for fn in DETECTORS.values():
        out += fn(t, th)
    return out


def x_scan__mutmut_4(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out = fn(t, th)
    return out


def x_scan__mutmut_5(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out -= fn(t, th)
    return out


def x_scan__mutmut_6(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(None, th)
    return out


def x_scan__mutmut_7(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(t, None)
    return out


def x_scan__mutmut_8(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(th)
    return out


def x_scan__mutmut_9(t: Trace, th: dict[str, Any] | None = None) -> list[Finding]:
    th = th or load_thresholds()
    out: list[Finding] = []
    for fn in DETECTORS.values():
        out += fn(t, )
    return out

mutants_x_scan__mutmut['_mutmut_orig'] = x_scan__mutmut_orig # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_1'] = x_scan__mutmut_1 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_2'] = x_scan__mutmut_2 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_3'] = x_scan__mutmut_3 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_4'] = x_scan__mutmut_4 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_5'] = x_scan__mutmut_5 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_6'] = x_scan__mutmut_6 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_7'] = x_scan__mutmut_7 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_8'] = x_scan__mutmut_8 # type: ignore # mutmut generated
mutants_x_scan__mutmut['x_scan__mutmut_9'] = x_scan__mutmut_9 # type: ignore # mutmut generated

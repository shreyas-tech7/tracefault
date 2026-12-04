"""Prepare runs for blind labeling: draw a seeded sample and render each run as plain text.

The rendering shows the task, the limits the run was given, and every model and tool call with
its error or result. It never shows detector output. Control characters are stripped because the
text comes from traces.
"""

from __future__ import annotations

import random
import re
from typing import Any

from .convert import InputError
from .model import LLM, TOOL, Trace
from .realeval import TYPES, kappa_table

SPACES = re.compile(r"[\r\n\t\u2028\u2029\x85]")
CTRL = re.compile(r"[\x00-\x1f\x7f]")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_clean__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_clean__mutmut)
def clean(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_orig(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_1(x: object, n: int = 161) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_2(x: object, n: int = 160) -> str:
    s = None
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_3(x: object, n: int = 160) -> str:
    s = CTRL.sub(None, SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_4(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", None)
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_5(x: object, n: int = 160) -> str:
    s = CTRL.sub(SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_6(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", )
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_7(x: object, n: int = 160) -> str:
    s = CTRL.sub("XX?XX", SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_8(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(None, str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_9(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", None))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_10(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_11(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", ))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_12(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub("XX XX", str(x)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_13(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(None)))
    return s if len(s) <= n else s[:n] + "..."


def x_clean__mutmut_14(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if (len(s) <= n) and False else s[:n] + "..."


def x_clean__mutmut_15(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if (len(s) <= n) or True else s[:n] + "..."


def x_clean__mutmut_16(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if len(s) < n else s[:n] + "..."


def x_clean__mutmut_17(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] - "..."


def x_clean__mutmut_18(x: object, n: int = 160) -> str:
    s = CTRL.sub("?", SPACES.sub(" ", str(x)))
    return s if len(s) <= n else s[:n] + "XX...XX"

mutants_x_clean__mutmut['_mutmut_orig'] = x_clean__mutmut_orig # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_1'] = x_clean__mutmut_1 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_2'] = x_clean__mutmut_2 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_3'] = x_clean__mutmut_3 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_4'] = x_clean__mutmut_4 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_5'] = x_clean__mutmut_5 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_6'] = x_clean__mutmut_6 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_7'] = x_clean__mutmut_7 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_8'] = x_clean__mutmut_8 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_9'] = x_clean__mutmut_9 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_10'] = x_clean__mutmut_10 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_11'] = x_clean__mutmut_11 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_12'] = x_clean__mutmut_12 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_13'] = x_clean__mutmut_13 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_14'] = x_clean__mutmut_14 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_15'] = x_clean__mutmut_15 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_16'] = x_clean__mutmut_16 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_17'] = x_clean__mutmut_17 # type: ignore # mutmut generated
mutants_x_clean__mutmut['x_clean__mutmut_18'] = x_clean__mutmut_18 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__tools_line__mutmut)
def _tools_line(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_orig(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_1(allowed: object, defs: list[Any]) -> str:
    if isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_2(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(None, 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_3(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', None)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_4(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_5(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', )}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_6(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs and 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_7(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'XXnot givenXX', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_8(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'NOT GIVEN', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_9(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 301)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_10(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) and not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_11(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(None) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_12(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(None, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_13(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, None)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_14(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_15(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, )) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_16(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) != sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_17(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(None) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_18(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(None, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_19(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, None)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_20(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_21(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, )) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_22(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_23(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = None
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_24(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) - (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_25(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(None) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_26(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = "XX, XX".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_27(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(None, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_28(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, None)) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_29(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_30(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, )) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_31(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:9])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_32(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if (len(allowed) > 8) and False else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_33(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if (len(allowed) > 8) or True else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_34(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) >= 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_35(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 9 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_36(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else "XXXX"
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_37(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(None, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_38(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, None)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_39(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_40(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, )}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_41(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 201)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_42(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(None, 200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_43(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, None)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_44(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(200)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_45(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, )}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_46(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 201)}; defined {clean(defs, 300)}"


def x__tools_line__mutmut_47(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(None, 300)}"


def x__tools_line__mutmut_48(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, None)}"


def x__tools_line__mutmut_49(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(300)}"


def x__tools_line__mutmut_50(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, )}"


def x__tools_line__mutmut_51(allowed: object, defs: list[Any]) -> str:
    if not isinstance(allowed, list):
        return f"tools: allowed not given, defined {clean(defs or 'not given', 300)}"
    if sorted(map(str, allowed)) == sorted(map(str, defs)) or not defs:
        short = ", ".join(map(str, allowed[:8])) + (
            f", ... ({len(allowed)} in all)" if len(allowed) > 8 else ""
        )
        return f"tools: the same tools are allowed and defined: {clean(short, 200)}"
    return f"tools: allowed {clean(allowed, 200)}; defined {clean(defs, 301)}"

mutants_x__tools_line__mutmut['_mutmut_orig'] = x__tools_line__mutmut_orig # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_1'] = x__tools_line__mutmut_1 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_2'] = x__tools_line__mutmut_2 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_3'] = x__tools_line__mutmut_3 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_4'] = x__tools_line__mutmut_4 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_5'] = x__tools_line__mutmut_5 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_6'] = x__tools_line__mutmut_6 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_7'] = x__tools_line__mutmut_7 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_8'] = x__tools_line__mutmut_8 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_9'] = x__tools_line__mutmut_9 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_10'] = x__tools_line__mutmut_10 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_11'] = x__tools_line__mutmut_11 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_12'] = x__tools_line__mutmut_12 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_13'] = x__tools_line__mutmut_13 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_14'] = x__tools_line__mutmut_14 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_15'] = x__tools_line__mutmut_15 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_16'] = x__tools_line__mutmut_16 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_17'] = x__tools_line__mutmut_17 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_18'] = x__tools_line__mutmut_18 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_19'] = x__tools_line__mutmut_19 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_20'] = x__tools_line__mutmut_20 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_21'] = x__tools_line__mutmut_21 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_22'] = x__tools_line__mutmut_22 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_23'] = x__tools_line__mutmut_23 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_24'] = x__tools_line__mutmut_24 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_25'] = x__tools_line__mutmut_25 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_26'] = x__tools_line__mutmut_26 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_27'] = x__tools_line__mutmut_27 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_28'] = x__tools_line__mutmut_28 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_29'] = x__tools_line__mutmut_29 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_30'] = x__tools_line__mutmut_30 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_31'] = x__tools_line__mutmut_31 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_32'] = x__tools_line__mutmut_32 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_33'] = x__tools_line__mutmut_33 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_34'] = x__tools_line__mutmut_34 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_35'] = x__tools_line__mutmut_35 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_36'] = x__tools_line__mutmut_36 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_37'] = x__tools_line__mutmut_37 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_38'] = x__tools_line__mutmut_38 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_39'] = x__tools_line__mutmut_39 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_40'] = x__tools_line__mutmut_40 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_41'] = x__tools_line__mutmut_41 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_42'] = x__tools_line__mutmut_42 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_43'] = x__tools_line__mutmut_43 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_44'] = x__tools_line__mutmut_44 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_45'] = x__tools_line__mutmut_45 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_46'] = x__tools_line__mutmut_46 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_47'] = x__tools_line__mutmut_47 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_48'] = x__tools_line__mutmut_48 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_49'] = x__tools_line__mutmut_49 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_50'] = x__tools_line__mutmut_50 # type: ignore # mutmut generated
mutants_x__tools_line__mutmut['x__tools_line__mutmut_51'] = x__tools_line__mutmut_51 # type: ignore # mutmut generated
mutants_x_render__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_render__mutmut)
def render(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_orig(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_1(t: Trace, case_id: str, max_events: int = 31) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_2(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = None
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_3(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = None
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_4(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(None, "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_5(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", None) for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_6(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get("not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_7(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", ) for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_8(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "XXnot givenXX") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_9(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "NOT GIVEN") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_10(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("XXcontext_limitXX", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_11(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("CONTEXT_LIMIT", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_12(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "XXbudget_tokensXX", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_13(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "BUDGET_TOKENS", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_14(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "XXtimeout_sXX")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_15(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "TIMEOUT_S")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_16(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = None
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_17(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get(None) for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_18(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("XXnameXX") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_19(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("NAME") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_20(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get(None, []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_21(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", None) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_22(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get([]) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_23(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", ) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_24(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("XXgen_ai.tool.definitionsXX", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_25(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("GEN_AI.TOOL.DEFINITIONS", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_26(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = None
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_27(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") and t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_28(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") and r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_29(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get(None) or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_30(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("XXtracefault.promptXX") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_31(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("TRACEFAULT.PROMPT") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_32(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get(None) or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_33(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("XXtracefault.taskXX") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_34(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("TRACEFAULT.TASK") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_35(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = None
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_36(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(None, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_37(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, None)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_38(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_39(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, )}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_40(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 401)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_41(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['XXcontext_limitXX']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_42(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['CONTEXT_LIMIT']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_43(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['XXbudget_tokensXX']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_44(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['BUDGET_TOKENS']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_45(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['XXtimeout_sXX']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_46(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['TIMEOUT_S']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_47(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(None, defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_48(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), None),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_49(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_50(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), ),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_51(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get(None), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_52(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("XXtracefault.tools.allowedXX"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_53(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("TRACEFAULT.TOOLS.ALLOWED"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_54(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = None
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_55(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 1
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_56(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_57(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            break
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_58(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n = 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_59(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n -= 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_60(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 2
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_61(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n >= max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_62(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                None
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_63(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) + max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_64(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(None) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_65(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind not in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_66(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            return
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_67(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind != LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_68(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = None
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_69(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get(None, [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_70(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", None)
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_71(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get([""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_72(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", )
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_73(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("XXgen_ai.response.finish_reasonsXX", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_74(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("GEN_AI.RESPONSE.FINISH_REASONS", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_75(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", ["XXXX"])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_76(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = None
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_77(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if (isinstance(fin, list) and fin) and False else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_78(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if (isinstance(fin, list) and fin) or True else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_79(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[1] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_80(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) or fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_81(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                None
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_82(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(None, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_83(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, None)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_84(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_85(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, )} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_86(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 21)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_87(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(None, 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_88(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), None)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_89(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_90(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), )}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_91(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get(None, ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_92(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', None), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_93(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get(''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_94(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_95(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('XXtracefault.output_textXX', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_96(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('TRACEFAULT.OUTPUT_TEXT', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_97(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', 'XXXX'), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_98(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 111)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_99(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = None
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_100(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(None, 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_101(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), None)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_102(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_103(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), )
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_104(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get(None, ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_105(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", None), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_106(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get(""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_107(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_108(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("XXgen_ai.tool.call.argumentsXX", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_109(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("GEN_AI.TOOL.CALL.ARGUMENTS", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_110(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", "XXXX"), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_111(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 121)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_112(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = None
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_113(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if (s.error) and False
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_114(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if (s.error) or True
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_115(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(None, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_116(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, None)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_117(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_118(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, )}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_119(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 141)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_120(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(None, 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_121(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), None)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_122(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_123(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), )}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_124(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get(None, ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_125(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', None), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_126(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get(''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_127(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_128(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('XXgen_ai.tool.call.resultXX', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_129(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('GEN_AI.TOOL.CALL.RESULT', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_130(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', 'XXXX'), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_131(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 91)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_132(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(None)
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_133(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(None, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_134(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, None)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_135(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_136(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, )} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_137(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name and s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_138(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 41)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_139(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("XXtracefault.stop_reasonXX", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_140(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("TRACEFAULT.STOP_REASON", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_141(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "XXtracefault.exit_statusXX"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_142(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "TRACEFAULT.EXIT_STATUS"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_143(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k not in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_144(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(None)
    return "\n".join(lines) + "\n"


def x_render__mutmut_145(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split(None)[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_146(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('XX.XX')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_147(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[+1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_148(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-2]}={clean(r[k], 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_149(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(None, 40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_150(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], None)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_151(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(40)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_152(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], )}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_153(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 41)}")
    return "\n".join(lines) + "\n"


def x_render__mutmut_154(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) - "\n"


def x_render__mutmut_155(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(None) + "\n"


def x_render__mutmut_156(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "XX\nXX".join(lines) + "\n"


def x_render__mutmut_157(t: Trace, case_id: str, max_events: int = 30) -> str:
    r = t.root.attrs
    lim = {k: r.get(f"tracefault.{k}", "not given") for k in ("context_limit", "budget_tokens", "timeout_s")}
    defs = [d.get("name") for d in r.get("gen_ai.tool.definitions", []) if isinstance(d, dict)]
    task = r.get("tracefault.prompt") or r.get("tracefault.task") or t.root.name
    lines = [
        f"RUN {case_id}",
        f"task: {clean(task, 400)}",
        f"limits: context_limit={lim['context_limit']} budget_tokens={lim['budget_tokens']} timeout_s={lim['timeout_s']}",
        _tools_line(r.get("tracefault.tools.allowed"), defs),
    ]
    n = 0
    for s in t.spans:
        if s.kind not in (LLM, TOOL):
            continue
        n += 1
        if n > max_events:
            lines.append(
                f"... run continues, {sum(x.kind in (LLM, TOOL) for x in t.spans) - max_events} more events cut"
            )
            break
        if s.kind == LLM:
            fin = s.attrs.get("gen_ai.response.finish_reasons", [""])
            fin = fin[0] if isinstance(fin, list) and fin else fin
            lines.append(
                f"[{n}] MODEL in={s.input_tokens} out={s.output_tokens} finish={clean(fin, 20)} "
                f"says: {clean(s.attrs.get('tracefault.output_text', ''), 110)}"
            )
        else:
            args = clean(s.attrs.get("gen_ai.tool.call.arguments", ""), 120)
            res = (
                f"ERROR {clean(s.error, 140)}"
                if s.error
                else f"ok: {clean(s.attrs.get('gen_ai.tool.call.result', ''), 90)}"
            )
            lines.append(f"[{n}] TOOL {clean(s.tool_name or s.name, 40)} {args} -> {res} ({s.duration:.1f}s)")
    for k in ("tracefault.stop_reason", "tracefault.exit_status"):
        if k in r:
            lines.append(f"end: {k.split('.')[-1]}={clean(r[k], 40)}")
    return "\n".join(lines) + "XX\nXX"

mutants_x_render__mutmut['_mutmut_orig'] = x_render__mutmut_orig # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_1'] = x_render__mutmut_1 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_2'] = x_render__mutmut_2 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_3'] = x_render__mutmut_3 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_4'] = x_render__mutmut_4 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_5'] = x_render__mutmut_5 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_6'] = x_render__mutmut_6 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_7'] = x_render__mutmut_7 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_8'] = x_render__mutmut_8 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_9'] = x_render__mutmut_9 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_10'] = x_render__mutmut_10 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_11'] = x_render__mutmut_11 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_12'] = x_render__mutmut_12 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_13'] = x_render__mutmut_13 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_14'] = x_render__mutmut_14 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_15'] = x_render__mutmut_15 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_16'] = x_render__mutmut_16 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_17'] = x_render__mutmut_17 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_18'] = x_render__mutmut_18 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_19'] = x_render__mutmut_19 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_20'] = x_render__mutmut_20 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_21'] = x_render__mutmut_21 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_22'] = x_render__mutmut_22 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_23'] = x_render__mutmut_23 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_24'] = x_render__mutmut_24 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_25'] = x_render__mutmut_25 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_26'] = x_render__mutmut_26 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_27'] = x_render__mutmut_27 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_28'] = x_render__mutmut_28 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_29'] = x_render__mutmut_29 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_30'] = x_render__mutmut_30 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_31'] = x_render__mutmut_31 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_32'] = x_render__mutmut_32 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_33'] = x_render__mutmut_33 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_34'] = x_render__mutmut_34 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_35'] = x_render__mutmut_35 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_36'] = x_render__mutmut_36 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_37'] = x_render__mutmut_37 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_38'] = x_render__mutmut_38 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_39'] = x_render__mutmut_39 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_40'] = x_render__mutmut_40 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_41'] = x_render__mutmut_41 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_42'] = x_render__mutmut_42 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_43'] = x_render__mutmut_43 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_44'] = x_render__mutmut_44 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_45'] = x_render__mutmut_45 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_46'] = x_render__mutmut_46 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_47'] = x_render__mutmut_47 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_48'] = x_render__mutmut_48 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_49'] = x_render__mutmut_49 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_50'] = x_render__mutmut_50 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_51'] = x_render__mutmut_51 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_52'] = x_render__mutmut_52 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_53'] = x_render__mutmut_53 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_54'] = x_render__mutmut_54 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_55'] = x_render__mutmut_55 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_56'] = x_render__mutmut_56 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_57'] = x_render__mutmut_57 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_58'] = x_render__mutmut_58 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_59'] = x_render__mutmut_59 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_60'] = x_render__mutmut_60 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_61'] = x_render__mutmut_61 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_62'] = x_render__mutmut_62 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_63'] = x_render__mutmut_63 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_64'] = x_render__mutmut_64 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_65'] = x_render__mutmut_65 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_66'] = x_render__mutmut_66 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_67'] = x_render__mutmut_67 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_68'] = x_render__mutmut_68 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_69'] = x_render__mutmut_69 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_70'] = x_render__mutmut_70 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_71'] = x_render__mutmut_71 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_72'] = x_render__mutmut_72 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_73'] = x_render__mutmut_73 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_74'] = x_render__mutmut_74 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_75'] = x_render__mutmut_75 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_76'] = x_render__mutmut_76 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_77'] = x_render__mutmut_77 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_78'] = x_render__mutmut_78 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_79'] = x_render__mutmut_79 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_80'] = x_render__mutmut_80 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_81'] = x_render__mutmut_81 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_82'] = x_render__mutmut_82 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_83'] = x_render__mutmut_83 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_84'] = x_render__mutmut_84 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_85'] = x_render__mutmut_85 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_86'] = x_render__mutmut_86 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_87'] = x_render__mutmut_87 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_88'] = x_render__mutmut_88 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_89'] = x_render__mutmut_89 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_90'] = x_render__mutmut_90 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_91'] = x_render__mutmut_91 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_92'] = x_render__mutmut_92 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_93'] = x_render__mutmut_93 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_94'] = x_render__mutmut_94 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_95'] = x_render__mutmut_95 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_96'] = x_render__mutmut_96 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_97'] = x_render__mutmut_97 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_98'] = x_render__mutmut_98 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_99'] = x_render__mutmut_99 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_100'] = x_render__mutmut_100 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_101'] = x_render__mutmut_101 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_102'] = x_render__mutmut_102 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_103'] = x_render__mutmut_103 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_104'] = x_render__mutmut_104 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_105'] = x_render__mutmut_105 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_106'] = x_render__mutmut_106 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_107'] = x_render__mutmut_107 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_108'] = x_render__mutmut_108 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_109'] = x_render__mutmut_109 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_110'] = x_render__mutmut_110 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_111'] = x_render__mutmut_111 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_112'] = x_render__mutmut_112 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_113'] = x_render__mutmut_113 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_114'] = x_render__mutmut_114 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_115'] = x_render__mutmut_115 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_116'] = x_render__mutmut_116 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_117'] = x_render__mutmut_117 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_118'] = x_render__mutmut_118 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_119'] = x_render__mutmut_119 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_120'] = x_render__mutmut_120 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_121'] = x_render__mutmut_121 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_122'] = x_render__mutmut_122 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_123'] = x_render__mutmut_123 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_124'] = x_render__mutmut_124 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_125'] = x_render__mutmut_125 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_126'] = x_render__mutmut_126 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_127'] = x_render__mutmut_127 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_128'] = x_render__mutmut_128 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_129'] = x_render__mutmut_129 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_130'] = x_render__mutmut_130 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_131'] = x_render__mutmut_131 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_132'] = x_render__mutmut_132 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_133'] = x_render__mutmut_133 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_134'] = x_render__mutmut_134 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_135'] = x_render__mutmut_135 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_136'] = x_render__mutmut_136 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_137'] = x_render__mutmut_137 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_138'] = x_render__mutmut_138 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_139'] = x_render__mutmut_139 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_140'] = x_render__mutmut_140 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_141'] = x_render__mutmut_141 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_142'] = x_render__mutmut_142 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_143'] = x_render__mutmut_143 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_144'] = x_render__mutmut_144 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_145'] = x_render__mutmut_145 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_146'] = x_render__mutmut_146 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_147'] = x_render__mutmut_147 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_148'] = x_render__mutmut_148 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_149'] = x_render__mutmut_149 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_150'] = x_render__mutmut_150 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_151'] = x_render__mutmut_151 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_152'] = x_render__mutmut_152 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_153'] = x_render__mutmut_153 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_154'] = x_render__mutmut_154 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_155'] = x_render__mutmut_155 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_156'] = x_render__mutmut_156 # type: ignore # mutmut generated
mutants_x_render__mutmut['x_render__mutmut_157'] = x_render__mutmut_157 # type: ignore # mutmut generated
mutants_x_sample__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_sample__mutmut)
def sample(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_orig(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_1(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = None
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_2(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(None)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_3(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = None
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_4(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(None, n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_5(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), None)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_6(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_7(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), )]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_8(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(None), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_9(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(None)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_10(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"XXcase_idXX": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_11(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"CASE_ID": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_12(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "XXsourceXX": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_13(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "SOURCE": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_14(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "XXtrace_idXX": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_15(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "TRACE_ID": tid} for i, (src, tid) in enumerate(picked, 1)
    ]


def x_sample__mutmut_16(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(None, 1)
    ]


def x_sample__mutmut_17(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, None)
    ]


def x_sample__mutmut_18(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(1)
    ]


def x_sample__mutmut_19(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, )
    ]


def x_sample__mutmut_20(ids: dict[str, list[str]], counts: dict[str, int], seed: int) -> list[dict[str, Any]]:
    """Draw `counts[source]` trace ids from each source with a fixed seed, shuffle, and name them R001..."""
    rng = random.Random(seed)
    picked = [(src, tid) for src, n in counts.items() for tid in rng.sample(sorted(ids[src]), n)]
    rng.shuffle(picked)
    return [
        {"case_id": f"R{i:03d}", "source": src, "trace_id": tid} for i, (src, tid) in enumerate(picked, 2)
    ]

mutants_x_sample__mutmut['_mutmut_orig'] = x_sample__mutmut_orig # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_1'] = x_sample__mutmut_1 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_2'] = x_sample__mutmut_2 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_3'] = x_sample__mutmut_3 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_4'] = x_sample__mutmut_4 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_5'] = x_sample__mutmut_5 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_6'] = x_sample__mutmut_6 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_7'] = x_sample__mutmut_7 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_8'] = x_sample__mutmut_8 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_9'] = x_sample__mutmut_9 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_10'] = x_sample__mutmut_10 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_11'] = x_sample__mutmut_11 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_12'] = x_sample__mutmut_12 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_13'] = x_sample__mutmut_13 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_14'] = x_sample__mutmut_14 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_15'] = x_sample__mutmut_15 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_16'] = x_sample__mutmut_16 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_17'] = x_sample__mutmut_17 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_18'] = x_sample__mutmut_18 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_19'] = x_sample__mutmut_19 # type: ignore # mutmut generated
mutants_x_sample__mutmut['x_sample__mutmut_20'] = x_sample__mutmut_20 # type: ignore # mutmut generated
mutants_x_merge__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_merge__mutmut)
def merge(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_orig(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_1(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = None
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_2(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = None
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_3(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) + set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_4(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(None) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_5(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get(None, [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_6(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", None)) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_7(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get([])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_8(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", )) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_9(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("XXlabelsXX", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_10(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("LABELS", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_11(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(None)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_12(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad and "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_13(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "XXidXX" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_14(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "ID" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_15(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_16(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(None)
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_17(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = None
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_18(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["XXidXX"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_19(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["ID"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_20(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(None)
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_21(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(None))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_22(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["XXlabelsXX"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_23(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["LABELS"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_24(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = None
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_25(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(None, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_26(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, None), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_27(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index("labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_28(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, ), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_29(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "XXlabeler AXX"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_30(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler a"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_31(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "LABELER A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_32(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(None, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_33(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, None), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_34(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index("labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_35(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, ), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_36(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "XXlabeler BXX"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_37(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler b"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_38(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "LABELER B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_39(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(None, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_40(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, None)
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_41(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index("adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_42(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, )
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_43(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "XXadjudicatorXX")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_44(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "ADJUDICATOR")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_45(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = None
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_46(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = None
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_47(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["XXcase_idXX"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_48(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["CASE_ID"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_49(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la and cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_50(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_51(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_52(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(None)
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_53(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(None)
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_54(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(None))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_55(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(None)
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_56(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(None))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_57(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = None
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_58(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] == lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_59(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated or cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_60(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_61(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(None)
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_62(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            None
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_63(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "XXidXX": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_64(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "ID": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_65(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "XXtrace_idXX": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_66(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "TRACE_ID": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_67(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["XXtrace_idXX"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_68(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["TRACE_ID"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_69(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "XXsourceXX": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_70(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "SOURCE": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_71(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["XXsourceXX"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_72(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["SOURCE"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_73(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "XXlabelsXX": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_74(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "LABELS": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_75(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if (adjudicated) and False else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_76(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if (adjudicated) or True else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_77(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "XXlabeler_aXX": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_78(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "LABELER_A": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_79(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "XXlabeler_bXX": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_80(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "LABELER_B": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_81(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "XXadjudicatedXX": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_82(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "ADJUDICATED": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_83(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "XXmethodXX": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_84(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "METHOD": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_85(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "XXblind double label, third labeler settles disagreementsXX",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_86(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "BLIND DOUBLE LABEL, THIRD LABELER SETTLES DISAGREEMENTS",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_87(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = None
    return cases, agree


def x_merge__mutmut_88(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "XXnXX": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_89(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "N": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_90(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "XXdisagreementsXX": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_91(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "DISAGREEMENTS": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_92(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(None),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_93(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["XXadjudicatedXX"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_94(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["ADJUDICATED"] for c in cases),
        "table": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_95(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "XXtableXX": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_96(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "TABLE": kappa_table(sa, sb),
    }
    return cases, agree


def x_merge__mutmut_97(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(None, sb),
    }
    return cases, agree


def x_merge__mutmut_98(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, None),
    }
    return cases, agree


def x_merge__mutmut_99(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sb),
    }
    return cases, agree


def x_merge__mutmut_100(
    sample_rows: list[dict[str, Any]],
    a: list[dict[str, Any]],
    b: list[dict[str, Any]],
    adj: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Join two labelers and an adjudicator into cases. Agreement is measured before adjudication."""

    def index(rows: list[dict[str, Any]], who: str) -> dict[str, list[str]]:
        out = {}
        for r in rows:
            bad = set(r.get("labels", [])) - set(TYPES)
            if bad or "id" not in r:
                raise InputError(f"{who}: bad row {r!r}")
            out[r["id"]] = sorted(set(r["labels"]))
        return out

    la, lb, lj = index(a, "labeler A"), index(b, "labeler B"), index(adj, "adjudicator")
    cases, sa, sb = [], [], []
    for row in sample_rows:
        cid = row["case_id"]
        if cid not in la or cid not in lb:
            raise InputError(f"{cid}: missing a label from labeler A or B")
        sa.append(set(la[cid]))
        sb.append(set(lb[cid]))
        adjudicated = la[cid] != lb[cid]
        if adjudicated and cid not in lj:
            raise InputError(f"{cid}: labelers disagree and there is no adjudication")
        cases.append(
            {
                "id": cid,
                "trace_id": row["trace_id"],
                "source": row["source"],
                "labels": lj[cid] if adjudicated else la[cid],
                "labeler_a": la[cid],
                "labeler_b": lb[cid],
                "adjudicated": adjudicated,
                "method": "blind double label, third labeler settles disagreements",
            }
        )
    agree = {
        "n": len(cases),
        "disagreements": sum(c["adjudicated"] for c in cases),
        "table": kappa_table(sa, ),
    }
    return cases, agree

mutants_x_merge__mutmut['_mutmut_orig'] = x_merge__mutmut_orig # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_1'] = x_merge__mutmut_1 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_2'] = x_merge__mutmut_2 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_3'] = x_merge__mutmut_3 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_4'] = x_merge__mutmut_4 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_5'] = x_merge__mutmut_5 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_6'] = x_merge__mutmut_6 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_7'] = x_merge__mutmut_7 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_8'] = x_merge__mutmut_8 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_9'] = x_merge__mutmut_9 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_10'] = x_merge__mutmut_10 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_11'] = x_merge__mutmut_11 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_12'] = x_merge__mutmut_12 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_13'] = x_merge__mutmut_13 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_14'] = x_merge__mutmut_14 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_15'] = x_merge__mutmut_15 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_16'] = x_merge__mutmut_16 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_17'] = x_merge__mutmut_17 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_18'] = x_merge__mutmut_18 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_19'] = x_merge__mutmut_19 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_20'] = x_merge__mutmut_20 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_21'] = x_merge__mutmut_21 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_22'] = x_merge__mutmut_22 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_23'] = x_merge__mutmut_23 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_24'] = x_merge__mutmut_24 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_25'] = x_merge__mutmut_25 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_26'] = x_merge__mutmut_26 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_27'] = x_merge__mutmut_27 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_28'] = x_merge__mutmut_28 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_29'] = x_merge__mutmut_29 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_30'] = x_merge__mutmut_30 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_31'] = x_merge__mutmut_31 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_32'] = x_merge__mutmut_32 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_33'] = x_merge__mutmut_33 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_34'] = x_merge__mutmut_34 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_35'] = x_merge__mutmut_35 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_36'] = x_merge__mutmut_36 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_37'] = x_merge__mutmut_37 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_38'] = x_merge__mutmut_38 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_39'] = x_merge__mutmut_39 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_40'] = x_merge__mutmut_40 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_41'] = x_merge__mutmut_41 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_42'] = x_merge__mutmut_42 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_43'] = x_merge__mutmut_43 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_44'] = x_merge__mutmut_44 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_45'] = x_merge__mutmut_45 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_46'] = x_merge__mutmut_46 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_47'] = x_merge__mutmut_47 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_48'] = x_merge__mutmut_48 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_49'] = x_merge__mutmut_49 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_50'] = x_merge__mutmut_50 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_51'] = x_merge__mutmut_51 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_52'] = x_merge__mutmut_52 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_53'] = x_merge__mutmut_53 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_54'] = x_merge__mutmut_54 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_55'] = x_merge__mutmut_55 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_56'] = x_merge__mutmut_56 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_57'] = x_merge__mutmut_57 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_58'] = x_merge__mutmut_58 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_59'] = x_merge__mutmut_59 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_60'] = x_merge__mutmut_60 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_61'] = x_merge__mutmut_61 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_62'] = x_merge__mutmut_62 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_63'] = x_merge__mutmut_63 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_64'] = x_merge__mutmut_64 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_65'] = x_merge__mutmut_65 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_66'] = x_merge__mutmut_66 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_67'] = x_merge__mutmut_67 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_68'] = x_merge__mutmut_68 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_69'] = x_merge__mutmut_69 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_70'] = x_merge__mutmut_70 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_71'] = x_merge__mutmut_71 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_72'] = x_merge__mutmut_72 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_73'] = x_merge__mutmut_73 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_74'] = x_merge__mutmut_74 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_75'] = x_merge__mutmut_75 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_76'] = x_merge__mutmut_76 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_77'] = x_merge__mutmut_77 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_78'] = x_merge__mutmut_78 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_79'] = x_merge__mutmut_79 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_80'] = x_merge__mutmut_80 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_81'] = x_merge__mutmut_81 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_82'] = x_merge__mutmut_82 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_83'] = x_merge__mutmut_83 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_84'] = x_merge__mutmut_84 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_85'] = x_merge__mutmut_85 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_86'] = x_merge__mutmut_86 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_87'] = x_merge__mutmut_87 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_88'] = x_merge__mutmut_88 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_89'] = x_merge__mutmut_89 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_90'] = x_merge__mutmut_90 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_91'] = x_merge__mutmut_91 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_92'] = x_merge__mutmut_92 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_93'] = x_merge__mutmut_93 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_94'] = x_merge__mutmut_94 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_95'] = x_merge__mutmut_95 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_96'] = x_merge__mutmut_96 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_97'] = x_merge__mutmut_97 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_98'] = x_merge__mutmut_98 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_99'] = x_merge__mutmut_99 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_100'] = x_merge__mutmut_100 # type: ignore # mutmut generated

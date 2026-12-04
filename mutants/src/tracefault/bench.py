"""Tune the thresholds on one seed, then measure precision and recall on another.

The bench sends every generated trace through a converter first: even traces go
through OTLP JSON, odd traces through JSON Lines. So the numbers cover the readers too.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import platform
import time
from collections import Counter
from pathlib import Path
from typing import Any

from . import __version__
from .cluster import cluster
from .convert import parse_text, to_jsonl, to_otlp
from .detect import DEFAULTS, DETECTORS, scan, tuned_on_seed
from .generate import FAULTS, generate, generate_multi
from .model import Trace

TUNE_SEED = 1
GRID: dict[str, list[float]] = {
    "tool_error_loop.min_errors": [2, 3, 4, 5],
    "repeated_calls.min_repeats": [2, 3, 4, 5],
    "context_overflow.near_ratio": [0.8, 0.85, 0.9, 0.95],
    "context_overflow.drop_ratio": [0.4, 0.5, 0.6, 0.7, 0.8],
    "wrong_tool.min_offtask": [1, 2, 3],
    "timeout.ratio": [0.9, 0.95, 1.0, 1.05],
    "budget_exhaustion.ratio": [0.9, 0.95, 1.0, 1.05],
}
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_wilson__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_wilson__mutmut)
def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_orig(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_1(k: int, n: int, z: float = 2.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_2(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n != 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_3(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 1:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_4(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (1.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_5(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_6(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = None
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_7(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k * n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_8(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = None
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_9(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 - z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_10(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 2 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_11(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z * n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_12(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z / z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_13(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = None
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_14(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) * d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_15(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p - z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_16(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z * (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_17(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z / z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_18(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 / n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_19(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (3 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_20(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = None
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_21(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) * d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_22(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z / math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_23(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(None) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_24(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n - z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_25(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) * n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_26(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p / (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_27(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 + p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_28(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (2 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_29(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z * (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_30(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z / z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_31(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n / n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_32(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 / n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_33(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (5 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_34(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = None
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_35(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if (k == 0) and False else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_36(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if (k == 0) or True else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_37(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 1.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_38(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k != 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_39(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 1 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_40(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(None, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_41(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, None)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_42(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_43(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, )
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_44(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(1.0, c - h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_45(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c + h)
    hi = 1.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_46(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = None
    return (lo, hi)


def x_wilson__mutmut_47(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if (k == n) and False else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_48(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if (k == n) or True else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_49(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 2.0 if k == n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_50(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k != n else min(1.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_51(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(None, c + h)
    return (lo, hi)


def x_wilson__mutmut_52(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, None)
    return (lo, hi)


def x_wilson__mutmut_53(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(c + h)
    return (lo, hi)


def x_wilson__mutmut_54(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, )
    return (lo, hi)


def x_wilson__mutmut_55(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(2.0, c + h)
    return (lo, hi)


def x_wilson__mutmut_56(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    lo = 0.0 if k == 0 else max(0.0, c - h)
    hi = 1.0 if k == n else min(1.0, c - h)
    return (lo, hi)

mutants_x_wilson__mutmut['_mutmut_orig'] = x_wilson__mutmut_orig # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_1'] = x_wilson__mutmut_1 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_2'] = x_wilson__mutmut_2 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_3'] = x_wilson__mutmut_3 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_4'] = x_wilson__mutmut_4 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_5'] = x_wilson__mutmut_5 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_6'] = x_wilson__mutmut_6 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_7'] = x_wilson__mutmut_7 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_8'] = x_wilson__mutmut_8 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_9'] = x_wilson__mutmut_9 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_10'] = x_wilson__mutmut_10 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_11'] = x_wilson__mutmut_11 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_12'] = x_wilson__mutmut_12 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_13'] = x_wilson__mutmut_13 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_14'] = x_wilson__mutmut_14 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_15'] = x_wilson__mutmut_15 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_16'] = x_wilson__mutmut_16 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_17'] = x_wilson__mutmut_17 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_18'] = x_wilson__mutmut_18 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_19'] = x_wilson__mutmut_19 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_20'] = x_wilson__mutmut_20 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_21'] = x_wilson__mutmut_21 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_22'] = x_wilson__mutmut_22 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_23'] = x_wilson__mutmut_23 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_24'] = x_wilson__mutmut_24 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_25'] = x_wilson__mutmut_25 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_26'] = x_wilson__mutmut_26 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_27'] = x_wilson__mutmut_27 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_28'] = x_wilson__mutmut_28 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_29'] = x_wilson__mutmut_29 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_30'] = x_wilson__mutmut_30 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_31'] = x_wilson__mutmut_31 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_32'] = x_wilson__mutmut_32 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_33'] = x_wilson__mutmut_33 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_34'] = x_wilson__mutmut_34 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_35'] = x_wilson__mutmut_35 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_36'] = x_wilson__mutmut_36 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_37'] = x_wilson__mutmut_37 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_38'] = x_wilson__mutmut_38 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_39'] = x_wilson__mutmut_39 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_40'] = x_wilson__mutmut_40 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_41'] = x_wilson__mutmut_41 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_42'] = x_wilson__mutmut_42 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_43'] = x_wilson__mutmut_43 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_44'] = x_wilson__mutmut_44 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_45'] = x_wilson__mutmut_45 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_46'] = x_wilson__mutmut_46 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_47'] = x_wilson__mutmut_47 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_48'] = x_wilson__mutmut_48 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_49'] = x_wilson__mutmut_49 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_50'] = x_wilson__mutmut_50 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_51'] = x_wilson__mutmut_51 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_52'] = x_wilson__mutmut_52 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_53'] = x_wilson__mutmut_53 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_54'] = x_wilson__mutmut_54 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_55'] = x_wilson__mutmut_55 # type: ignore # mutmut generated
mutants_x_wilson__mutmut['x_wilson__mutmut_56'] = x_wilson__mutmut_56 # type: ignore # mutmut generated
mutants_x_rate__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_rate__mutmut)
def rate(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_orig(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_1(k: int, n: int) -> dict[str, Any]:
    lo, hi = None
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_2(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(None, n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_3(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, None)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_4(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_5(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, )
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_6(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"XXkXX": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_7(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"K": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_8(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "XXnXX": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_9(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "N": n, "rate": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_10(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "XXrateXX": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_11(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "RATE": k / n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_12(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if (n) and False else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_13(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if (n) or True else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_14(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k * n if n else 0.0, "lo": lo, "hi": hi}


def x_rate__mutmut_15(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if n else 1.0, "lo": lo, "hi": hi}


def x_rate__mutmut_16(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "XXloXX": lo, "hi": hi}


def x_rate__mutmut_17(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "LO": lo, "hi": hi}


def x_rate__mutmut_18(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "XXhiXX": hi}


def x_rate__mutmut_19(k: int, n: int) -> dict[str, Any]:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": k / n if n else 0.0, "lo": lo, "HI": hi}

mutants_x_rate__mutmut['_mutmut_orig'] = x_rate__mutmut_orig # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_1'] = x_rate__mutmut_1 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_2'] = x_rate__mutmut_2 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_3'] = x_rate__mutmut_3 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_4'] = x_rate__mutmut_4 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_5'] = x_rate__mutmut_5 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_6'] = x_rate__mutmut_6 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_7'] = x_rate__mutmut_7 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_8'] = x_rate__mutmut_8 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_9'] = x_rate__mutmut_9 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_10'] = x_rate__mutmut_10 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_11'] = x_rate__mutmut_11 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_12'] = x_rate__mutmut_12 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_13'] = x_rate__mutmut_13 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_14'] = x_rate__mutmut_14 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_15'] = x_rate__mutmut_15 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_16'] = x_rate__mutmut_16 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_17'] = x_rate__mutmut_17 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_18'] = x_rate__mutmut_18 # type: ignore # mutmut generated
mutants_x_rate__mutmut['x_rate__mutmut_19'] = x_rate__mutmut_19 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_roundtrip__mutmut)
def roundtrip(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_orig(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_1(traces: list[Trace]) -> list[Trace]:
    out = None
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_2(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(None):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_3(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i / 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_4(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 3 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_5(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 != 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_6(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 1:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_7(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out = parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_8(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out -= parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_9(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(None, "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_10(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), None, "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_11(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", None)
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_12(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text("otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_13(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_14(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", )
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_15(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(None), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_16(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp(None)), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_17(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "XXotlpXX", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_18(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "OTLP", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_19(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "XXotlpXX")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_20(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "OTLP")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_21(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out = parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_22(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out -= parse_text(to_jsonl([t]), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_23(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(None, "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_24(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), None, "jsonl")
    return out


def x_roundtrip__mutmut_25(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", None)
    return out


def x_roundtrip__mutmut_26(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text("jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_27(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl")
    return out


def x_roundtrip__mutmut_28(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", )
    return out


def x_roundtrip__mutmut_29(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl(None), "jsonl", "jsonl")
    return out


def x_roundtrip__mutmut_30(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "XXjsonlXX", "jsonl")
    return out


def x_roundtrip__mutmut_31(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "JSONL", "jsonl")
    return out


def x_roundtrip__mutmut_32(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "XXjsonlXX")
    return out


def x_roundtrip__mutmut_33(traces: list[Trace]) -> list[Trace]:
    out = []
    for i, t in enumerate(traces):
        if i % 2 == 0:
            out += parse_text(json.dumps(to_otlp([t])), "otlp", "otlp")
        else:
            out += parse_text(to_jsonl([t]), "jsonl", "JSONL")
    return out

mutants_x_roundtrip__mutmut['_mutmut_orig'] = x_roundtrip__mutmut_orig # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_1'] = x_roundtrip__mutmut_1 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_2'] = x_roundtrip__mutmut_2 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_3'] = x_roundtrip__mutmut_3 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_4'] = x_roundtrip__mutmut_4 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_5'] = x_roundtrip__mutmut_5 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_6'] = x_roundtrip__mutmut_6 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_7'] = x_roundtrip__mutmut_7 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_8'] = x_roundtrip__mutmut_8 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_9'] = x_roundtrip__mutmut_9 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_10'] = x_roundtrip__mutmut_10 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_11'] = x_roundtrip__mutmut_11 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_12'] = x_roundtrip__mutmut_12 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_13'] = x_roundtrip__mutmut_13 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_14'] = x_roundtrip__mutmut_14 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_15'] = x_roundtrip__mutmut_15 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_16'] = x_roundtrip__mutmut_16 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_17'] = x_roundtrip__mutmut_17 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_18'] = x_roundtrip__mutmut_18 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_19'] = x_roundtrip__mutmut_19 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_20'] = x_roundtrip__mutmut_20 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_21'] = x_roundtrip__mutmut_21 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_22'] = x_roundtrip__mutmut_22 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_23'] = x_roundtrip__mutmut_23 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_24'] = x_roundtrip__mutmut_24 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_25'] = x_roundtrip__mutmut_25 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_26'] = x_roundtrip__mutmut_26 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_27'] = x_roundtrip__mutmut_27 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_28'] = x_roundtrip__mutmut_28 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_29'] = x_roundtrip__mutmut_29 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_30'] = x_roundtrip__mutmut_30 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_31'] = x_roundtrip__mutmut_31 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_32'] = x_roundtrip__mutmut_32 # type: ignore # mutmut generated
mutants_x_roundtrip__mutmut['x_roundtrip__mutmut_33'] = x_roundtrip__mutmut_33 # type: ignore # mutmut generated
mutants_x_counts__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_counts__mutmut)
def counts(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_orig(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_1(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = None
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_2(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only or k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_3(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k == only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_4(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            break
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_5(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = None
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_6(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 1
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_7(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = None
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_8(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(None), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_9(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(None, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_10(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, None)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_11(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_12(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, )), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_13(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] != k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_14(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp = hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_15(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp -= hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_16(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit or lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_17(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp = hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_18(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp -= hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_19(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit or not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_20(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_21(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ = lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_22(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ -= lab and not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_23(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab or not hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_24(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and hit
        out[k] = {"tp": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_25(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = None
    return out


def x_counts__mutmut_26(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"XXtpXX": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_27(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"TP": tp, "fp": fp, "fn": fn_}
    return out


def x_counts__mutmut_28(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "XXfpXX": fp, "fn": fn_}
    return out


def x_counts__mutmut_29(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "FP": fp, "fn": fn_}
    return out


def x_counts__mutmut_30(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "XXfnXX": fn_}
    return out


def x_counts__mutmut_31(
    traces: list[Trace], truth: dict[str, Any], th: dict[str, Any], only: str | None = None
) -> dict[str, Any]:
    out = {}
    for k, fn in DETECTORS.items():
        if only and k != only:
            continue
        tp = fp = fn_ = 0
        for t in traces:
            hit, lab = bool(fn(t, th)), truth[t.trace_id] == k
            tp += hit and lab
            fp += hit and not lab
            fn_ += lab and not hit
        out[k] = {"tp": tp, "fp": fp, "FN": fn_}
    return out

mutants_x_counts__mutmut['_mutmut_orig'] = x_counts__mutmut_orig # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_1'] = x_counts__mutmut_1 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_2'] = x_counts__mutmut_2 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_3'] = x_counts__mutmut_3 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_4'] = x_counts__mutmut_4 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_5'] = x_counts__mutmut_5 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_6'] = x_counts__mutmut_6 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_7'] = x_counts__mutmut_7 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_8'] = x_counts__mutmut_8 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_9'] = x_counts__mutmut_9 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_10'] = x_counts__mutmut_10 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_11'] = x_counts__mutmut_11 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_12'] = x_counts__mutmut_12 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_13'] = x_counts__mutmut_13 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_14'] = x_counts__mutmut_14 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_15'] = x_counts__mutmut_15 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_16'] = x_counts__mutmut_16 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_17'] = x_counts__mutmut_17 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_18'] = x_counts__mutmut_18 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_19'] = x_counts__mutmut_19 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_20'] = x_counts__mutmut_20 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_21'] = x_counts__mutmut_21 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_22'] = x_counts__mutmut_22 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_23'] = x_counts__mutmut_23 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_24'] = x_counts__mutmut_24 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_25'] = x_counts__mutmut_25 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_26'] = x_counts__mutmut_26 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_27'] = x_counts__mutmut_27 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_28'] = x_counts__mutmut_28 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_29'] = x_counts__mutmut_29 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_30'] = x_counts__mutmut_30 # type: ignore # mutmut generated
mutants_x_counts__mutmut['x_counts__mutmut_31'] = x_counts__mutmut_31 # type: ignore # mutmut generated
mutants_x_f1__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_f1__mutmut)
def f1(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_orig(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_1(c: dict[str, Any]) -> float:
    d = None
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_2(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] - c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_3(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] - c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_4(c: dict[str, Any]) -> float:
    d = 2 / c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_5(c: dict[str, Any]) -> float:
    d = 3 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_6(c: dict[str, Any]) -> float:
    d = 2 * c["XXtpXX"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_7(c: dict[str, Any]) -> float:
    d = 2 * c["TP"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_8(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["XXfpXX"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_9(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["FP"] + c["fn"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_10(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["XXfnXX"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_11(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["FN"]
    return 2 * c["tp"] / d if d else 0.0


def x_f1__mutmut_12(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if (d) and False else 0.0


def x_f1__mutmut_13(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if (d) or True else 0.0


def x_f1__mutmut_14(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] * d if d else 0.0


def x_f1__mutmut_15(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 / c["tp"] / d if d else 0.0


def x_f1__mutmut_16(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 3 * c["tp"] / d if d else 0.0


def x_f1__mutmut_17(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["XXtpXX"] / d if d else 0.0


def x_f1__mutmut_18(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["TP"] / d if d else 0.0


def x_f1__mutmut_19(c: dict[str, Any]) -> float:
    d = 2 * c["tp"] + c["fp"] + c["fn"]
    return 2 * c["tp"] / d if d else 1.0

mutants_x_f1__mutmut['_mutmut_orig'] = x_f1__mutmut_orig # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_1'] = x_f1__mutmut_1 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_2'] = x_f1__mutmut_2 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_3'] = x_f1__mutmut_3 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_4'] = x_f1__mutmut_4 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_5'] = x_f1__mutmut_5 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_6'] = x_f1__mutmut_6 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_7'] = x_f1__mutmut_7 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_8'] = x_f1__mutmut_8 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_9'] = x_f1__mutmut_9 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_10'] = x_f1__mutmut_10 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_11'] = x_f1__mutmut_11 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_12'] = x_f1__mutmut_12 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_13'] = x_f1__mutmut_13 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_14'] = x_f1__mutmut_14 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_15'] = x_f1__mutmut_15 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_16'] = x_f1__mutmut_16 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_17'] = x_f1__mutmut_17 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_18'] = x_f1__mutmut_18 # type: ignore # mutmut generated
mutants_x_f1__mutmut['x_f1__mutmut_19'] = x_f1__mutmut_19 # type: ignore # mutmut generated
mutants_x_tune__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_tune__mutmut)
def tune(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_orig(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_1(seed: int = TUNE_SEED, n_per_fault: int = 151, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_2(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 401) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_3(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = None
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_4(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(None, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_5(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, None, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_6(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, None)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_7(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_8(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_9(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, )
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_10(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = None
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_11(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(None)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_12(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = None
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_13(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = None
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_14(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(None)[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_15(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split("XX.XX")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_16(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[1]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_17(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = None
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_18(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = None
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_19(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(None, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_20(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(**{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_21(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, )
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_22(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append(None)
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_23(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(None, 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_24(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), None), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_25(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_26(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), ), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_27(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(None), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_28(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(None, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_29(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, None, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_30(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, None, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_31(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, None)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_32(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_33(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_34(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_35(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, )[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_36(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 7), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_37(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = None
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_38(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(None)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_39(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = None
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_40(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if (any(s == best and v == th[key] for s, v in scores)) and False
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_41(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if (any(s == best and v == th[key] for s, v in scores)) or True
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_42(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(None)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_43(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best or v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_44(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s != best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_45(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v != th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_46(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(None)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_47(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s != best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_48(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = None
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_49(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = None
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_50(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"XXvaluesXX": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_51(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"VALUES": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_52(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "XXf1XX": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_53(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "F1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_54(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "XXpickedXX": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_55(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "PICKED": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_56(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"XXtune_seedXX": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_57(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"TUNE_SEED": seed, "n_traces": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_58(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "XXn_tracesXX": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_59(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "N_TRACES": len(traces), "thresholds": th, "sweep": sweep}


def x_tune__mutmut_60(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "XXthresholdsXX": th, "sweep": sweep}


def x_tune__mutmut_61(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "THRESHOLDS": th, "sweep": sweep}


def x_tune__mutmut_62(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "XXsweepXX": sweep}


def x_tune__mutmut_63(seed: int = TUNE_SEED, n_per_fault: int = 150, n_clean: int = 400) -> dict[str, Any]:
    """Pick each threshold by F1 on its own failure type, one key at a time.
    A tie keeps the default."""
    traces, truth = generate(n_per_fault, n_clean, seed)
    th = dict(DEFAULTS)
    sweep = {}
    for key, values in GRID.items():
        kind = key.split(".")[0]
        scores = []
        for v in values:
            trial = dict(th, **{key: v})
            scores.append((round(f1(counts(traces, truth, trial, kind)[kind]), 6), v))
        best = max(s for s, _ in scores)
        pick = (
            th[key]
            if any(s == best and v == th[key] for s, v in scores)
            else next(v for s, v in scores if s == best)
        )
        th[key] = pick
        sweep[key] = {"values": values, "f1": [s for s, _ in scores], "picked": pick}
    return {"tune_seed": seed, "n_traces": len(traces), "thresholds": th, "SWEEP": sweep}

mutants_x_tune__mutmut['_mutmut_orig'] = x_tune__mutmut_orig # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_1'] = x_tune__mutmut_1 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_2'] = x_tune__mutmut_2 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_3'] = x_tune__mutmut_3 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_4'] = x_tune__mutmut_4 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_5'] = x_tune__mutmut_5 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_6'] = x_tune__mutmut_6 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_7'] = x_tune__mutmut_7 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_8'] = x_tune__mutmut_8 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_9'] = x_tune__mutmut_9 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_10'] = x_tune__mutmut_10 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_11'] = x_tune__mutmut_11 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_12'] = x_tune__mutmut_12 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_13'] = x_tune__mutmut_13 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_14'] = x_tune__mutmut_14 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_15'] = x_tune__mutmut_15 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_16'] = x_tune__mutmut_16 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_17'] = x_tune__mutmut_17 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_18'] = x_tune__mutmut_18 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_19'] = x_tune__mutmut_19 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_20'] = x_tune__mutmut_20 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_21'] = x_tune__mutmut_21 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_22'] = x_tune__mutmut_22 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_23'] = x_tune__mutmut_23 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_24'] = x_tune__mutmut_24 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_25'] = x_tune__mutmut_25 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_26'] = x_tune__mutmut_26 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_27'] = x_tune__mutmut_27 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_28'] = x_tune__mutmut_28 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_29'] = x_tune__mutmut_29 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_30'] = x_tune__mutmut_30 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_31'] = x_tune__mutmut_31 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_32'] = x_tune__mutmut_32 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_33'] = x_tune__mutmut_33 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_34'] = x_tune__mutmut_34 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_35'] = x_tune__mutmut_35 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_36'] = x_tune__mutmut_36 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_37'] = x_tune__mutmut_37 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_38'] = x_tune__mutmut_38 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_39'] = x_tune__mutmut_39 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_40'] = x_tune__mutmut_40 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_41'] = x_tune__mutmut_41 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_42'] = x_tune__mutmut_42 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_43'] = x_tune__mutmut_43 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_44'] = x_tune__mutmut_44 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_45'] = x_tune__mutmut_45 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_46'] = x_tune__mutmut_46 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_47'] = x_tune__mutmut_47 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_48'] = x_tune__mutmut_48 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_49'] = x_tune__mutmut_49 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_50'] = x_tune__mutmut_50 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_51'] = x_tune__mutmut_51 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_52'] = x_tune__mutmut_52 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_53'] = x_tune__mutmut_53 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_54'] = x_tune__mutmut_54 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_55'] = x_tune__mutmut_55 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_56'] = x_tune__mutmut_56 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_57'] = x_tune__mutmut_57 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_58'] = x_tune__mutmut_58 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_59'] = x_tune__mutmut_59 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_60'] = x_tune__mutmut_60 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_61'] = x_tune__mutmut_61 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_62'] = x_tune__mutmut_62 # type: ignore # mutmut generated
mutants_x_tune__mutmut['x_tune__mutmut_63'] = x_tune__mutmut_63 # type: ignore # mutmut generated
mutants_x__cpu__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cpu__mutmut)
def _cpu() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_orig() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_1() -> str:
    try:
        for line in Path(None).read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_2() -> str:
    try:
        for line in Path("XX/proc/cpuinfoXX").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_3() -> str:
    try:
        for line in Path("/PROC/CPUINFO").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_4() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith(None):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_5() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("XXmodel nameXX"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_6() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("MODEL NAME"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_7() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(None, 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_8() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", None)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_9() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_10() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", )[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_11() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.rsplit(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_12() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split("XX:XX", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_13() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 2)[1].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_14() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[2].strip()
    except OSError:
        pass
    return platform.processor() or "unknown"


def x__cpu__mutmut_15() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() and "unknown"


def x__cpu__mutmut_16() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "XXunknownXX"


def x__cpu__mutmut_17() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or "UNKNOWN"

mutants_x__cpu__mutmut['_mutmut_orig'] = x__cpu__mutmut_orig # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_1'] = x__cpu__mutmut_1 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_2'] = x__cpu__mutmut_2 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_3'] = x__cpu__mutmut_3 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_4'] = x__cpu__mutmut_4 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_5'] = x__cpu__mutmut_5 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_6'] = x__cpu__mutmut_6 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_7'] = x__cpu__mutmut_7 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_8'] = x__cpu__mutmut_8 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_9'] = x__cpu__mutmut_9 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_10'] = x__cpu__mutmut_10 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_11'] = x__cpu__mutmut_11 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_12'] = x__cpu__mutmut_12 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_13'] = x__cpu__mutmut_13 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_14'] = x__cpu__mutmut_14 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_15'] = x__cpu__mutmut_15 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_16'] = x__cpu__mutmut_16 # type: ignore # mutmut generated
mutants_x__cpu__mutmut['x__cpu__mutmut_17'] = x__cpu__mutmut_17 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run_bench__mutmut)
def run_bench(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_orig(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_1(
    seed: int, th: dict[str, Any], n_per_fault: int = 151, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_2(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 401, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_3(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = None
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_4(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed not in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_5(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(None)
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_6(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = None
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_7(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(None, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_8(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, None, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_9(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, None)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_10(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_11(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_12(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, )
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_13(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = None
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_14(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = None
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_15(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(None)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_16(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = None
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_17(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(None, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_18(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, None):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_19(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_20(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, ):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_21(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append(None)
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_22(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(None)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_23(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = None
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_24(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(None)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_25(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = None
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_26(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() + t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_27(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = None
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_28(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(None, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_29(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, None, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_30(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, None)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_31(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_32(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_33(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, )
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_34(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = None
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_35(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = None
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_36(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = None
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_37(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "XXprecisionXX": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_38(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "PRECISION": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_39(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(None, x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_40(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], None),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_41(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_42(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], ),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_43(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["XXtpXX"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_44(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["TP"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_45(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] - x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_46(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["XXtpXX"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_47(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["TP"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_48(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["XXfpXX"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_49(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["FP"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_50(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "XXrecallXX": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_51(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "RECALL": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_52(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(None, x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_53(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], None),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_54(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_55(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], ),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_56(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["XXtpXX"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_57(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["TP"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_58(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] - x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_59(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["XXtpXX"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_60(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["TP"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_61(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["XXfnXX"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_62(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["FN"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_63(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = None
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_64(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is not None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_65(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = None
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_66(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_67(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = None
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_68(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(None)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_69(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(None) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_70(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] != cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_71(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = None
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_72(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(None)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_73(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "XXmetaXX": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_74(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "META": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_75(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "XXtoolXX": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_76(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "TOOL": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_77(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "XXdateXX": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_78(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "DATE": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_79(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "XXseedXX": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_80(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "SEED": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_81(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "XXtune_seedXX": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_82(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "TUNE_SEED": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_83(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "XXmodelXX": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_84(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "MODEL": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_85(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "XXnone (rule detectors, synthetic traces)XX",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_86(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "NONE (RULE DETECTORS, SYNTHETIC TRACES)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_87(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "XXtracesXX": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_88(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "TRACES": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_89(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "XXfault_tracesXX": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_90(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "FAULT_TRACES": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_91(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "XXclean_tracesXX": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_92(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "CLEAN_TRACES": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_93(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "XXfault_mixXX": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_94(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "FAULT_MIX": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_95(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(None),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_96(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(None)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_97(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "XXthresholdsXX": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_98(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "THRESHOLDS": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_99(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "XXsecondsXX": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_100(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "SECONDS": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_101(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(None, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_102(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, None),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_103(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_104(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, ),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_105(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 3),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_106(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "XXcpuXX": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_107(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "CPU": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_108(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "XXcores_usedXX": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_109(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "CORES_USED": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_110(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 2,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_111(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "XXcpus_allowedXX": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_112(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "CPUS_ALLOWED": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_113(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if (hasattr(os, "sched_getaffinity")) and False else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_114(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if (hasattr(os, "sched_getaffinity")) or True else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_115(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(None, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_116(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, None) else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_117(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr("sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_118(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, ) else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_119(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "XXsched_getaffinityXX") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_120(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "SCHED_GETAFFINITY") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_121(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "XXpythonXX": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_122(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "PYTHON": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_123(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "XXcost_usdXX": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_124(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "COST_USD": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_125(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 1.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_126(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "XXby_typeXX": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_127(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "BY_TYPE": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_128(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "XXclean_flaggedXX": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_129(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "CLEAN_FLAGGED": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_130(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(None, len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_131(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), None),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_132(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_133(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), ),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_134(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(None), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_135(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id not in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_136(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "XXfaulty_flaggedXX": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_137(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "FAULTY_FLAGGED": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_138(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(None, len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_139(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), None),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_140(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_141(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), ),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_142(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(None), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_143(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id not in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_144(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "XXclustersXX": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_145(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "CLUSTERS": {"count": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_146(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"XXcountXX": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_147(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"COUNT": len(clusters), "findings": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_148(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "XXfindingsXX": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_149(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "FINDINGS": members, "purity": rate(match, members)},
    }


def x_run_bench__mutmut_150(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "XXpurityXX": rate(match, members)},
    }


def x_run_bench__mutmut_151(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "PURITY": rate(match, members)},
    }


def x_run_bench__mutmut_152(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(None, members)},
    }


def x_run_bench__mutmut_153(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, None)},
    }


def x_run_bench__mutmut_154(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(members)},
    }


def x_run_bench__mutmut_155(
    seed: int, th: dict[str, Any], n_per_fault: int = 150, n_clean: int = 400, tune_seed: int = TUNE_SEED
) -> dict[str, Any]:
    shipped = tuned_on_seed()
    if seed in (tune_seed, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    traces, truth = generate(n_per_fault, n_clean, seed)
    t0 = time.perf_counter()
    traces = roundtrip(traces)
    pairs, flagged = [], set()
    for t in traces:
        for f in scan(t, th):
            pairs.append((t, f))
            flagged.add(t.trace_id)
    clusters = cluster(pairs)
    secs = time.perf_counter() - t0
    c = counts(traces, truth, th)
    by_type = {}
    for k in FAULTS:
        x = c[k]
        by_type[k] = {
            **x,
            "precision": rate(x["tp"], x["tp"] + x["fp"]),
            "recall": rate(x["tp"], x["tp"] + x["fn"]),
        }
    clean = [t for t in traces if truth[t.trace_id] is None]
    faulty = [t for t in traces if truth[t.trace_id] is not None]
    # Purity: for each cluster, the share of its traces whose planted fault matches the
    # cluster's detector type. Weighted by cluster size.
    match = sum(sum(truth[i] == cl.type for i in cl.trace_ids) for cl in clusters)
    members = sum(cl.size for cl in clusters)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "tune_seed": tune_seed,
            "model": "none (rule detectors, synthetic traces)",
            "traces": len(traces),
            "fault_traces": len(faulty),
            "clean_traces": len(clean),
            "fault_mix": dict(Counter(v for v in truth.values() if v)),
            "thresholds": th,
            "seconds": round(secs, 2),
            "cpu": _cpu(),
            "cores_used": 1,
            "cpus_allowed": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None,
            "python": platform.python_version(),
            "cost_usd": 0.0,
        },
        "by_type": by_type,
        "clean_flagged": rate(sum(t.trace_id in flagged for t in clean), len(clean)),
        "faulty_flagged": rate(sum(t.trace_id in flagged for t in faulty), len(faulty)),
        "clusters": {"count": len(clusters), "findings": members, "purity": rate(match, )},
    }

mutants_x_run_bench__mutmut['_mutmut_orig'] = x_run_bench__mutmut_orig # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_1'] = x_run_bench__mutmut_1 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_2'] = x_run_bench__mutmut_2 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_3'] = x_run_bench__mutmut_3 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_4'] = x_run_bench__mutmut_4 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_5'] = x_run_bench__mutmut_5 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_6'] = x_run_bench__mutmut_6 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_7'] = x_run_bench__mutmut_7 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_8'] = x_run_bench__mutmut_8 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_9'] = x_run_bench__mutmut_9 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_10'] = x_run_bench__mutmut_10 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_11'] = x_run_bench__mutmut_11 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_12'] = x_run_bench__mutmut_12 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_13'] = x_run_bench__mutmut_13 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_14'] = x_run_bench__mutmut_14 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_15'] = x_run_bench__mutmut_15 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_16'] = x_run_bench__mutmut_16 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_17'] = x_run_bench__mutmut_17 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_18'] = x_run_bench__mutmut_18 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_19'] = x_run_bench__mutmut_19 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_20'] = x_run_bench__mutmut_20 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_21'] = x_run_bench__mutmut_21 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_22'] = x_run_bench__mutmut_22 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_23'] = x_run_bench__mutmut_23 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_24'] = x_run_bench__mutmut_24 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_25'] = x_run_bench__mutmut_25 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_26'] = x_run_bench__mutmut_26 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_27'] = x_run_bench__mutmut_27 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_28'] = x_run_bench__mutmut_28 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_29'] = x_run_bench__mutmut_29 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_30'] = x_run_bench__mutmut_30 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_31'] = x_run_bench__mutmut_31 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_32'] = x_run_bench__mutmut_32 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_33'] = x_run_bench__mutmut_33 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_34'] = x_run_bench__mutmut_34 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_35'] = x_run_bench__mutmut_35 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_36'] = x_run_bench__mutmut_36 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_37'] = x_run_bench__mutmut_37 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_38'] = x_run_bench__mutmut_38 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_39'] = x_run_bench__mutmut_39 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_40'] = x_run_bench__mutmut_40 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_41'] = x_run_bench__mutmut_41 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_42'] = x_run_bench__mutmut_42 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_43'] = x_run_bench__mutmut_43 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_44'] = x_run_bench__mutmut_44 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_45'] = x_run_bench__mutmut_45 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_46'] = x_run_bench__mutmut_46 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_47'] = x_run_bench__mutmut_47 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_48'] = x_run_bench__mutmut_48 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_49'] = x_run_bench__mutmut_49 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_50'] = x_run_bench__mutmut_50 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_51'] = x_run_bench__mutmut_51 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_52'] = x_run_bench__mutmut_52 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_53'] = x_run_bench__mutmut_53 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_54'] = x_run_bench__mutmut_54 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_55'] = x_run_bench__mutmut_55 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_56'] = x_run_bench__mutmut_56 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_57'] = x_run_bench__mutmut_57 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_58'] = x_run_bench__mutmut_58 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_59'] = x_run_bench__mutmut_59 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_60'] = x_run_bench__mutmut_60 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_61'] = x_run_bench__mutmut_61 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_62'] = x_run_bench__mutmut_62 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_63'] = x_run_bench__mutmut_63 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_64'] = x_run_bench__mutmut_64 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_65'] = x_run_bench__mutmut_65 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_66'] = x_run_bench__mutmut_66 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_67'] = x_run_bench__mutmut_67 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_68'] = x_run_bench__mutmut_68 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_69'] = x_run_bench__mutmut_69 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_70'] = x_run_bench__mutmut_70 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_71'] = x_run_bench__mutmut_71 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_72'] = x_run_bench__mutmut_72 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_73'] = x_run_bench__mutmut_73 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_74'] = x_run_bench__mutmut_74 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_75'] = x_run_bench__mutmut_75 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_76'] = x_run_bench__mutmut_76 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_77'] = x_run_bench__mutmut_77 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_78'] = x_run_bench__mutmut_78 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_79'] = x_run_bench__mutmut_79 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_80'] = x_run_bench__mutmut_80 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_81'] = x_run_bench__mutmut_81 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_82'] = x_run_bench__mutmut_82 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_83'] = x_run_bench__mutmut_83 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_84'] = x_run_bench__mutmut_84 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_85'] = x_run_bench__mutmut_85 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_86'] = x_run_bench__mutmut_86 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_87'] = x_run_bench__mutmut_87 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_88'] = x_run_bench__mutmut_88 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_89'] = x_run_bench__mutmut_89 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_90'] = x_run_bench__mutmut_90 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_91'] = x_run_bench__mutmut_91 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_92'] = x_run_bench__mutmut_92 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_93'] = x_run_bench__mutmut_93 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_94'] = x_run_bench__mutmut_94 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_95'] = x_run_bench__mutmut_95 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_96'] = x_run_bench__mutmut_96 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_97'] = x_run_bench__mutmut_97 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_98'] = x_run_bench__mutmut_98 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_99'] = x_run_bench__mutmut_99 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_100'] = x_run_bench__mutmut_100 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_101'] = x_run_bench__mutmut_101 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_102'] = x_run_bench__mutmut_102 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_103'] = x_run_bench__mutmut_103 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_104'] = x_run_bench__mutmut_104 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_105'] = x_run_bench__mutmut_105 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_106'] = x_run_bench__mutmut_106 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_107'] = x_run_bench__mutmut_107 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_108'] = x_run_bench__mutmut_108 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_109'] = x_run_bench__mutmut_109 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_110'] = x_run_bench__mutmut_110 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_111'] = x_run_bench__mutmut_111 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_112'] = x_run_bench__mutmut_112 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_113'] = x_run_bench__mutmut_113 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_114'] = x_run_bench__mutmut_114 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_115'] = x_run_bench__mutmut_115 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_116'] = x_run_bench__mutmut_116 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_117'] = x_run_bench__mutmut_117 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_118'] = x_run_bench__mutmut_118 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_119'] = x_run_bench__mutmut_119 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_120'] = x_run_bench__mutmut_120 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_121'] = x_run_bench__mutmut_121 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_122'] = x_run_bench__mutmut_122 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_123'] = x_run_bench__mutmut_123 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_124'] = x_run_bench__mutmut_124 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_125'] = x_run_bench__mutmut_125 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_126'] = x_run_bench__mutmut_126 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_127'] = x_run_bench__mutmut_127 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_128'] = x_run_bench__mutmut_128 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_129'] = x_run_bench__mutmut_129 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_130'] = x_run_bench__mutmut_130 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_131'] = x_run_bench__mutmut_131 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_132'] = x_run_bench__mutmut_132 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_133'] = x_run_bench__mutmut_133 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_134'] = x_run_bench__mutmut_134 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_135'] = x_run_bench__mutmut_135 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_136'] = x_run_bench__mutmut_136 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_137'] = x_run_bench__mutmut_137 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_138'] = x_run_bench__mutmut_138 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_139'] = x_run_bench__mutmut_139 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_140'] = x_run_bench__mutmut_140 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_141'] = x_run_bench__mutmut_141 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_142'] = x_run_bench__mutmut_142 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_143'] = x_run_bench__mutmut_143 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_144'] = x_run_bench__mutmut_144 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_145'] = x_run_bench__mutmut_145 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_146'] = x_run_bench__mutmut_146 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_147'] = x_run_bench__mutmut_147 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_148'] = x_run_bench__mutmut_148 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_149'] = x_run_bench__mutmut_149 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_150'] = x_run_bench__mutmut_150 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_151'] = x_run_bench__mutmut_151 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_152'] = x_run_bench__mutmut_152 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_153'] = x_run_bench__mutmut_153 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_154'] = x_run_bench__mutmut_154 # type: ignore # mutmut generated
mutants_x_run_bench__mutmut['x_run_bench__mutmut_155'] = x_run_bench__mutmut_155 # type: ignore # mutmut generated
mutants_x_write_json__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_write_json__mutmut)
def write_json(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_orig(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_1(path: str | Path, data: dict[str, Any]) -> None:
    p = None
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_2(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(None)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_3(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=None, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_4(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=None)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_5(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_6(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, )
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_7(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=False, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_8(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=False)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_9(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(None)


def x_write_json__mutmut_10(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) - "\n")


def x_write_json__mutmut_11(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(None, indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_12(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=None, sort_keys=True) + "\n")


def x_write_json__mutmut_13(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=None) + "\n")


def x_write_json__mutmut_14(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(indent=2, sort_keys=True) + "\n")


def x_write_json__mutmut_15(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, sort_keys=True) + "\n")


def x_write_json__mutmut_16(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, ) + "\n")


def x_write_json__mutmut_17(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=3, sort_keys=True) + "\n")


def x_write_json__mutmut_18(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def x_write_json__mutmut_19(path: str | Path, data: dict[str, Any]) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "XX\nXX")

mutants_x_write_json__mutmut['_mutmut_orig'] = x_write_json__mutmut_orig # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_1'] = x_write_json__mutmut_1 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_2'] = x_write_json__mutmut_2 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_3'] = x_write_json__mutmut_3 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_4'] = x_write_json__mutmut_4 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_5'] = x_write_json__mutmut_5 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_6'] = x_write_json__mutmut_6 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_7'] = x_write_json__mutmut_7 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_8'] = x_write_json__mutmut_8 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_9'] = x_write_json__mutmut_9 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_10'] = x_write_json__mutmut_10 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_11'] = x_write_json__mutmut_11 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_12'] = x_write_json__mutmut_12 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_13'] = x_write_json__mutmut_13 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_14'] = x_write_json__mutmut_14 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_15'] = x_write_json__mutmut_15 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_16'] = x_write_json__mutmut_16 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_17'] = x_write_json__mutmut_17 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_18'] = x_write_json__mutmut_18 # type: ignore # mutmut generated
mutants_x_write_json__mutmut['x_write_json__mutmut_19'] = x_write_json__mutmut_19 # type: ignore # mutmut generated


SPAN_TYPES = ("tool_error_loop", "repeated_calls", "wrong_tool", "timeout", "unknown_tool")
mutants_x_run_extras__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run_extras__mutmut)
def run_extras(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_orig(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_1(seed: int, th: dict[str, Any], n_per_fault: int = 151, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_2(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 61) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_3(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = None
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_4(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed not in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_5(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(None)
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_6(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = None
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_7(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = None
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_8(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(None, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_9(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, None, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_10(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, None, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_11(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, None)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_12(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_13(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_14(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_15(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, )
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_16(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 1, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_17(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = None
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_18(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = None
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_19(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] != k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_20(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = None
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_21(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](None, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_22(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, None)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_23(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_24(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, )]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_25(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = None
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_26(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(None, len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_27(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), None)
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_28(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_29(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), )
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_30(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k not in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_31(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = None
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_32(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(None)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_33(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(None) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_34(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id not in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_35(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](None, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_36(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, None)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_37(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_38(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, )) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_39(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = None
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_40(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"XXfiresXX": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_41(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"FIRES": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_42(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(None, len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_43(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), None), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_44(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_45(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), ), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_46(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "XXpointedXX": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_47(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "POINTED": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_48(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(None, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_49(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, None)}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_50(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_51(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, )}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_52(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = None
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_53(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(None, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_54(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, None)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_55(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_56(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, )
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_57(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = None
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_58(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a != b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_59(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                break
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_60(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = None
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_61(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(None) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_62(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) != {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_63(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = None
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_64(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(None, len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_65(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), None)
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_66(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_67(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), )
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_68(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(None), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_69(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(None) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_70(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](None, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_71(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, None)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_72(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_73(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, )) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_74(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "XXmetaXX": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_75(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "META": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_76(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "XXtoolXX": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_77(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "TOOL": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_78(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "XXdateXX": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_79(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "DATE": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_80(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "XXseedXX": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_81(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "SEED": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_82(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "XXmodelXX": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_83(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "MODEL": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_84(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "XXnone (rule detectors, synthetic traces)XX",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_85(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "NONE (RULE DETECTORS, SYNTHETIC TRACES)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_86(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "XXsingle_tracesXX": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_87(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "SINGLE_TRACES": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_88(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "XXmulti_tracesXX": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_89(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "MULTI_TRACES": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_90(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "XXper_pairXX": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_91(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "PER_PAIR": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_92(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "XXthresholdsXX": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_93(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "THRESHOLDS": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_94(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "XXspan_levelXX": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_95(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "SPAN_LEVEL": span_level,
        "interference": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_96(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "XXinterferenceXX": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_97(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "INTERFERENCE": {"alone": alone, "with": with_},
    }


def x_run_extras__mutmut_98(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"XXaloneXX": alone, "with": with_},
    }


def x_run_extras__mutmut_99(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"ALONE": alone, "with": with_},
    }


def x_run_extras__mutmut_100(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "XXwithXX": with_},
    }


def x_run_extras__mutmut_101(seed: int, th: dict[str, Any], n_per_fault: int = 150, n_per_pair: int = 60) -> dict[str, Any]:
    """Span-level pointing accuracy and the two-fault interference table, on a held-out seed.

    Pointing accuracy: among single-fault traces where the detector fires, the share whose
    finding points at a span the generator added for that fault. Interference: recall of each
    detector on traces that carry two planted faults, next to its recall when alone.
    """
    shipped = tuned_on_seed()
    if seed in (TUNE_SEED, shipped):
        raise ValueError(f"seed {seed} was used for tuning, pick another bench seed")
    span_truth: dict[str, list[str]] = {}
    traces, truth = generate(n_per_fault, 0, seed, span_truth)
    span_level, alone = {}, {}
    for k in FAULTS:
        mine = [t for t in traces if truth[t.trace_id] == k]
        hit = [t for t in mine if DETECTORS[k](t, th)]
        alone[k] = rate(len(hit), len(mine))
        if k in SPAN_TYPES:
            ok = sum(any(f.span_id in span_truth[t.trace_id] for f in DETECTORS[k](t, th)) for t in hit)
            span_level[k] = {"fires": rate(len(hit), len(mine)), "pointed": rate(ok, len(hit))}
    multi, mtruth = generate_multi(n_per_pair, seed)
    with_: dict[str, dict[str, Any]] = {k: {} for k in FAULTS}
    for a in FAULTS:
        for b in FAULTS:
            if a == b:
                continue
            both = [t for t in multi if set(mtruth[t.trace_id]) == {a, b}]
            with_[a][b] = rate(sum(bool(DETECTORS[a](t, th)) for t in both), len(both))
    return {
        "meta": {
            "tool": f"tracefault {__version__}",
            "date": dt.date.today().isoformat(),
            "seed": seed,
            "model": "none (rule detectors, synthetic traces)",
            "single_traces": len(traces),
            "multi_traces": len(multi),
            "per_pair": n_per_pair,
            "thresholds": th,
        },
        "span_level": span_level,
        "interference": {"alone": alone, "WITH": with_},
    }

mutants_x_run_extras__mutmut['_mutmut_orig'] = x_run_extras__mutmut_orig # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_1'] = x_run_extras__mutmut_1 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_2'] = x_run_extras__mutmut_2 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_3'] = x_run_extras__mutmut_3 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_4'] = x_run_extras__mutmut_4 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_5'] = x_run_extras__mutmut_5 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_6'] = x_run_extras__mutmut_6 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_7'] = x_run_extras__mutmut_7 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_8'] = x_run_extras__mutmut_8 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_9'] = x_run_extras__mutmut_9 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_10'] = x_run_extras__mutmut_10 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_11'] = x_run_extras__mutmut_11 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_12'] = x_run_extras__mutmut_12 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_13'] = x_run_extras__mutmut_13 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_14'] = x_run_extras__mutmut_14 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_15'] = x_run_extras__mutmut_15 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_16'] = x_run_extras__mutmut_16 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_17'] = x_run_extras__mutmut_17 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_18'] = x_run_extras__mutmut_18 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_19'] = x_run_extras__mutmut_19 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_20'] = x_run_extras__mutmut_20 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_21'] = x_run_extras__mutmut_21 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_22'] = x_run_extras__mutmut_22 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_23'] = x_run_extras__mutmut_23 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_24'] = x_run_extras__mutmut_24 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_25'] = x_run_extras__mutmut_25 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_26'] = x_run_extras__mutmut_26 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_27'] = x_run_extras__mutmut_27 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_28'] = x_run_extras__mutmut_28 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_29'] = x_run_extras__mutmut_29 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_30'] = x_run_extras__mutmut_30 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_31'] = x_run_extras__mutmut_31 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_32'] = x_run_extras__mutmut_32 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_33'] = x_run_extras__mutmut_33 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_34'] = x_run_extras__mutmut_34 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_35'] = x_run_extras__mutmut_35 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_36'] = x_run_extras__mutmut_36 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_37'] = x_run_extras__mutmut_37 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_38'] = x_run_extras__mutmut_38 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_39'] = x_run_extras__mutmut_39 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_40'] = x_run_extras__mutmut_40 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_41'] = x_run_extras__mutmut_41 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_42'] = x_run_extras__mutmut_42 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_43'] = x_run_extras__mutmut_43 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_44'] = x_run_extras__mutmut_44 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_45'] = x_run_extras__mutmut_45 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_46'] = x_run_extras__mutmut_46 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_47'] = x_run_extras__mutmut_47 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_48'] = x_run_extras__mutmut_48 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_49'] = x_run_extras__mutmut_49 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_50'] = x_run_extras__mutmut_50 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_51'] = x_run_extras__mutmut_51 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_52'] = x_run_extras__mutmut_52 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_53'] = x_run_extras__mutmut_53 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_54'] = x_run_extras__mutmut_54 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_55'] = x_run_extras__mutmut_55 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_56'] = x_run_extras__mutmut_56 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_57'] = x_run_extras__mutmut_57 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_58'] = x_run_extras__mutmut_58 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_59'] = x_run_extras__mutmut_59 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_60'] = x_run_extras__mutmut_60 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_61'] = x_run_extras__mutmut_61 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_62'] = x_run_extras__mutmut_62 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_63'] = x_run_extras__mutmut_63 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_64'] = x_run_extras__mutmut_64 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_65'] = x_run_extras__mutmut_65 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_66'] = x_run_extras__mutmut_66 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_67'] = x_run_extras__mutmut_67 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_68'] = x_run_extras__mutmut_68 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_69'] = x_run_extras__mutmut_69 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_70'] = x_run_extras__mutmut_70 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_71'] = x_run_extras__mutmut_71 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_72'] = x_run_extras__mutmut_72 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_73'] = x_run_extras__mutmut_73 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_74'] = x_run_extras__mutmut_74 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_75'] = x_run_extras__mutmut_75 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_76'] = x_run_extras__mutmut_76 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_77'] = x_run_extras__mutmut_77 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_78'] = x_run_extras__mutmut_78 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_79'] = x_run_extras__mutmut_79 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_80'] = x_run_extras__mutmut_80 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_81'] = x_run_extras__mutmut_81 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_82'] = x_run_extras__mutmut_82 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_83'] = x_run_extras__mutmut_83 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_84'] = x_run_extras__mutmut_84 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_85'] = x_run_extras__mutmut_85 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_86'] = x_run_extras__mutmut_86 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_87'] = x_run_extras__mutmut_87 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_88'] = x_run_extras__mutmut_88 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_89'] = x_run_extras__mutmut_89 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_90'] = x_run_extras__mutmut_90 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_91'] = x_run_extras__mutmut_91 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_92'] = x_run_extras__mutmut_92 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_93'] = x_run_extras__mutmut_93 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_94'] = x_run_extras__mutmut_94 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_95'] = x_run_extras__mutmut_95 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_96'] = x_run_extras__mutmut_96 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_97'] = x_run_extras__mutmut_97 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_98'] = x_run_extras__mutmut_98 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_99'] = x_run_extras__mutmut_99 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_100'] = x_run_extras__mutmut_100 # type: ignore # mutmut generated
mutants_x_run_extras__mutmut['x_run_extras__mutmut_101'] = x_run_extras__mutmut_101 # type: ignore # mutmut generated

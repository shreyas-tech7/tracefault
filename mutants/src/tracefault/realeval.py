"""Score the detectors against human-style labels, and measure how well two labelers agree.

A case is one labeled run: `{"id", "trace_id", "source", "labels": [failure types]}`.
Labels come from labelers who never saw detector output. A detector is scored on a case
as "fires or not" against "label has this type or not". No label means a clean run.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .bench import rate
from .convert import InputError
from .detect import DETECTORS, Finding
from .model import Trace

TYPES = tuple(DETECTORS)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_kappa_binary__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_kappa_binary__mutmut)
def kappa_binary(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_orig(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_1(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = None
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_2(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 and n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_3(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n != 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_4(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 1 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_5(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n == len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_6(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError(None)
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_7(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("XXneed two equal, non-empty listsXX")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_8(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("NEED TWO EQUAL, NON-EMPTY LISTS")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_9(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = None
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_10(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) * n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_11(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(None) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_12(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x != y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_13(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(None, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_14(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, None, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_15(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=None)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_16(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_17(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_18(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, )) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_19(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=False)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_20(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = None
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_21(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) * n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_22(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(None) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_23(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) * n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_24(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(None) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_25(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = None
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_26(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb - (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_27(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa / pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_28(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) / (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_29(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 + pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_30(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (2 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_31(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 + pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_32(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (2 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_33(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe != 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_34(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 2:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_35(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if (po == 1) and False else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_36(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if (po == 1) or True else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_37(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 2.0 if po == 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_38(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po != 1 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_39(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 2 else 0.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_40(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 1.0
    return (po - pe) / (1 - pe)


def x_kappa_binary__mutmut_41(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) * (1 - pe)


def x_kappa_binary__mutmut_42(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po + pe) / (1 - pe)


def x_kappa_binary__mutmut_43(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (1 + pe)


def x_kappa_binary__mutmut_44(a: list[bool], b: list[bool]) -> float:
    """Cohen's kappa for two raters and a yes/no label."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("need two equal, non-empty lists")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    if pe == 1:
        return 1.0 if po == 1 else 0.0
    return (po - pe) / (2 - pe)

mutants_x_kappa_binary__mutmut['_mutmut_orig'] = x_kappa_binary__mutmut_orig # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_1'] = x_kappa_binary__mutmut_1 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_2'] = x_kappa_binary__mutmut_2 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_3'] = x_kappa_binary__mutmut_3 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_4'] = x_kappa_binary__mutmut_4 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_5'] = x_kappa_binary__mutmut_5 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_6'] = x_kappa_binary__mutmut_6 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_7'] = x_kappa_binary__mutmut_7 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_8'] = x_kappa_binary__mutmut_8 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_9'] = x_kappa_binary__mutmut_9 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_10'] = x_kappa_binary__mutmut_10 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_11'] = x_kappa_binary__mutmut_11 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_12'] = x_kappa_binary__mutmut_12 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_13'] = x_kappa_binary__mutmut_13 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_14'] = x_kappa_binary__mutmut_14 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_15'] = x_kappa_binary__mutmut_15 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_16'] = x_kappa_binary__mutmut_16 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_17'] = x_kappa_binary__mutmut_17 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_18'] = x_kappa_binary__mutmut_18 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_19'] = x_kappa_binary__mutmut_19 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_20'] = x_kappa_binary__mutmut_20 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_21'] = x_kappa_binary__mutmut_21 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_22'] = x_kappa_binary__mutmut_22 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_23'] = x_kappa_binary__mutmut_23 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_24'] = x_kappa_binary__mutmut_24 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_25'] = x_kappa_binary__mutmut_25 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_26'] = x_kappa_binary__mutmut_26 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_27'] = x_kappa_binary__mutmut_27 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_28'] = x_kappa_binary__mutmut_28 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_29'] = x_kappa_binary__mutmut_29 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_30'] = x_kappa_binary__mutmut_30 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_31'] = x_kappa_binary__mutmut_31 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_32'] = x_kappa_binary__mutmut_32 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_33'] = x_kappa_binary__mutmut_33 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_34'] = x_kappa_binary__mutmut_34 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_35'] = x_kappa_binary__mutmut_35 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_36'] = x_kappa_binary__mutmut_36 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_37'] = x_kappa_binary__mutmut_37 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_38'] = x_kappa_binary__mutmut_38 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_39'] = x_kappa_binary__mutmut_39 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_40'] = x_kappa_binary__mutmut_40 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_41'] = x_kappa_binary__mutmut_41 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_42'] = x_kappa_binary__mutmut_42 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_43'] = x_kappa_binary__mutmut_43 # type: ignore # mutmut generated
mutants_x_kappa_binary__mutmut['x_kappa_binary__mutmut_44'] = x_kappa_binary__mutmut_44 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_kappa_table__mutmut)
def kappa_table(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_orig(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_1(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = None
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_2(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = None
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_3(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k not in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_4(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k not in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_5(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = None
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_6(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"XXkappaXX": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_7(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"KAPPA": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_8(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(None, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_9(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, None), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_10(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_11(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, ), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_12(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "XXnXX": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_13(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "N": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_14(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "XXa_yesXX": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_15(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "A_YES": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_16(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(None), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_17(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "XXb_yesXX": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_18(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "B_YES": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_19(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(None)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_20(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = None
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_21(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(None) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_22(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(None) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_23(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = None
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_24(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["XXanyXX"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_25(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["ANY"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_26(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "XXkappaXX": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_27(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "KAPPA": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_28(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(None, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_29(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, None),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_30(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_31(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, ),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_32(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "XXnXX": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_33(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "N": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_34(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "XXagreeXX": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_35(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "AGREE": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_36(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) * len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_37(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(None) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_38(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p != q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_39(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(None, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_40(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, None, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_41(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=None)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_42(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_43(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_44(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, )) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_45(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=False)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_46(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = None
    return out


def x_kappa_table__mutmut_47(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["XXexactXX"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_48(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["EXACT"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_49(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"XXagreeXX": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_50(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"AGREE": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_51(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) * len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_52(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(None) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_53(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x != y for x, y in zip(la, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_54(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(None, lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_55(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, None, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_56(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=None)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_57(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(lb, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_58(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, strict=True)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_59(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, )) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_60(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=False)) / len(la), "n": len(la)}
    return out


def x_kappa_table__mutmut_61(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "XXnXX": len(la)}
    return out


def x_kappa_table__mutmut_62(la: list[set[str]], lb: list[set[str]]) -> dict[str, dict[str, Any]]:
    """Per-type kappa, plus `any` (is there any failure) and `exact` (same label set)."""
    out: dict[str, dict[str, Any]] = {}
    for k in TYPES:
        a, b = [k in x for x in la], [k in y for y in lb]
        out[k] = {"kappa": kappa_binary(a, b), "n": len(la), "a_yes": sum(a), "b_yes": sum(b)}
    a, b = [bool(x) for x in la], [bool(y) for y in lb]
    out["any"] = {
        "kappa": kappa_binary(a, b),
        "n": len(la),
        "agree": sum(p == q for p, q in zip(a, b, strict=True)) / len(la),
    }
    out["exact"] = {"agree": sum(x == y for x, y in zip(la, lb, strict=True)) / len(la), "N": len(la)}
    return out

mutants_x_kappa_table__mutmut['_mutmut_orig'] = x_kappa_table__mutmut_orig # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_1'] = x_kappa_table__mutmut_1 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_2'] = x_kappa_table__mutmut_2 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_3'] = x_kappa_table__mutmut_3 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_4'] = x_kappa_table__mutmut_4 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_5'] = x_kappa_table__mutmut_5 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_6'] = x_kappa_table__mutmut_6 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_7'] = x_kappa_table__mutmut_7 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_8'] = x_kappa_table__mutmut_8 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_9'] = x_kappa_table__mutmut_9 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_10'] = x_kappa_table__mutmut_10 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_11'] = x_kappa_table__mutmut_11 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_12'] = x_kappa_table__mutmut_12 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_13'] = x_kappa_table__mutmut_13 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_14'] = x_kappa_table__mutmut_14 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_15'] = x_kappa_table__mutmut_15 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_16'] = x_kappa_table__mutmut_16 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_17'] = x_kappa_table__mutmut_17 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_18'] = x_kappa_table__mutmut_18 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_19'] = x_kappa_table__mutmut_19 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_20'] = x_kappa_table__mutmut_20 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_21'] = x_kappa_table__mutmut_21 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_22'] = x_kappa_table__mutmut_22 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_23'] = x_kappa_table__mutmut_23 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_24'] = x_kappa_table__mutmut_24 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_25'] = x_kappa_table__mutmut_25 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_26'] = x_kappa_table__mutmut_26 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_27'] = x_kappa_table__mutmut_27 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_28'] = x_kappa_table__mutmut_28 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_29'] = x_kappa_table__mutmut_29 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_30'] = x_kappa_table__mutmut_30 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_31'] = x_kappa_table__mutmut_31 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_32'] = x_kappa_table__mutmut_32 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_33'] = x_kappa_table__mutmut_33 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_34'] = x_kappa_table__mutmut_34 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_35'] = x_kappa_table__mutmut_35 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_36'] = x_kappa_table__mutmut_36 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_37'] = x_kappa_table__mutmut_37 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_38'] = x_kappa_table__mutmut_38 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_39'] = x_kappa_table__mutmut_39 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_40'] = x_kappa_table__mutmut_40 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_41'] = x_kappa_table__mutmut_41 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_42'] = x_kappa_table__mutmut_42 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_43'] = x_kappa_table__mutmut_43 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_44'] = x_kappa_table__mutmut_44 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_45'] = x_kappa_table__mutmut_45 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_46'] = x_kappa_table__mutmut_46 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_47'] = x_kappa_table__mutmut_47 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_48'] = x_kappa_table__mutmut_48 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_49'] = x_kappa_table__mutmut_49 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_50'] = x_kappa_table__mutmut_50 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_51'] = x_kappa_table__mutmut_51 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_52'] = x_kappa_table__mutmut_52 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_53'] = x_kappa_table__mutmut_53 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_54'] = x_kappa_table__mutmut_54 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_55'] = x_kappa_table__mutmut_55 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_56'] = x_kappa_table__mutmut_56 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_57'] = x_kappa_table__mutmut_57 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_58'] = x_kappa_table__mutmut_58 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_59'] = x_kappa_table__mutmut_59 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_60'] = x_kappa_table__mutmut_60 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_61'] = x_kappa_table__mutmut_61 # type: ignore # mutmut generated
mutants_x_kappa_table__mutmut['x_kappa_table__mutmut_62'] = x_kappa_table__mutmut_62 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_load_cases__mutmut)
def load_cases(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_orig(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_1(path: str | Path) -> list[dict[str, Any]]:
    cases = None
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_2(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(None, 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_3(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), None):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_4(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_5(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), ):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_6(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(None).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_7(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 2):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_8(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_9(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                break
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_10(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = None
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_11(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(None)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_12(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = None
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_13(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) + set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_14(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(None) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_15(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["XXlabelsXX"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_16(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["LABELS"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_17(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(None)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_18(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(None)
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_19(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(None)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_20(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("XXidXX", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_21(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("ID", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_22(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "XXtrace_idXX", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_23(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "TRACE_ID", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_24(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "XXsourceXX"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_25(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "SOURCE"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_26(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_27(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(None)
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_28(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(None)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(f"{path}: {e}") from e
    return cases


def x_load_cases__mutmut_29(path: str | Path) -> list[dict[str, Any]]:
    cases = []
    try:
        for i, line in enumerate(Path(path).read_text().splitlines(), 1):
            if not line.strip():
                continue
            c = json.loads(line)
            bad = set(c["labels"]) - set(TYPES)
            if bad:
                raise InputError(f"{path}:{i}: unknown label {sorted(bad)}")
            for k in ("id", "trace_id", "source"):
                if not isinstance(c.get(k), str):
                    raise InputError(f"{path}:{i}: missing {k}")
            cases.append(c)
    except (OSError, ValueError, KeyError, TypeError) as e:
        if isinstance(e, InputError):
            raise
        raise InputError(None) from e
    return cases

mutants_x_load_cases__mutmut['_mutmut_orig'] = x_load_cases__mutmut_orig # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_1'] = x_load_cases__mutmut_1 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_2'] = x_load_cases__mutmut_2 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_3'] = x_load_cases__mutmut_3 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_4'] = x_load_cases__mutmut_4 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_5'] = x_load_cases__mutmut_5 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_6'] = x_load_cases__mutmut_6 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_7'] = x_load_cases__mutmut_7 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_8'] = x_load_cases__mutmut_8 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_9'] = x_load_cases__mutmut_9 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_10'] = x_load_cases__mutmut_10 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_11'] = x_load_cases__mutmut_11 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_12'] = x_load_cases__mutmut_12 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_13'] = x_load_cases__mutmut_13 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_14'] = x_load_cases__mutmut_14 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_15'] = x_load_cases__mutmut_15 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_16'] = x_load_cases__mutmut_16 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_17'] = x_load_cases__mutmut_17 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_18'] = x_load_cases__mutmut_18 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_19'] = x_load_cases__mutmut_19 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_20'] = x_load_cases__mutmut_20 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_21'] = x_load_cases__mutmut_21 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_22'] = x_load_cases__mutmut_22 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_23'] = x_load_cases__mutmut_23 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_24'] = x_load_cases__mutmut_24 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_25'] = x_load_cases__mutmut_25 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_26'] = x_load_cases__mutmut_26 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_27'] = x_load_cases__mutmut_27 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_28'] = x_load_cases__mutmut_28 # type: ignore # mutmut generated
mutants_x_load_cases__mutmut['x_load_cases__mutmut_29'] = x_load_cases__mutmut_29 # type: ignore # mutmut generated
mutants_x__fires__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__fires__mutmut)
def _fires(t: Trace, th: dict[str, Any]) -> dict[str, list[Finding]]:
    return {k: fn(t, th) for k, fn in DETECTORS.items()}


def x__fires__mutmut_orig(t: Trace, th: dict[str, Any]) -> dict[str, list[Finding]]:
    return {k: fn(t, th) for k, fn in DETECTORS.items()}


def x__fires__mutmut_1(t: Trace, th: dict[str, Any]) -> dict[str, list[Finding]]:
    return {k: fn(None, th) for k, fn in DETECTORS.items()}


def x__fires__mutmut_2(t: Trace, th: dict[str, Any]) -> dict[str, list[Finding]]:
    return {k: fn(t, None) for k, fn in DETECTORS.items()}


def x__fires__mutmut_3(t: Trace, th: dict[str, Any]) -> dict[str, list[Finding]]:
    return {k: fn(th) for k, fn in DETECTORS.items()}


def x__fires__mutmut_4(t: Trace, th: dict[str, Any]) -> dict[str, list[Finding]]:
    return {k: fn(t, ) for k, fn in DETECTORS.items()}

mutants_x__fires__mutmut['_mutmut_orig'] = x__fires__mutmut_orig # type: ignore # mutmut generated
mutants_x__fires__mutmut['x__fires__mutmut_1'] = x__fires__mutmut_1 # type: ignore # mutmut generated
mutants_x__fires__mutmut['x__fires__mutmut_2'] = x__fires__mutmut_2 # type: ignore # mutmut generated
mutants_x__fires__mutmut['x__fires__mutmut_3'] = x__fires__mutmut_3 # type: ignore # mutmut generated
mutants_x__fires__mutmut['x__fires__mutmut_4'] = x__fires__mutmut_4 # type: ignore # mutmut generated
mutants_x_score__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_score__mutmut)
def score(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_orig(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_1(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = None
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_2(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None and c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_3(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is not None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_4(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(None)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_5(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["XXsourceXX"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_6(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["SOURCE"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_7(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = None
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_8(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = None
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_9(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["XXidXX"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_10(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["ID"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_11(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(None, th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_12(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], None) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_13(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_14(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], ) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_15(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["XXtrace_idXX"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_16(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["TRACE_ID"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_17(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = None
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_18(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 1
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_19(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = None
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_20(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = None
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_21(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(None), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_22(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["XXidXX"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_23(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["ID"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_24(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k not in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_25(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["XXlabelsXX"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_26(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["LABELS"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_27(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp = hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_28(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp -= hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_29(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit or lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_30(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp = hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_31(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp -= hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_32(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit or not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_33(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_34(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn = lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_35(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn -= lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_36(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab or not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_37(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_38(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn = (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_39(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn -= (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_40(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) or (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_41(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_42(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_43(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit or not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_44(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_45(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(None)
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_46(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["XXidXX"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_47(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["ID"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_48(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab or not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_49(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_50(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(None)
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_51(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["XXidXX"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_52(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["ID"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_53(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = None  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_54(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "XXfp_idsXX": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_55(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "FP_IDS": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_56(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "XXfn_idsXX": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_57(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "FN_IDS": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_58(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "XXtpXX": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_59(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "TP": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_60(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "XXfpXX": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_61(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "FP": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_62(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "XXfnXX": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_63(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "FN": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_64(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "XXtnXX": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_65(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "TN": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_66(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "XXpositivesXX": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_67(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "POSITIVES": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_68(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp - fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_69(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "XXprecisionXX": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_70(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "PRECISION": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_71(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(None, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_72(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, None),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_73(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_74(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, ),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_75(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp - fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_76(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "XXrecallXX": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_77(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "RECALL": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_78(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(None, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_79(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, None),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_80(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_81(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, ),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_82(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp - fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_83(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = None
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_84(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_85(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["XXlabelsXX"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_86(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["LABELS"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_87(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = None
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_88(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(None)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_89(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(None) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_90(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["XXidXX"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_91(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["ID"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_92(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = None
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_93(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["XXlabelsXX"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_94(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["LABELS"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_95(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "XXnXX": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_96(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "N": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_97(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "XXsourceXX": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_98(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "SOURCE": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_99(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "XXby_typeXX": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_100(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "BY_TYPE": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_101(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "XXclean_flaggedXX": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_102(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "CLEAN_FLAGGED": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_103(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(None, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_104(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, None),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_105(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_106(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, ),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_107(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "XXfaulty_flaggedXX": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_108(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "FAULTY_FLAGGED": rate(sum(any(fired[c["id"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_109(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(None, len(bad)),
    }


def x_score__mutmut_110(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), None),
    }


def x_score__mutmut_111(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(len(bad)),
    }


def x_score__mutmut_112(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["id"]].values()) for c in bad), ),
    }


def x_score__mutmut_113(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(None), len(bad)),
    }


def x_score__mutmut_114(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(None) for c in bad), len(bad)),
    }


def x_score__mutmut_115(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["XXidXX"]].values()) for c in bad), len(bad)),
    }


def x_score__mutmut_116(
    traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any], source: str | None = None
) -> dict[str, Any]:
    """Confusion counts, precision and recall with Wilson intervals, per detector.

    `source` keeps only cases whose source starts with it (for example `record` or `public`).
    """
    use = [c for c in cases if source is None or c["source"].startswith(source)]
    by_type = {}
    fired = {c["id"]: _fires(traces[c["trace_id"]], th) for c in use}
    for k in TYPES:
        tp = fp = fn = tn = 0
        fp_ids, fn_ids = [], []
        for c in use:
            hit, lab = bool(fired[c["id"]][k]), k in c["labels"]
            tp += hit and lab
            fp += hit and not lab
            fn += lab and not hit
            tn += (not hit) and (not lab)
            if hit and not lab:
                fp_ids.append(c["id"])
            if lab and not hit:
                fn_ids.append(c["id"])
        by_type[k] = {
            "fp_ids": fp_ids,
            "fn_ids": fn_ids,
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "positives": tp + fn,
            "precision": rate(tp, tp + fp),
            "recall": rate(tp, tp + fn),
        }  # fmt: skip
    clean = [c for c in use if not c["labels"]]
    flagged_clean = sum(any(fired[c["id"]].values()) for c in clean)
    bad = [c for c in use if c["labels"]]
    return {
        "n": len(use),
        "source": source,
        "by_type": by_type,
        "clean_flagged": rate(flagged_clean, len(clean)),
        "faulty_flagged": rate(sum(any(fired[c["ID"]].values()) for c in bad), len(bad)),
    }

mutants_x_score__mutmut['_mutmut_orig'] = x_score__mutmut_orig # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_1'] = x_score__mutmut_1 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_2'] = x_score__mutmut_2 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_3'] = x_score__mutmut_3 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_4'] = x_score__mutmut_4 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_5'] = x_score__mutmut_5 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_6'] = x_score__mutmut_6 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_7'] = x_score__mutmut_7 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_8'] = x_score__mutmut_8 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_9'] = x_score__mutmut_9 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_10'] = x_score__mutmut_10 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_11'] = x_score__mutmut_11 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_12'] = x_score__mutmut_12 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_13'] = x_score__mutmut_13 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_14'] = x_score__mutmut_14 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_15'] = x_score__mutmut_15 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_16'] = x_score__mutmut_16 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_17'] = x_score__mutmut_17 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_18'] = x_score__mutmut_18 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_19'] = x_score__mutmut_19 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_20'] = x_score__mutmut_20 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_21'] = x_score__mutmut_21 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_22'] = x_score__mutmut_22 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_23'] = x_score__mutmut_23 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_24'] = x_score__mutmut_24 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_25'] = x_score__mutmut_25 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_26'] = x_score__mutmut_26 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_27'] = x_score__mutmut_27 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_28'] = x_score__mutmut_28 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_29'] = x_score__mutmut_29 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_30'] = x_score__mutmut_30 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_31'] = x_score__mutmut_31 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_32'] = x_score__mutmut_32 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_33'] = x_score__mutmut_33 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_34'] = x_score__mutmut_34 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_35'] = x_score__mutmut_35 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_36'] = x_score__mutmut_36 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_37'] = x_score__mutmut_37 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_38'] = x_score__mutmut_38 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_39'] = x_score__mutmut_39 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_40'] = x_score__mutmut_40 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_41'] = x_score__mutmut_41 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_42'] = x_score__mutmut_42 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_43'] = x_score__mutmut_43 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_44'] = x_score__mutmut_44 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_45'] = x_score__mutmut_45 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_46'] = x_score__mutmut_46 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_47'] = x_score__mutmut_47 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_48'] = x_score__mutmut_48 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_49'] = x_score__mutmut_49 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_50'] = x_score__mutmut_50 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_51'] = x_score__mutmut_51 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_52'] = x_score__mutmut_52 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_53'] = x_score__mutmut_53 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_54'] = x_score__mutmut_54 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_55'] = x_score__mutmut_55 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_56'] = x_score__mutmut_56 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_57'] = x_score__mutmut_57 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_58'] = x_score__mutmut_58 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_59'] = x_score__mutmut_59 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_60'] = x_score__mutmut_60 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_61'] = x_score__mutmut_61 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_62'] = x_score__mutmut_62 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_63'] = x_score__mutmut_63 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_64'] = x_score__mutmut_64 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_65'] = x_score__mutmut_65 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_66'] = x_score__mutmut_66 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_67'] = x_score__mutmut_67 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_68'] = x_score__mutmut_68 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_69'] = x_score__mutmut_69 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_70'] = x_score__mutmut_70 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_71'] = x_score__mutmut_71 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_72'] = x_score__mutmut_72 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_73'] = x_score__mutmut_73 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_74'] = x_score__mutmut_74 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_75'] = x_score__mutmut_75 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_76'] = x_score__mutmut_76 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_77'] = x_score__mutmut_77 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_78'] = x_score__mutmut_78 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_79'] = x_score__mutmut_79 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_80'] = x_score__mutmut_80 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_81'] = x_score__mutmut_81 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_82'] = x_score__mutmut_82 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_83'] = x_score__mutmut_83 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_84'] = x_score__mutmut_84 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_85'] = x_score__mutmut_85 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_86'] = x_score__mutmut_86 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_87'] = x_score__mutmut_87 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_88'] = x_score__mutmut_88 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_89'] = x_score__mutmut_89 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_90'] = x_score__mutmut_90 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_91'] = x_score__mutmut_91 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_92'] = x_score__mutmut_92 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_93'] = x_score__mutmut_93 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_94'] = x_score__mutmut_94 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_95'] = x_score__mutmut_95 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_96'] = x_score__mutmut_96 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_97'] = x_score__mutmut_97 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_98'] = x_score__mutmut_98 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_99'] = x_score__mutmut_99 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_100'] = x_score__mutmut_100 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_101'] = x_score__mutmut_101 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_102'] = x_score__mutmut_102 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_103'] = x_score__mutmut_103 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_104'] = x_score__mutmut_104 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_105'] = x_score__mutmut_105 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_106'] = x_score__mutmut_106 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_107'] = x_score__mutmut_107 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_108'] = x_score__mutmut_108 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_109'] = x_score__mutmut_109 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_110'] = x_score__mutmut_110 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_111'] = x_score__mutmut_111 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_112'] = x_score__mutmut_112 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_113'] = x_score__mutmut_113 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_114'] = x_score__mutmut_114 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_115'] = x_score__mutmut_115 # type: ignore # mutmut generated
mutants_x_score__mutmut['x_score__mutmut_116'] = x_score__mutmut_116 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_outside_check__mutmut)
def outside_check(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_orig(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_1(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = None
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_2(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(None)]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_3(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(None, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_4(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, None) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_5(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_6(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, ) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_7(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = None
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_8(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = None

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_9(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_10(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"XXresolvedXX": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_11(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"RESOLVED": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_12(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(None, len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_13(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), None)}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_14(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_15(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), )}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_16(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(None), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_17(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(None) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_18(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get(None)) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_19(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("XXtracefault.resolvedXX")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_20(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("TRACEFAULT.RESOLVED")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_21(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = None
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_22(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith(None)
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_23(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(None).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_24(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get(None, "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_25(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", None)).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_26(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_27(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", )).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_28(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("XXtracefault.exit_statusXX", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_29(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("TRACEFAULT.EXIT_STATUS", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_30(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "XXXX")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_31(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("XXexit_contextXX")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_32(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("EXIT_CONTEXT")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_33(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "XXnXX": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_34(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "N": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_35(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "XXflaggedXX": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_36(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "FLAGGED": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_37(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(None),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_38(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "XXunflaggedXX": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_39(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "UNFLAGGED": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_40(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(None),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_41(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "XXexit_contextXX": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_42(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "EXIT_CONTEXT": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_43(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "XXrunsXX": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_44(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "RUNS": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_45(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "XXdetector_firedXX": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_46(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "DETECTOR_FIRED": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_47(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(None),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_48(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(None) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_49(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](None, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_50(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, None)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_51(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_52(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, )) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_53(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["XXcontext_overflowXX"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_54(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["CONTEXT_OVERFLOW"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_55(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "XXby_type_resolvedXX": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_56(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "BY_TYPE_RESOLVED": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_57(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res(None)
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_58(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](None, th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_59(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, None)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_60(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](th)])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_61(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, )])
            for k in TYPES
            if any(DETECTORS[k](t, th) for t in traces)
        },
    }


def x_outside_check__mutmut_62(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(None)
        },
    }


def x_outside_check__mutmut_63(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](None, th) for t in traces)
        },
    }


def x_outside_check__mutmut_64(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, None) for t in traces)
        },
    }


def x_outside_check__mutmut_65(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](th) for t in traces)
        },
    }


def x_outside_check__mutmut_66(traces: list[Trace], th: dict[str, Any]) -> dict[str, Any]:
    """Compare detector output with two facts the dataset itself reports for each public run.

    1. `resolved`: did the run's patch pass the dataset's own tests. Among runs we flag and runs we
       do not, how many resolved? A useful detector flags runs that fail more often.
    2. `exit_status` of `exit_context`: the agent harness says the run ended because the context
       was full. How many of those does `context_overflow` fire on?
    Neither fact comes from this repo or from labelers.
    """
    flagged = [t for t in traces if any(fn(t, th) for fn in DETECTORS.values())]
    ids = {t.trace_id for t in flagged}
    rest = [t for t in traces if t.trace_id not in ids]

    def res(ts: list[Trace]) -> dict[str, Any]:
        return {"resolved": rate(sum(bool(t.root.attrs.get("tracefault.resolved")) for t in ts), len(ts))}

    ctx = [
        t for t in traces if str(t.root.attrs.get("tracefault.exit_status", "")).startswith("exit_context")
    ]
    return {
        "n": len(traces),
        "flagged": res(flagged),
        "unflagged": res(rest),
        "exit_context": {
            "runs": len(ctx),
            "detector_fired": sum(bool(DETECTORS["context_overflow"](t, th)) for t in ctx),
        },
        "by_type_resolved": {
            k: res([t for t in traces if DETECTORS[k](t, th)])
            for k in TYPES
            if any(DETECTORS[k](t, ) for t in traces)
        },
    }

mutants_x_outside_check__mutmut['_mutmut_orig'] = x_outside_check__mutmut_orig # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_1'] = x_outside_check__mutmut_1 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_2'] = x_outside_check__mutmut_2 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_3'] = x_outside_check__mutmut_3 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_4'] = x_outside_check__mutmut_4 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_5'] = x_outside_check__mutmut_5 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_6'] = x_outside_check__mutmut_6 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_7'] = x_outside_check__mutmut_7 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_8'] = x_outside_check__mutmut_8 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_9'] = x_outside_check__mutmut_9 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_10'] = x_outside_check__mutmut_10 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_11'] = x_outside_check__mutmut_11 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_12'] = x_outside_check__mutmut_12 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_13'] = x_outside_check__mutmut_13 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_14'] = x_outside_check__mutmut_14 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_15'] = x_outside_check__mutmut_15 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_16'] = x_outside_check__mutmut_16 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_17'] = x_outside_check__mutmut_17 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_18'] = x_outside_check__mutmut_18 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_19'] = x_outside_check__mutmut_19 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_20'] = x_outside_check__mutmut_20 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_21'] = x_outside_check__mutmut_21 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_22'] = x_outside_check__mutmut_22 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_23'] = x_outside_check__mutmut_23 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_24'] = x_outside_check__mutmut_24 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_25'] = x_outside_check__mutmut_25 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_26'] = x_outside_check__mutmut_26 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_27'] = x_outside_check__mutmut_27 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_28'] = x_outside_check__mutmut_28 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_29'] = x_outside_check__mutmut_29 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_30'] = x_outside_check__mutmut_30 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_31'] = x_outside_check__mutmut_31 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_32'] = x_outside_check__mutmut_32 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_33'] = x_outside_check__mutmut_33 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_34'] = x_outside_check__mutmut_34 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_35'] = x_outside_check__mutmut_35 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_36'] = x_outside_check__mutmut_36 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_37'] = x_outside_check__mutmut_37 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_38'] = x_outside_check__mutmut_38 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_39'] = x_outside_check__mutmut_39 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_40'] = x_outside_check__mutmut_40 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_41'] = x_outside_check__mutmut_41 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_42'] = x_outside_check__mutmut_42 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_43'] = x_outside_check__mutmut_43 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_44'] = x_outside_check__mutmut_44 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_45'] = x_outside_check__mutmut_45 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_46'] = x_outside_check__mutmut_46 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_47'] = x_outside_check__mutmut_47 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_48'] = x_outside_check__mutmut_48 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_49'] = x_outside_check__mutmut_49 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_50'] = x_outside_check__mutmut_50 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_51'] = x_outside_check__mutmut_51 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_52'] = x_outside_check__mutmut_52 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_53'] = x_outside_check__mutmut_53 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_54'] = x_outside_check__mutmut_54 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_55'] = x_outside_check__mutmut_55 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_56'] = x_outside_check__mutmut_56 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_57'] = x_outside_check__mutmut_57 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_58'] = x_outside_check__mutmut_58 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_59'] = x_outside_check__mutmut_59 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_60'] = x_outside_check__mutmut_60 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_61'] = x_outside_check__mutmut_61 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_62'] = x_outside_check__mutmut_62 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_63'] = x_outside_check__mutmut_63 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_64'] = x_outside_check__mutmut_64 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_65'] = x_outside_check__mutmut_65 # type: ignore # mutmut generated
mutants_x_outside_check__mutmut['x_outside_check__mutmut_66'] = x_outside_check__mutmut_66 # type: ignore # mutmut generated

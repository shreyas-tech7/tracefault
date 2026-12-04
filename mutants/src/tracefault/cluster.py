"""Group findings by a signature: normalized error text plus the n-gram of tool calls
that led to the failing span."""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass

from .detect import Finding
from .model import Trace

N = 3
_QUOTED = re.compile(r"'[^']*'|\"[^\"]*\"")
_HEX = re.compile(r"\b(?=[0-9a-f]*\d)[0-9a-f]{6,}\b")
_NUM = re.compile(r"\d+(?:\.\d+)?")
_SPACE = re.compile(r"\s+")
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_normalize__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_normalize__mutmut)
def normalize(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_orig(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_1(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = None
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_2(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.upper()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_3(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = None
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_4(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub(None, s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_5(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", None)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_6(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub(s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_7(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", )
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_8(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("XXSXX", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_9(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("s", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_10(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = None
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_11(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub(None, s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_12(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", None)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_13(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub(s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_14(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", )
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_15(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("XXXXX", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_16(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("x", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_17(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = None
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_18(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub(None, s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_19(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", None)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_20(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub(s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_21(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", )
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_22(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("XXNXX", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_23(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("n", s)
    return _SPACE.sub(" ", s).strip()[:120]


def x_normalize__mutmut_24(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(None, s).strip()[:120]


def x_normalize__mutmut_25(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", None).strip()[:120]


def x_normalize__mutmut_26(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(s).strip()[:120]


def x_normalize__mutmut_27(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", ).strip()[:120]


def x_normalize__mutmut_28(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub("XX XX", s).strip()[:120]


def x_normalize__mutmut_29(text: str) -> str:
    """Lowercase. Quoted values become S, hex ids X, numbers N. Spaces collapse."""
    s = text.lower()
    s = _QUOTED.sub("S", s)
    s = _HEX.sub("X", s)
    s = _NUM.sub("N", s)
    return _SPACE.sub(" ", s).strip()[:121]

mutants_x_normalize__mutmut['_mutmut_orig'] = x_normalize__mutmut_orig # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_1'] = x_normalize__mutmut_1 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_2'] = x_normalize__mutmut_2 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_3'] = x_normalize__mutmut_3 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_4'] = x_normalize__mutmut_4 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_5'] = x_normalize__mutmut_5 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_6'] = x_normalize__mutmut_6 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_7'] = x_normalize__mutmut_7 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_8'] = x_normalize__mutmut_8 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_9'] = x_normalize__mutmut_9 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_10'] = x_normalize__mutmut_10 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_11'] = x_normalize__mutmut_11 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_12'] = x_normalize__mutmut_12 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_13'] = x_normalize__mutmut_13 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_14'] = x_normalize__mutmut_14 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_15'] = x_normalize__mutmut_15 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_16'] = x_normalize__mutmut_16 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_17'] = x_normalize__mutmut_17 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_18'] = x_normalize__mutmut_18 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_19'] = x_normalize__mutmut_19 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_20'] = x_normalize__mutmut_20 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_21'] = x_normalize__mutmut_21 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_22'] = x_normalize__mutmut_22 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_23'] = x_normalize__mutmut_23 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_24'] = x_normalize__mutmut_24 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_25'] = x_normalize__mutmut_25 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_26'] = x_normalize__mutmut_26 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_27'] = x_normalize__mutmut_27 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_28'] = x_normalize__mutmut_28 # type: ignore # mutmut generated
mutants_x_normalize__mutmut['x_normalize__mutmut_29'] = x_normalize__mutmut_29 # type: ignore # mutmut generated
mutants_x_ngram__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_ngram__mutmut)
def ngram(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = []
    for s in t.tools():
        names.append(s.tool_name or s.name)
        if s.span_id == span_id:
            return tuple(names[-n:])
    return ()


def x_ngram__mutmut_orig(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = []
    for s in t.tools():
        names.append(s.tool_name or s.name)
        if s.span_id == span_id:
            return tuple(names[-n:])
    return ()


def x_ngram__mutmut_1(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = None
    for s in t.tools():
        names.append(s.tool_name or s.name)
        if s.span_id == span_id:
            return tuple(names[-n:])
    return ()


def x_ngram__mutmut_2(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = []
    for s in t.tools():
        names.append(None)
        if s.span_id == span_id:
            return tuple(names[-n:])
    return ()


def x_ngram__mutmut_3(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = []
    for s in t.tools():
        names.append(s.tool_name and s.name)
        if s.span_id == span_id:
            return tuple(names[-n:])
    return ()


def x_ngram__mutmut_4(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = []
    for s in t.tools():
        names.append(s.tool_name or s.name)
        if s.span_id != span_id:
            return tuple(names[-n:])
    return ()


def x_ngram__mutmut_5(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = []
    for s in t.tools():
        names.append(s.tool_name or s.name)
        if s.span_id == span_id:
            return tuple(None)
    return ()


def x_ngram__mutmut_6(t: Trace, span_id: str, n: int = N) -> tuple[str, ...]:
    """The last `n` tool names up to and including the failing span. Empty when the
    failing span is not a tool call (a budget or a handoff finding, for example)."""
    names = []
    for s in t.tools():
        names.append(s.tool_name or s.name)
        if s.span_id == span_id:
            return tuple(names[+n:])
    return ()

mutants_x_ngram__mutmut['_mutmut_orig'] = x_ngram__mutmut_orig # type: ignore # mutmut generated
mutants_x_ngram__mutmut['x_ngram__mutmut_1'] = x_ngram__mutmut_1 # type: ignore # mutmut generated
mutants_x_ngram__mutmut['x_ngram__mutmut_2'] = x_ngram__mutmut_2 # type: ignore # mutmut generated
mutants_x_ngram__mutmut['x_ngram__mutmut_3'] = x_ngram__mutmut_3 # type: ignore # mutmut generated
mutants_x_ngram__mutmut['x_ngram__mutmut_4'] = x_ngram__mutmut_4 # type: ignore # mutmut generated
mutants_x_ngram__mutmut['x_ngram__mutmut_5'] = x_ngram__mutmut_5 # type: ignore # mutmut generated
mutants_x_ngram__mutmut['x_ngram__mutmut_6'] = x_ngram__mutmut_6 # type: ignore # mutmut generated
mutants_x_signature__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_signature__mutmut)
def signature(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_orig(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_1(t: Trace, f: Finding) -> str:
    span = None
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_2(t: Trace, f: Finding) -> str:
    span = next(None, None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_3(t: Trace, f: Finding) -> str:
    span = next(None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_4(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), )
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_5(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id != f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_6(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = None
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_7(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if (span is not None and span.error) and False else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_8(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if (span is not None and span.error) or True else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_9(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None or span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_10(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_11(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(None)} | {' > '.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_12(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) and '-'}"


def x_signature__mutmut_13(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(None) or '-'}"


def x_signature__mutmut_14(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {'XX > XX'.join(ngram(t, f.span_id)) or '-'}"


def x_signature__mutmut_15(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(None, f.span_id)) or '-'}"


def x_signature__mutmut_16(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, None)) or '-'}"


def x_signature__mutmut_17(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(f.span_id)) or '-'}"


def x_signature__mutmut_18(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, )) or '-'}"


def x_signature__mutmut_19(t: Trace, f: Finding) -> str:
    span = next((s for s in t.spans if s.span_id == f.span_id), None)
    text = span.error if span is not None and span.error else f.message
    return f"{f.type} | {normalize(text)} | {' > '.join(ngram(t, f.span_id)) or 'XX-XX'}"

mutants_x_signature__mutmut['_mutmut_orig'] = x_signature__mutmut_orig # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_1'] = x_signature__mutmut_1 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_2'] = x_signature__mutmut_2 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_3'] = x_signature__mutmut_3 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_4'] = x_signature__mutmut_4 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_5'] = x_signature__mutmut_5 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_6'] = x_signature__mutmut_6 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_7'] = x_signature__mutmut_7 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_8'] = x_signature__mutmut_8 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_9'] = x_signature__mutmut_9 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_10'] = x_signature__mutmut_10 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_11'] = x_signature__mutmut_11 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_12'] = x_signature__mutmut_12 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_13'] = x_signature__mutmut_13 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_14'] = x_signature__mutmut_14 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_15'] = x_signature__mutmut_15 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_16'] = x_signature__mutmut_16 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_17'] = x_signature__mutmut_17 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_18'] = x_signature__mutmut_18 # type: ignore # mutmut generated
mutants_x_signature__mutmut['x_signature__mutmut_19'] = x_signature__mutmut_19 # type: ignore # mutmut generated


@dataclass
class Cluster:
    signature: str
    type: str
    trace_ids: list[str]

    @property
    def size(self) -> int:
        return len(self.trace_ids)
mutants_x_cluster__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_cluster__mutmut)
def cluster(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_orig(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_1(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = None
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_2(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(None)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_3(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = None
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_4(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = None
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_5(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(None, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_6(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, None)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_7(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_8(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, )
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_9(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(None)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_10(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = None
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_11(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = None
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_12(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(None, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_13(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, None, ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_14(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], None) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_15(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_16(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_17(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ) for sig, ids in groups.items()]
    out.sort(key=lambda c: (-c.size, c.signature))
    return out


def x_cluster__mutmut_18(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=None)
    return out


def x_cluster__mutmut_19(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: None)
    return out


def x_cluster__mutmut_20(pairs: list[tuple[Trace, Finding]]) -> list[Cluster]:
    groups: dict[str, list[str]] = defaultdict(list)
    types: dict[str, str] = {}
    for t, f in pairs:
        sig = signature(t, f)
        groups[sig].append(t.trace_id)
        types[sig] = f.type
    out = [Cluster(sig, types[sig], ids) for sig, ids in groups.items()]
    out.sort(key=lambda c: (+c.size, c.signature))
    return out

mutants_x_cluster__mutmut['_mutmut_orig'] = x_cluster__mutmut_orig # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_1'] = x_cluster__mutmut_1 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_2'] = x_cluster__mutmut_2 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_3'] = x_cluster__mutmut_3 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_4'] = x_cluster__mutmut_4 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_5'] = x_cluster__mutmut_5 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_6'] = x_cluster__mutmut_6 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_7'] = x_cluster__mutmut_7 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_8'] = x_cluster__mutmut_8 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_9'] = x_cluster__mutmut_9 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_10'] = x_cluster__mutmut_10 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_11'] = x_cluster__mutmut_11 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_12'] = x_cluster__mutmut_12 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_13'] = x_cluster__mutmut_13 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_14'] = x_cluster__mutmut_14 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_15'] = x_cluster__mutmut_15 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_16'] = x_cluster__mutmut_16 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_17'] = x_cluster__mutmut_17 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_18'] = x_cluster__mutmut_18 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_19'] = x_cluster__mutmut_19 # type: ignore # mutmut generated
mutants_x_cluster__mutmut['x_cluster__mutmut_20'] = x_cluster__mutmut_20 # type: ignore # mutmut generated

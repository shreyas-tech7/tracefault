"""Per trace metrics: tokens, cost, latency, critical path and retries."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .model import TOOL, Span, Trace
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass
class TraceMetrics:
    trace_id: str
    spans: int
    errors: int
    input_tokens: int
    output_tokens: int
    cost_usd: float | None
    latency_s: float
    critical_path: list[str]
    critical_path_s: float
    retries: int
mutants_x_critical_path__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_critical_path__mutmut)
def critical_path(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_orig(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_1(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = None
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_2(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(None)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_3(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(None, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_4(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, None).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_5(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault([]).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_6(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, ).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_7(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = None
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_8(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = None
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_9(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = None
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_10(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = None
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_11(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id not in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_12(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            break
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_13(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(None)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_14(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(None)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_15(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = None
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_16(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = None
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_17(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(None, key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_18(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=None, reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_19(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=None):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_20(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_21(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_22(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), ):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_23(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(None, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_24(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, None), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_25(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get([]), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_26(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, ), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_27(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: None, reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_28(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=False):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_29(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen or kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_30(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_31(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end < cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_32(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor - 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_33(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1.000000001:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_34(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(None, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_35(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, None)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_36(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_37(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, )
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_38(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(1, kid)
                cursor = kid.start
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_39(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = None
        stack += reversed(picked)
    return out


def x_critical_path__mutmut_40(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack = reversed(picked)
    return out


def x_critical_path__mutmut_41(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack -= reversed(picked)
    return out


def x_critical_path__mutmut_42(t: Trace) -> list[Span]:
    """The chain of spans that set the trace's end time, in time order, root first.

    Walk back from a span's end: take the child that ended last, jump to its start, take
    the child that ended before that, and so on. Then do the same inside each child taken.
    Hostile traces can hold parent cycles or deep nesting, so this keeps a seen set and
    uses a stack instead of recursion.
    """
    kids: dict[str, list[Span]] = {}
    for s in t.spans:
        if s.parent_id:
            kids.setdefault(s.parent_id, []).append(s)
    out: list[Span] = []
    seen: set[str] = set()
    stack = [t.root]
    while stack:
        span = stack.pop()
        if span.span_id in seen:
            continue
        seen.add(span.span_id)
        out.append(span)
        picked: list[Span] = []
        cursor = span.end
        for kid in sorted(kids.get(span.span_id, []), key=lambda s: (s.end, s.start), reverse=True):
            if kid.span_id not in seen and kid.end <= cursor + 1e-9:
                picked.insert(0, kid)
                cursor = kid.start
        stack += reversed(None)
    return out

mutants_x_critical_path__mutmut['_mutmut_orig'] = x_critical_path__mutmut_orig # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_1'] = x_critical_path__mutmut_1 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_2'] = x_critical_path__mutmut_2 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_3'] = x_critical_path__mutmut_3 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_4'] = x_critical_path__mutmut_4 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_5'] = x_critical_path__mutmut_5 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_6'] = x_critical_path__mutmut_6 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_7'] = x_critical_path__mutmut_7 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_8'] = x_critical_path__mutmut_8 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_9'] = x_critical_path__mutmut_9 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_10'] = x_critical_path__mutmut_10 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_11'] = x_critical_path__mutmut_11 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_12'] = x_critical_path__mutmut_12 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_13'] = x_critical_path__mutmut_13 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_14'] = x_critical_path__mutmut_14 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_15'] = x_critical_path__mutmut_15 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_16'] = x_critical_path__mutmut_16 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_17'] = x_critical_path__mutmut_17 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_18'] = x_critical_path__mutmut_18 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_19'] = x_critical_path__mutmut_19 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_20'] = x_critical_path__mutmut_20 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_21'] = x_critical_path__mutmut_21 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_22'] = x_critical_path__mutmut_22 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_23'] = x_critical_path__mutmut_23 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_24'] = x_critical_path__mutmut_24 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_25'] = x_critical_path__mutmut_25 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_26'] = x_critical_path__mutmut_26 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_27'] = x_critical_path__mutmut_27 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_28'] = x_critical_path__mutmut_28 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_29'] = x_critical_path__mutmut_29 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_30'] = x_critical_path__mutmut_30 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_31'] = x_critical_path__mutmut_31 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_32'] = x_critical_path__mutmut_32 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_33'] = x_critical_path__mutmut_33 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_34'] = x_critical_path__mutmut_34 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_35'] = x_critical_path__mutmut_35 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_36'] = x_critical_path__mutmut_36 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_37'] = x_critical_path__mutmut_37 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_38'] = x_critical_path__mutmut_38 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_39'] = x_critical_path__mutmut_39 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_40'] = x_critical_path__mutmut_40 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_41'] = x_critical_path__mutmut_41 # type: ignore # mutmut generated
mutants_x_critical_path__mutmut['x_critical_path__mutmut_42'] = x_critical_path__mutmut_42 # type: ignore # mutmut generated
mutants_x__covered__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__covered__mutmut)
def _covered(t: Trace) -> float:
    """Seconds of the root covered by its critical children. The rest is the root's own time."""
    path = critical_path(t)
    return sum(s.duration for s in path if s.parent_id == t.root.span_id)


def x__covered__mutmut_orig(t: Trace) -> float:
    """Seconds of the root covered by its critical children. The rest is the root's own time."""
    path = critical_path(t)
    return sum(s.duration for s in path if s.parent_id == t.root.span_id)


def x__covered__mutmut_1(t: Trace) -> float:
    """Seconds of the root covered by its critical children. The rest is the root's own time."""
    path = None
    return sum(s.duration for s in path if s.parent_id == t.root.span_id)


def x__covered__mutmut_2(t: Trace) -> float:
    """Seconds of the root covered by its critical children. The rest is the root's own time."""
    path = critical_path(None)
    return sum(s.duration for s in path if s.parent_id == t.root.span_id)


def x__covered__mutmut_3(t: Trace) -> float:
    """Seconds of the root covered by its critical children. The rest is the root's own time."""
    path = critical_path(t)
    return sum(None)


def x__covered__mutmut_4(t: Trace) -> float:
    """Seconds of the root covered by its critical children. The rest is the root's own time."""
    path = critical_path(t)
    return sum(s.duration for s in path if s.parent_id != t.root.span_id)

mutants_x__covered__mutmut['_mutmut_orig'] = x__covered__mutmut_orig # type: ignore # mutmut generated
mutants_x__covered__mutmut['x__covered__mutmut_1'] = x__covered__mutmut_1 # type: ignore # mutmut generated
mutants_x__covered__mutmut['x__covered__mutmut_2'] = x__covered__mutmut_2 # type: ignore # mutmut generated
mutants_x__covered__mutmut['x__covered__mutmut_3'] = x__covered__mutmut_3 # type: ignore # mutmut generated
mutants_x__covered__mutmut['x__covered__mutmut_4'] = x__covered__mutmut_4 # type: ignore # mutmut generated
mutants_x_retries__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_retries__mutmut)
def retries(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_orig(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_1(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_2(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 1, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_3(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind == TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_4(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            break
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_5(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = None
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_6(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name and s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_7(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error or (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_8(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None or prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_9(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_10(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name and prev.name) == name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_11(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) != name:
            n += 1
        prev = s
    return n


def x_retries__mutmut_12(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n = 1
        prev = s
    return n


def x_retries__mutmut_13(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n -= 1
        prev = s
    return n


def x_retries__mutmut_14(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 2
        prev = s
    return n


def x_retries__mutmut_15(t: Trace) -> int:
    """Tool calls that repeat the same tool right after that tool failed."""
    n, prev = 0, None
    for s in t.spans:
        if s.kind != TOOL:
            continue
        name = s.tool_name or s.name
        if prev is not None and prev.error and (prev.tool_name or prev.name) == name:
            n += 1
        prev = None
    return n

mutants_x_retries__mutmut['_mutmut_orig'] = x_retries__mutmut_orig # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_1'] = x_retries__mutmut_1 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_2'] = x_retries__mutmut_2 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_3'] = x_retries__mutmut_3 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_4'] = x_retries__mutmut_4 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_5'] = x_retries__mutmut_5 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_6'] = x_retries__mutmut_6 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_7'] = x_retries__mutmut_7 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_8'] = x_retries__mutmut_8 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_9'] = x_retries__mutmut_9 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_10'] = x_retries__mutmut_10 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_11'] = x_retries__mutmut_11 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_12'] = x_retries__mutmut_12 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_13'] = x_retries__mutmut_13 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_14'] = x_retries__mutmut_14 # type: ignore # mutmut generated
mutants_x_retries__mutmut['x_retries__mutmut_15'] = x_retries__mutmut_15 # type: ignore # mutmut generated
mutants_x_cost__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_cost__mutmut)
def cost(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_orig(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_1(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_2(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = None
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_3(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 1.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_4(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = None
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_5(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get(None)
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_6(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("XXgen_ai.request.modelXX")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_7(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("GEN_AI.REQUEST.MODEL")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_8(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_9(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            break
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_10(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = None
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_11(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") and default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_12(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") and s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_13(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get(None) or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_14(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("XXgen_ai.response.modelXX") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_15(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("GEN_AI.RESPONSE.MODEL") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_16(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get(None) or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_17(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("XXgen_ai.request.modelXX") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_18(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("GEN_AI.REQUEST.MODEL") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_19(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_20(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = None
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_21(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total = (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_22(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total -= (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_23(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) * 1e6
    return round(total, 6)


def x_cost__mutmut_24(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin - s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_25(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens / pin + s.output_tokens * pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_26(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens / pout) / 1e6
    return round(total, 6)


def x_cost__mutmut_27(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1000001.0
    return round(total, 6)


def x_cost__mutmut_28(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(None, 6)


def x_cost__mutmut_29(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, None)


def x_cost__mutmut_30(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(6)


def x_cost__mutmut_31(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, )


def x_cost__mutmut_32(t: Trace, prices: dict[str, list[float]] | None) -> float | None:
    """Dollars from a price table: model name to [input, output] dollars per million tokens.
    None when no table is given or a model is missing from it."""
    if not prices:
        return None
    total = 0.0
    default = t.root.attrs.get("gen_ai.request.model")
    for s in t.spans:
        if not s.tokens:
            continue
        model = s.attrs.get("gen_ai.response.model") or s.attrs.get("gen_ai.request.model") or default
        if model not in prices:
            return None
        pin, pout = prices[model]
        total += (s.input_tokens * pin + s.output_tokens * pout) / 1e6
    return round(total, 7)

mutants_x_cost__mutmut['_mutmut_orig'] = x_cost__mutmut_orig # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_1'] = x_cost__mutmut_1 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_2'] = x_cost__mutmut_2 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_3'] = x_cost__mutmut_3 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_4'] = x_cost__mutmut_4 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_5'] = x_cost__mutmut_5 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_6'] = x_cost__mutmut_6 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_7'] = x_cost__mutmut_7 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_8'] = x_cost__mutmut_8 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_9'] = x_cost__mutmut_9 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_10'] = x_cost__mutmut_10 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_11'] = x_cost__mutmut_11 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_12'] = x_cost__mutmut_12 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_13'] = x_cost__mutmut_13 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_14'] = x_cost__mutmut_14 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_15'] = x_cost__mutmut_15 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_16'] = x_cost__mutmut_16 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_17'] = x_cost__mutmut_17 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_18'] = x_cost__mutmut_18 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_19'] = x_cost__mutmut_19 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_20'] = x_cost__mutmut_20 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_21'] = x_cost__mutmut_21 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_22'] = x_cost__mutmut_22 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_23'] = x_cost__mutmut_23 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_24'] = x_cost__mutmut_24 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_25'] = x_cost__mutmut_25 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_26'] = x_cost__mutmut_26 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_27'] = x_cost__mutmut_27 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_28'] = x_cost__mutmut_28 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_29'] = x_cost__mutmut_29 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_30'] = x_cost__mutmut_30 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_31'] = x_cost__mutmut_31 # type: ignore # mutmut generated
mutants_x_cost__mutmut['x_cost__mutmut_32'] = x_cost__mutmut_32 # type: ignore # mutmut generated
mutants_x_measure__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_measure__mutmut)
def measure(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_orig(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_1(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = None
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_2(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(None)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_3(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = None
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_4(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(None)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_5(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = None
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_6(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(None)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_7(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=None,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_8(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=None,
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_9(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=None,
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_10(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=None,
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_11(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=None,
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_12(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=None,
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_13(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=None,
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_14(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=None,
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_15(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=None,
        retries=retries(t),
    )


def x_measure__mutmut_16(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=None,
    )


def x_measure__mutmut_17(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_18(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_19(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_20(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_21(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_22(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_23(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_24(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_25(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        retries=retries(t),
    )


def x_measure__mutmut_26(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        )


def x_measure__mutmut_27(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(None),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_28(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(2 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_29(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(None),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_30(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(None),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_31(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(None, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_32(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, None),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_33(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_34(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, ),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_35(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(None, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_36(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, None),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_37(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_38(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, ),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_39(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end + start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_40(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 4),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(t),
    )


def x_measure__mutmut_41(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(None, 3),
        retries=retries(t),
    )


def x_measure__mutmut_42(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), None),
        retries=retries(t),
    )


def x_measure__mutmut_43(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(3),
        retries=retries(t),
    )


def x_measure__mutmut_44(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), ),
        retries=retries(t),
    )


def x_measure__mutmut_45(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(None), 3),
        retries=retries(t),
    )


def x_measure__mutmut_46(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 4),
        retries=retries(t),
    )


def x_measure__mutmut_47(t: Trace, prices: dict[str, Any] | None = None) -> TraceMetrics:
    path = critical_path(t)
    start = min(s.start for s in t.spans)
    end = max(s.end for s in t.spans)
    return TraceMetrics(
        trace_id=t.trace_id,
        spans=len(t.spans),
        errors=sum(1 for s in t.spans if s.error),
        input_tokens=sum(s.input_tokens for s in t.spans),
        output_tokens=sum(s.output_tokens for s in t.spans),
        cost_usd=cost(t, prices),
        latency_s=round(end - start, 3),
        critical_path=[s.name for s in path],
        critical_path_s=round(_covered(t), 3),
        retries=retries(None),
    )

mutants_x_measure__mutmut['_mutmut_orig'] = x_measure__mutmut_orig # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_1'] = x_measure__mutmut_1 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_2'] = x_measure__mutmut_2 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_3'] = x_measure__mutmut_3 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_4'] = x_measure__mutmut_4 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_5'] = x_measure__mutmut_5 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_6'] = x_measure__mutmut_6 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_7'] = x_measure__mutmut_7 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_8'] = x_measure__mutmut_8 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_9'] = x_measure__mutmut_9 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_10'] = x_measure__mutmut_10 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_11'] = x_measure__mutmut_11 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_12'] = x_measure__mutmut_12 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_13'] = x_measure__mutmut_13 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_14'] = x_measure__mutmut_14 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_15'] = x_measure__mutmut_15 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_16'] = x_measure__mutmut_16 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_17'] = x_measure__mutmut_17 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_18'] = x_measure__mutmut_18 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_19'] = x_measure__mutmut_19 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_20'] = x_measure__mutmut_20 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_21'] = x_measure__mutmut_21 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_22'] = x_measure__mutmut_22 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_23'] = x_measure__mutmut_23 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_24'] = x_measure__mutmut_24 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_25'] = x_measure__mutmut_25 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_26'] = x_measure__mutmut_26 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_27'] = x_measure__mutmut_27 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_28'] = x_measure__mutmut_28 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_29'] = x_measure__mutmut_29 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_30'] = x_measure__mutmut_30 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_31'] = x_measure__mutmut_31 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_32'] = x_measure__mutmut_32 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_33'] = x_measure__mutmut_33 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_34'] = x_measure__mutmut_34 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_35'] = x_measure__mutmut_35 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_36'] = x_measure__mutmut_36 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_37'] = x_measure__mutmut_37 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_38'] = x_measure__mutmut_38 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_39'] = x_measure__mutmut_39 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_40'] = x_measure__mutmut_40 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_41'] = x_measure__mutmut_41 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_42'] = x_measure__mutmut_42 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_43'] = x_measure__mutmut_43 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_44'] = x_measure__mutmut_44 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_45'] = x_measure__mutmut_45 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_46'] = x_measure__mutmut_46 # type: ignore # mutmut generated
mutants_x_measure__mutmut['x_measure__mutmut_47'] = x_measure__mutmut_47 # type: ignore # mutmut generated

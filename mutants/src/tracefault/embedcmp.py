"""Compare signature clustering with embedding clustering on the labeled runs.

Items are the findings the detectors raise on labeled runs. Each item has a gold category:
the finding's type when a labeler also named that type for the run, else `false_alarm`.
Purity is the share of items that sit in a cluster whose most common gold category is theirs.
The two methods get the same number of clusters, so the comparison is fair. The embedding
text leaves out the detector's name: it holds the finding span's error or call and the three
tool names before it.
"""

from __future__ import annotations

import math
from collections import Counter
from typing import Any

from .bench import rate
from .cluster import signature
from .detect import scan
from .model import Trace
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_span_text__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_span_text__mutmut)
def span_text(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_orig(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_1(t: Trace, span_id: str) -> str:
    tools = None
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_2(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = None
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_3(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next(None, None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_4(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next(None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_5(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), )
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_6(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(None) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_7(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id != span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_8(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = None
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_9(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next(None, None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_10(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next(None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_11(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), )
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_12(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id != span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_13(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = None
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_14(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name and x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_15(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if (idx is not None) and False else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_16(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if (idx is not None) or True else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_17(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(None, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_18(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, None) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_19(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_20(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, ) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_21(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(1, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_22(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx + 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_23(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 3) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_24(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx - 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_25(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 2] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_26(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_27(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[+3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_28(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-4:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_29(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = None
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_30(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if (s) and False else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_31(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if (s) or True else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_32(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error and str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_33(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(None)) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_34(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get(None, ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_35(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", None))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_36(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get(""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_37(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_38(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("XXgen_ai.tool.call.argumentsXX", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_39(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("GEN_AI.TOOL.CALL.ARGUMENTS", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_40(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", "XXXX"))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_41(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else "XXXX"
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_42(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:201]} | recent tools: {', '.join(recent)}"


def x_span_text__mutmut_43(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(None)}"


def x_span_text__mutmut_44(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {'XX, XX'.join(recent)}"

mutants_x_span_text__mutmut['_mutmut_orig'] = x_span_text__mutmut_orig # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_1'] = x_span_text__mutmut_1 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_2'] = x_span_text__mutmut_2 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_3'] = x_span_text__mutmut_3 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_4'] = x_span_text__mutmut_4 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_5'] = x_span_text__mutmut_5 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_6'] = x_span_text__mutmut_6 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_7'] = x_span_text__mutmut_7 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_8'] = x_span_text__mutmut_8 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_9'] = x_span_text__mutmut_9 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_10'] = x_span_text__mutmut_10 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_11'] = x_span_text__mutmut_11 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_12'] = x_span_text__mutmut_12 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_13'] = x_span_text__mutmut_13 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_14'] = x_span_text__mutmut_14 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_15'] = x_span_text__mutmut_15 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_16'] = x_span_text__mutmut_16 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_17'] = x_span_text__mutmut_17 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_18'] = x_span_text__mutmut_18 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_19'] = x_span_text__mutmut_19 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_20'] = x_span_text__mutmut_20 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_21'] = x_span_text__mutmut_21 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_22'] = x_span_text__mutmut_22 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_23'] = x_span_text__mutmut_23 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_24'] = x_span_text__mutmut_24 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_25'] = x_span_text__mutmut_25 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_26'] = x_span_text__mutmut_26 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_27'] = x_span_text__mutmut_27 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_28'] = x_span_text__mutmut_28 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_29'] = x_span_text__mutmut_29 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_30'] = x_span_text__mutmut_30 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_31'] = x_span_text__mutmut_31 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_32'] = x_span_text__mutmut_32 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_33'] = x_span_text__mutmut_33 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_34'] = x_span_text__mutmut_34 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_35'] = x_span_text__mutmut_35 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_36'] = x_span_text__mutmut_36 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_37'] = x_span_text__mutmut_37 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_38'] = x_span_text__mutmut_38 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_39'] = x_span_text__mutmut_39 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_40'] = x_span_text__mutmut_40 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_41'] = x_span_text__mutmut_41 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_42'] = x_span_text__mutmut_42 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_43'] = x_span_text__mutmut_43 # type: ignore # mutmut generated
mutants_x_span_text__mutmut['x_span_text__mutmut_44'] = x_span_text__mutmut_44 # type: ignore # mutmut generated
mutants_x_items__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_items__mutmut)
def items(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_orig(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_1(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = None
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_2(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = None
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_3(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["XXtrace_idXX"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_4(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["TRACE_ID"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_5(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(None, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_6(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, None):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_7(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_8(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, ):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_9(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                None
            )
    return out


def x_items__mutmut_10(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "XXcaseXX": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_11(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "CASE": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_12(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["XXidXX"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_13(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["ID"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_14(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "XXtypeXX": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_15(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "TYPE": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_16(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "XXgoldXX": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_17(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "GOLD": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_18(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if (f.type in c["labels"]) and False else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_19(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if (f.type in c["labels"]) or True else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_20(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type not in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_21(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["XXlabelsXX"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_22(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["LABELS"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_23(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "XXfalse_alarmXX",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_24(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "FALSE_ALARM",
                    "signature": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_25(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "XXsignatureXX": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_26(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "SIGNATURE": signature(t, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_27(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(None, f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_28(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, None),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_29(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(f),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_30(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, ),
                    "text": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_31(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "XXtextXX": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_32(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "TEXT": span_text(t, f.span_id),
                }
            )
    return out


def x_items__mutmut_33(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(None, f.span_id),
                }
            )
    return out


def x_items__mutmut_34(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, None),
                }
            )
    return out


def x_items__mutmut_35(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(f.span_id),
                }
            )
    return out


def x_items__mutmut_36(traces: dict[str, Trace], cases: list[dict[str, Any]], th: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for c in cases:
        t = traces[c["trace_id"]]
        for f in scan(t, th):
            out.append(
                {
                    "case": c["id"],
                    "type": f.type,
                    "gold": f.type if f.type in c["labels"] else "false_alarm",
                    "signature": signature(t, f),
                    "text": span_text(t, ),
                }
            )
    return out

mutants_x_items__mutmut['_mutmut_orig'] = x_items__mutmut_orig # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_1'] = x_items__mutmut_1 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_2'] = x_items__mutmut_2 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_3'] = x_items__mutmut_3 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_4'] = x_items__mutmut_4 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_5'] = x_items__mutmut_5 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_6'] = x_items__mutmut_6 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_7'] = x_items__mutmut_7 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_8'] = x_items__mutmut_8 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_9'] = x_items__mutmut_9 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_10'] = x_items__mutmut_10 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_11'] = x_items__mutmut_11 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_12'] = x_items__mutmut_12 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_13'] = x_items__mutmut_13 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_14'] = x_items__mutmut_14 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_15'] = x_items__mutmut_15 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_16'] = x_items__mutmut_16 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_17'] = x_items__mutmut_17 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_18'] = x_items__mutmut_18 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_19'] = x_items__mutmut_19 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_20'] = x_items__mutmut_20 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_21'] = x_items__mutmut_21 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_22'] = x_items__mutmut_22 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_23'] = x_items__mutmut_23 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_24'] = x_items__mutmut_24 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_25'] = x_items__mutmut_25 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_26'] = x_items__mutmut_26 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_27'] = x_items__mutmut_27 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_28'] = x_items__mutmut_28 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_29'] = x_items__mutmut_29 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_30'] = x_items__mutmut_30 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_31'] = x_items__mutmut_31 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_32'] = x_items__mutmut_32 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_33'] = x_items__mutmut_33 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_34'] = x_items__mutmut_34 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_35'] = x_items__mutmut_35 # type: ignore # mutmut generated
mutants_x_items__mutmut['x_items__mutmut_36'] = x_items__mutmut_36 # type: ignore # mutmut generated
mutants_x_purity__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_purity__mutmut)
def purity(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_orig(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_1(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = None
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_2(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(None, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_3(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, None, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_4(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=None):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_5(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_6(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_7(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, ):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_8(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=False):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_9(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] = 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_10(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] -= 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_11(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(None, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_12(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, None)[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_13(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_14(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, )[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_15(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 2
    return sum(max(c.values()) for c in by.values()) / len(gold)


def x_purity__mutmut_16(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) * len(gold)


def x_purity__mutmut_17(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(None) / len(gold)


def x_purity__mutmut_18(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(None) for c in by.values()) / len(gold)

mutants_x_purity__mutmut['_mutmut_orig'] = x_purity__mutmut_orig # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_1'] = x_purity__mutmut_1 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_2'] = x_purity__mutmut_2 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_3'] = x_purity__mutmut_3 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_4'] = x_purity__mutmut_4 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_5'] = x_purity__mutmut_5 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_6'] = x_purity__mutmut_6 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_7'] = x_purity__mutmut_7 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_8'] = x_purity__mutmut_8 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_9'] = x_purity__mutmut_9 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_10'] = x_purity__mutmut_10 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_11'] = x_purity__mutmut_11 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_12'] = x_purity__mutmut_12 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_13'] = x_purity__mutmut_13 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_14'] = x_purity__mutmut_14 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_15'] = x_purity__mutmut_15 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_16'] = x_purity__mutmut_16 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_17'] = x_purity__mutmut_17 # type: ignore # mutmut generated
mutants_x_purity__mutmut['x_purity__mutmut_18'] = x_purity__mutmut_18 # type: ignore # mutmut generated
mutants_x__cos__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__cos__mutmut)
def _cos(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_orig(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_1(a: list[float], b: list[float]) -> float:
    na, nb = None
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_2(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(None), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_3(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(None)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_4(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x / x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_5(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(None)
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_6(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(None))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_7(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x / x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_8(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if (na and nb) and False else 0.0


def x__cos__mutmut_9(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if (na and nb) or True else 0.0


def x__cos__mutmut_10(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) * (na * nb) if na and nb else 0.0


def x__cos__mutmut_11(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(None) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_12(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x / y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_13(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(None, b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_14(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, None, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_15(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=None)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_16(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(b, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_17(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, strict=True)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_18(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, )) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_19(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=False)) / (na * nb) if na and nb else 0.0


def x__cos__mutmut_20(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na / nb) if na and nb else 0.0


def x__cos__mutmut_21(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na or nb else 0.0


def x__cos__mutmut_22(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 1.0

mutants_x__cos__mutmut['_mutmut_orig'] = x__cos__mutmut_orig # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_1'] = x__cos__mutmut_1 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_2'] = x__cos__mutmut_2 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_3'] = x__cos__mutmut_3 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_4'] = x__cos__mutmut_4 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_5'] = x__cos__mutmut_5 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_6'] = x__cos__mutmut_6 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_7'] = x__cos__mutmut_7 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_8'] = x__cos__mutmut_8 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_9'] = x__cos__mutmut_9 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_10'] = x__cos__mutmut_10 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_11'] = x__cos__mutmut_11 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_12'] = x__cos__mutmut_12 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_13'] = x__cos__mutmut_13 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_14'] = x__cos__mutmut_14 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_15'] = x__cos__mutmut_15 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_16'] = x__cos__mutmut_16 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_17'] = x__cos__mutmut_17 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_18'] = x__cos__mutmut_18 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_19'] = x__cos__mutmut_19 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_20'] = x__cos__mutmut_20 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_21'] = x__cos__mutmut_21 # type: ignore # mutmut generated
mutants_x__cos__mutmut['x__cos__mutmut_22'] = x__cos__mutmut_22 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_agglomerate__mutmut)
def agglomerate(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_orig(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_1(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k <= 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_2(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 2:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_3(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError(None)
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_4(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("XXk must be at least 1XX")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_5(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("K MUST BE AT LEAST 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_6(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = None
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_7(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(None)]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_8(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = None
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_9(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(None, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_10(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, None) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_11(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_12(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, ) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_13(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) >= k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_14(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = None
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_15(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = +2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_16(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -3.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_17(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (1, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_18(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 2)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_19(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(None):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_20(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(None, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_21(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, None):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_22(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_23(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, ):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_24(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i - 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_25(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 2, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_26(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = None
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_27(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) * (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_28(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(None) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_29(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) / len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_30(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s >= best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_31(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = None
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_32(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = None
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_33(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] = clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_34(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] -= clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_35(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(None)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_36(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = None
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_37(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] / len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_38(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [1] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_39(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(None):
        for m in members:
            assign[m] = cid
    return assign


def x_agglomerate__mutmut_40(vectors: list[list[float]], k: int) -> list[int]:
    """Average-linkage agglomerative clustering on cosine distance, stopped at `k` clusters."""
    if k < 1:
        raise ValueError("k must be at least 1")
    clusters: list[list[int]] = [[i] for i in range(len(vectors))]
    sim = [[_cos(a, b) for b in vectors] for a in vectors]
    while len(clusters) > k:
        best, pair = -2.0, (0, 1)
        for i in range(len(clusters)):
            for j in range(i + 1, len(clusters)):
                s = sum(sim[a][b] for a in clusters[i] for b in clusters[j]) / (
                    len(clusters[i]) * len(clusters[j])
                )
                if s > best:
                    best, pair = s, (i, j)
        i, j = pair
        clusters[i] += clusters.pop(j)
    assign = [0] * len(vectors)
    for cid, members in enumerate(clusters):
        for m in members:
            assign[m] = None
    return assign

mutants_x_agglomerate__mutmut['_mutmut_orig'] = x_agglomerate__mutmut_orig # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_1'] = x_agglomerate__mutmut_1 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_2'] = x_agglomerate__mutmut_2 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_3'] = x_agglomerate__mutmut_3 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_4'] = x_agglomerate__mutmut_4 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_5'] = x_agglomerate__mutmut_5 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_6'] = x_agglomerate__mutmut_6 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_7'] = x_agglomerate__mutmut_7 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_8'] = x_agglomerate__mutmut_8 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_9'] = x_agglomerate__mutmut_9 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_10'] = x_agglomerate__mutmut_10 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_11'] = x_agglomerate__mutmut_11 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_12'] = x_agglomerate__mutmut_12 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_13'] = x_agglomerate__mutmut_13 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_14'] = x_agglomerate__mutmut_14 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_15'] = x_agglomerate__mutmut_15 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_16'] = x_agglomerate__mutmut_16 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_17'] = x_agglomerate__mutmut_17 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_18'] = x_agglomerate__mutmut_18 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_19'] = x_agglomerate__mutmut_19 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_20'] = x_agglomerate__mutmut_20 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_21'] = x_agglomerate__mutmut_21 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_22'] = x_agglomerate__mutmut_22 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_23'] = x_agglomerate__mutmut_23 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_24'] = x_agglomerate__mutmut_24 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_25'] = x_agglomerate__mutmut_25 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_26'] = x_agglomerate__mutmut_26 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_27'] = x_agglomerate__mutmut_27 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_28'] = x_agglomerate__mutmut_28 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_29'] = x_agglomerate__mutmut_29 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_30'] = x_agglomerate__mutmut_30 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_31'] = x_agglomerate__mutmut_31 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_32'] = x_agglomerate__mutmut_32 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_33'] = x_agglomerate__mutmut_33 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_34'] = x_agglomerate__mutmut_34 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_35'] = x_agglomerate__mutmut_35 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_36'] = x_agglomerate__mutmut_36 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_37'] = x_agglomerate__mutmut_37 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_38'] = x_agglomerate__mutmut_38 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_39'] = x_agglomerate__mutmut_39 # type: ignore # mutmut generated
mutants_x_agglomerate__mutmut['x_agglomerate__mutmut_40'] = x_agglomerate__mutmut_40 # type: ignore # mutmut generated
mutants_x_compare__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_compare__mutmut)
def compare(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_orig(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_1(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = None
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_2(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["XXgoldXX"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_3(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["GOLD"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_4(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = None
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_5(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted(None)
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_6(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["XXsignatureXX"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_7(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["SIGNATURE"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_8(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = None
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_9(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(None) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_10(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.rindex(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_11(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["XXsignatureXX"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_12(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["SIGNATURE"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_13(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = None
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_14(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = None
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_15(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(None, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_16(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, None)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_17(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_18(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, )
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_19(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = None
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_20(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "XXnXX": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_21(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "N": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_22(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "XXkXX": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_23(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "K": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_24(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "XXgoldXX": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_25(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "GOLD": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_26(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(None),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_27(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(None)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_28(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "XXsignatureXX": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_29(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "SIGNATURE": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_30(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"XXpurityXX": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_31(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"PURITY": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_32(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(None, n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_33(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), None)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_34(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_35(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), )},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_36(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(None), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_37(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) / n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_38(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(None, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_39(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, None) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_40(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_41(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, ) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_42(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "XXembeddingXX": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_43(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "EMBEDDING": {"purity": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_44(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"XXpurityXX": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_45(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"PURITY": rate(round(purity(emb_assign, gold) * n), n)},
    }


def x_compare__mutmut_46(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(None, n)},
    }


def x_compare__mutmut_47(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), None)},
    }


def x_compare__mutmut_48(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(n)},
    }


def x_compare__mutmut_49(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) * n), )},
    }


def x_compare__mutmut_50(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(None), n)},
    }


def x_compare__mutmut_51(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, gold) / n), n)},
    }


def x_compare__mutmut_52(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(None, gold) * n), n)},
    }


def x_compare__mutmut_53(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, None) * n), n)},
    }


def x_compare__mutmut_54(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(gold) * n), n)},
    }


def x_compare__mutmut_55(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    emb_assign = agglomerate(vectors, k)
    n = len(its)
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": rate(round(purity(sig_assign, gold) * n), n)},
        "embedding": {"purity": rate(round(purity(emb_assign, ) * n), n)},
    }

mutants_x_compare__mutmut['_mutmut_orig'] = x_compare__mutmut_orig # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_1'] = x_compare__mutmut_1 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_2'] = x_compare__mutmut_2 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_3'] = x_compare__mutmut_3 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_4'] = x_compare__mutmut_4 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_5'] = x_compare__mutmut_5 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_6'] = x_compare__mutmut_6 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_7'] = x_compare__mutmut_7 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_8'] = x_compare__mutmut_8 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_9'] = x_compare__mutmut_9 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_10'] = x_compare__mutmut_10 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_11'] = x_compare__mutmut_11 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_12'] = x_compare__mutmut_12 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_13'] = x_compare__mutmut_13 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_14'] = x_compare__mutmut_14 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_15'] = x_compare__mutmut_15 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_16'] = x_compare__mutmut_16 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_17'] = x_compare__mutmut_17 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_18'] = x_compare__mutmut_18 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_19'] = x_compare__mutmut_19 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_20'] = x_compare__mutmut_20 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_21'] = x_compare__mutmut_21 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_22'] = x_compare__mutmut_22 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_23'] = x_compare__mutmut_23 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_24'] = x_compare__mutmut_24 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_25'] = x_compare__mutmut_25 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_26'] = x_compare__mutmut_26 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_27'] = x_compare__mutmut_27 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_28'] = x_compare__mutmut_28 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_29'] = x_compare__mutmut_29 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_30'] = x_compare__mutmut_30 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_31'] = x_compare__mutmut_31 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_32'] = x_compare__mutmut_32 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_33'] = x_compare__mutmut_33 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_34'] = x_compare__mutmut_34 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_35'] = x_compare__mutmut_35 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_36'] = x_compare__mutmut_36 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_37'] = x_compare__mutmut_37 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_38'] = x_compare__mutmut_38 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_39'] = x_compare__mutmut_39 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_40'] = x_compare__mutmut_40 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_41'] = x_compare__mutmut_41 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_42'] = x_compare__mutmut_42 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_43'] = x_compare__mutmut_43 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_44'] = x_compare__mutmut_44 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_45'] = x_compare__mutmut_45 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_46'] = x_compare__mutmut_46 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_47'] = x_compare__mutmut_47 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_48'] = x_compare__mutmut_48 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_49'] = x_compare__mutmut_49 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_50'] = x_compare__mutmut_50 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_51'] = x_compare__mutmut_51 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_52'] = x_compare__mutmut_52 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_53'] = x_compare__mutmut_53 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_54'] = x_compare__mutmut_54 # type: ignore # mutmut generated
mutants_x_compare__mutmut['x_compare__mutmut_55'] = x_compare__mutmut_55 # type: ignore # mutmut generated

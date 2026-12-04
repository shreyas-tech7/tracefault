"""The internal model. Both input formats convert to these two classes.

Field names follow the OpenTelemetry GenAI semantic conventions as fetched on
2026-11-21 (see `OTEL_VERSION`). Every `gen_ai.*` field there is at Development status.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

OTEL_VERSION = (
    "open-telemetry/semantic-conventions-genai main branch, docs/gen-ai/gen-ai-spans.md and "
    "gen-ai-agent-spans.md fetched 2026-11-21 (core conventions v1.45.0 links). Status: Development."
)

# Span kinds of the internal model.
LLM, TOOL, AGENT, OTHER = "llm", "tool", "agent", "other"
KINDS = (LLM, TOOL, AGENT, OTHER)
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


@dataclass
class Span:
    trace_id: str
    span_id: str
    parent_id: str | None
    kind: str
    name: str
    start: float  # seconds since the epoch
    end: float
    input_tokens: int = 0
    output_tokens: int = 0
    error: str | None = None  # error text, None when the span succeeded
    tool_name: str | None = None
    attrs: dict[str, Any] = field(default_factory=dict)

    @property
    def duration(self) -> float:
        return max(0.0, self.end - self.start)

    @property
    def tokens(self) -> int:
        return self.input_tokens + self.output_tokens
mutants_xǁTraceǁ__post_init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁTraceǁconf__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁTraceǁchildren__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁTraceǁtools__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁTraceǁllms__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@dataclass
class Trace:
    trace_id: str
    spans: list[Span]

    @_mutmut_mutated(mutants_xǁTraceǁ__post_init____mutmut)
    def __post_init__(self) -> None:
        self.spans.sort(key=lambda s: (s.start, s.end, s.span_id))

    def xǁTraceǁ__post_init____mutmut_orig(self) -> None:
        self.spans.sort(key=lambda s: (s.start, s.end, s.span_id))

    def xǁTraceǁ__post_init____mutmut_1(self) -> None:
        self.spans.sort(key=None)

    def xǁTraceǁ__post_init____mutmut_2(self) -> None:
        self.spans.sort(key=lambda s: None)

    @property
    def root(self) -> Span:
        ids = {s.span_id for s in self.spans}
        roots = [s for s in self.spans if not s.parent_id or s.parent_id not in ids]
        return roots[0] if roots else self.spans[0]

    @_mutmut_mutated(mutants_xǁTraceǁconf__mutmut)
    def conf(self, key: str, default: Any = None) -> Any:
        """A trace setting, read from the root span (for example `tracefault.context_limit`)."""
        return self.root.attrs.get(key, default)

    def xǁTraceǁconf__mutmut_orig(self, key: str, default: Any = None) -> Any:
        """A trace setting, read from the root span (for example `tracefault.context_limit`)."""
        return self.root.attrs.get(key, default)

    def xǁTraceǁconf__mutmut_1(self, key: str, default: Any = None) -> Any:
        """A trace setting, read from the root span (for example `tracefault.context_limit`)."""
        return self.root.attrs.get(None, default)

    def xǁTraceǁconf__mutmut_2(self, key: str, default: Any = None) -> Any:
        """A trace setting, read from the root span (for example `tracefault.context_limit`)."""
        return self.root.attrs.get(key, None)

    def xǁTraceǁconf__mutmut_3(self, key: str, default: Any = None) -> Any:
        """A trace setting, read from the root span (for example `tracefault.context_limit`)."""
        return self.root.attrs.get(default)

    def xǁTraceǁconf__mutmut_4(self, key: str, default: Any = None) -> Any:
        """A trace setting, read from the root span (for example `tracefault.context_limit`)."""
        return self.root.attrs.get(key, )

    @_mutmut_mutated(mutants_xǁTraceǁchildren__mutmut)
    def children(self, span_id: str) -> list[Span]:
        return [s for s in self.spans if s.parent_id == span_id]

    def xǁTraceǁchildren__mutmut_orig(self, span_id: str) -> list[Span]:
        return [s for s in self.spans if s.parent_id == span_id]

    def xǁTraceǁchildren__mutmut_1(self, span_id: str) -> list[Span]:
        return [s for s in self.spans if s.parent_id != span_id]

    @_mutmut_mutated(mutants_xǁTraceǁtools__mutmut)
    def tools(self) -> list[Span]:
        return [s for s in self.spans if s.kind == TOOL]

    def xǁTraceǁtools__mutmut_orig(self) -> list[Span]:
        return [s for s in self.spans if s.kind == TOOL]

    def xǁTraceǁtools__mutmut_1(self) -> list[Span]:
        return [s for s in self.spans if s.kind != TOOL]

    @_mutmut_mutated(mutants_xǁTraceǁllms__mutmut)
    def llms(self) -> list[Span]:
        return [s for s in self.spans if s.kind == LLM]

    def xǁTraceǁllms__mutmut_orig(self) -> list[Span]:
        return [s for s in self.spans if s.kind == LLM]

    def xǁTraceǁllms__mutmut_1(self) -> list[Span]:
        return [s for s in self.spans if s.kind != LLM]

mutants_xǁTraceǁ__post_init____mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁ__post_init____mutmut_orig') # type: ignore # mutmut generated
mutants_xǁTraceǁ__post_init____mutmut['xǁTraceǁ__post_init____mutmut_1'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁ__post_init____mutmut_1') # type: ignore # mutmut generated
mutants_xǁTraceǁ__post_init____mutmut['xǁTraceǁ__post_init____mutmut_2'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁ__post_init____mutmut_2') # type: ignore # mutmut generated

mutants_xǁTraceǁconf__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁconf__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁTraceǁconf__mutmut['xǁTraceǁconf__mutmut_1'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁconf__mutmut_1') # type: ignore # mutmut generated
mutants_xǁTraceǁconf__mutmut['xǁTraceǁconf__mutmut_2'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁconf__mutmut_2') # type: ignore # mutmut generated
mutants_xǁTraceǁconf__mutmut['xǁTraceǁconf__mutmut_3'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁconf__mutmut_3') # type: ignore # mutmut generated
mutants_xǁTraceǁconf__mutmut['xǁTraceǁconf__mutmut_4'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁconf__mutmut_4') # type: ignore # mutmut generated

mutants_xǁTraceǁchildren__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁchildren__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁTraceǁchildren__mutmut['xǁTraceǁchildren__mutmut_1'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁchildren__mutmut_1') # type: ignore # mutmut generated

mutants_xǁTraceǁtools__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁtools__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁTraceǁtools__mutmut['xǁTraceǁtools__mutmut_1'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁtools__mutmut_1') # type: ignore # mutmut generated

mutants_xǁTraceǁllms__mutmut['_mutmut_orig'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁllms__mutmut_orig') # type: ignore # mutmut generated
mutants_xǁTraceǁllms__mutmut['xǁTraceǁllms__mutmut_1'] = _mutmut_get_class_attribute(Trace, 'xǁTraceǁllms__mutmut_1') # type: ignore # mutmut generated

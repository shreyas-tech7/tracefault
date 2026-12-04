"""The static HTML report: a summary table, the top failure clusters and a waterfall for
each failing trace, drawn as inline SVG.

Trace text is untrusted. Every string from a trace goes through `esc` before it reaches
the page, in HTML text, in attributes and in SVG. The page holds no script at all, and
its Content Security Policy blocks scripts, so a missed escape still cannot run code.
"""

from __future__ import annotations

import html
from collections import Counter

from .cluster import Cluster
from .detect import DETECTORS, Finding
from .metrics import TraceMetrics, critical_path
from .model import AGENT, LLM, TOOL, Trace

CSP = "default-src 'none'; style-src 'unsafe-inline'; img-src 'none'"
COLORS = {AGENT: "#8250df", LLM: "#0969da", TOOL: "#1a7f37"}
W, ROW, LEFT = 900, 18, 260
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_esc__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_esc__mutmut)
def esc(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_orig(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_1(x: object, limit: int = 301) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_2(x: object, limit: int = 300) -> str:
    s = None
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_3(x: object, limit: int = 300) -> str:
    s = str(None)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_4(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) >= limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_5(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = None
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_6(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] - "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_7(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "XX...XX"
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_8(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = None
    return html.escape(s, quote=True)


def x_esc__mutmut_9(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(None)
    return html.escape(s, quote=True)


def x_esc__mutmut_10(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "XXXX".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_11(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if (c.isprintable() or c in "\n\t") and False else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_12(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if (c.isprintable() or c in "\n\t") or True else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_13(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() and c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_14(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c not in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_15(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "XX\n\tXX" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_16(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(None)[1:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_17(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[2:-1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_18(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:+1] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_19(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-2] for c in s)
    return html.escape(s, quote=True)


def x_esc__mutmut_20(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(None, quote=True)


def x_esc__mutmut_21(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=None)


def x_esc__mutmut_22(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(quote=True)


def x_esc__mutmut_23(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, )


def x_esc__mutmut_24(x: object, limit: int = 300) -> str:
    s = str(x)
    if len(s) > limit:
        s = s[:limit] + "..."
    # Control bytes (NUL, ESC, BEL) are shown as escapes, as in the terminal output.
    s = "".join(c if c.isprintable() or c in "\n\t" else repr(c)[1:-1] for c in s)
    return html.escape(s, quote=False)

mutants_x_esc__mutmut['_mutmut_orig'] = x_esc__mutmut_orig # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_1'] = x_esc__mutmut_1 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_2'] = x_esc__mutmut_2 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_3'] = x_esc__mutmut_3 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_4'] = x_esc__mutmut_4 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_5'] = x_esc__mutmut_5 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_6'] = x_esc__mutmut_6 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_7'] = x_esc__mutmut_7 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_8'] = x_esc__mutmut_8 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_9'] = x_esc__mutmut_9 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_10'] = x_esc__mutmut_10 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_11'] = x_esc__mutmut_11 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_12'] = x_esc__mutmut_12 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_13'] = x_esc__mutmut_13 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_14'] = x_esc__mutmut_14 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_15'] = x_esc__mutmut_15 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_16'] = x_esc__mutmut_16 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_17'] = x_esc__mutmut_17 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_18'] = x_esc__mutmut_18 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_19'] = x_esc__mutmut_19 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_20'] = x_esc__mutmut_20 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_21'] = x_esc__mutmut_21 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_22'] = x_esc__mutmut_22 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_23'] = x_esc__mutmut_23 # type: ignore # mutmut generated
mutants_x_esc__mutmut['x_esc__mutmut_24'] = x_esc__mutmut_24 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_waterfall__mutmut)
def waterfall(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_orig(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_1(t: Trace, crit: set[str] | None = None) -> str:
    spans = None
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_2(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:201]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_3(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = None
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_4(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(None)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_5(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = None
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_6(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(None, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_7(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, None)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_8(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_9(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, )
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_10(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) + t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_11(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(None) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_12(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1.000000001)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_13(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = None
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_14(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = None
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_15(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = None
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_16(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 1, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_17(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 1
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_18(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids or hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_19(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p not in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_20(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops <= 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_21(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 51:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_22(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = None
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_23(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d - 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_24(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 2, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_25(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops - 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_26(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 2
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_27(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = None
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_28(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = None
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_29(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) - 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_30(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW / len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_31(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 25
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_32(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = None
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_33(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W - LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_34(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(None)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_35(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(None):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_36(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = None
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_37(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 - i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_38(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 5 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_39(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i / ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_40(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = None
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_41(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT - (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_42(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total / W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_43(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) * total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_44(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start + t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_45(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = None
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_46(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(None, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_47(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, None)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_48(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_49(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, )
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_50(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(2.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_51(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total / W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_52(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration * total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_53(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = None
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_54(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(None, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_55(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, None)
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_56(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get("#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_57(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, )
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_58(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "XX#6e7781XX")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_59(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6E7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_60(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = None
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_61(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if (s.error) and False else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_62(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if (s.error) or True else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_63(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = 'XX stroke="#cf222e" stroke-width="2"XX' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_64(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' STROKE="#CF222E" STROKE-WIDTH="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_65(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else "XXXX"
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_66(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = None
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_67(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if (crit and s.span_id in crit) and False else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_68(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if (crit and s.span_id in crit) or True else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_69(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = 'XX font-weight="bold"XX' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_70(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' FONT-WEIGHT="BOLD"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_71(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit or s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_72(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id not in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_73(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else "XXXX"
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_74(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = None
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_75(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(None, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_76(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, None)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_77(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_78(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, )
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_79(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) - s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_80(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " / depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_81(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("XX  XX" * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_82(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 41)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_83(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = None
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_84(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(None)
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_85(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" - (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_86(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if (s.error) and False else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_87(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if (s.error) or True else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_88(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else "XXXX"))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_89(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            None
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_90(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y - 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_91(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 13}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_92(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW + 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_93(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 6}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_94(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        None
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_95(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h + 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_96(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 5}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_97(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W + 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_98(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT - W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_99(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 61}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_100(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h + 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_101(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 5}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_102(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) >= len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(out)


def x_waterfall__mutmut_103(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(None)
    return "".join(out)


def x_waterfall__mutmut_104(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "".join(None)


def x_waterfall__mutmut_105(t: Trace, crit: set[str] | None = None) -> str:
    spans = t.spans[:200]
    t0 = min(s.start for s in spans)
    total = max(max(s.end for s in spans) - t0, 1e-9)
    depth = {}
    ids = {s.span_id: s for s in spans}
    for s in spans:
        d, p, hops = 0, s.parent_id, 0
        while p in ids and hops < 50:
            d, p, hops = d + 1, ids[p].parent_id, hops + 1
        depth[s.span_id] = d
    h = ROW * len(spans) + 24
    out = [
        f'<svg class="wf" viewBox="0 0 {W + LEFT} {h}" width="100%" role="img" '
        f'aria-label="waterfall of trace {esc(t.trace_id)}">'
    ]
    for i, s in enumerate(spans):
        y = 4 + i * ROW
        x = LEFT + (s.start - t0) / total * W
        w = max(1.5, s.duration / total * W)
        color = COLORS.get(s.kind, "#6e7781")
        stroke = ' stroke="#cf222e" stroke-width="2"' if s.error else ""
        bold = ' font-weight="bold"' if crit and s.span_id in crit else ""
        label = esc(("  " * depth[s.span_id]) + s.name, 40)
        tip = esc(f"{s.name} {s.duration:.2f} s" + (f" error: {s.error}" if s.error else ""))
        out.append(
            f'<g><title>{tip}</title><text x="4" y="{y + 12}" font-size="11"{bold} xml:space="preserve">{label}</text>'
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{ROW - 5}" fill="{color}"{stroke}/></g>'
        )
    out.append(
        f'<text x="{LEFT}" y="{h - 4}" font-size="11">0 s</text>'
        f'<text x="{LEFT + W - 60}" y="{h - 4}" font-size="11">{total:.1f} s</text></svg>'
    )
    if len(t.spans) > len(spans):
        out.append(f"<p>Showing the first {len(spans)} of {len(t.spans)} spans.</p>")
    return "XXXX".join(out)

mutants_x_waterfall__mutmut['_mutmut_orig'] = x_waterfall__mutmut_orig # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_1'] = x_waterfall__mutmut_1 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_2'] = x_waterfall__mutmut_2 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_3'] = x_waterfall__mutmut_3 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_4'] = x_waterfall__mutmut_4 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_5'] = x_waterfall__mutmut_5 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_6'] = x_waterfall__mutmut_6 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_7'] = x_waterfall__mutmut_7 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_8'] = x_waterfall__mutmut_8 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_9'] = x_waterfall__mutmut_9 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_10'] = x_waterfall__mutmut_10 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_11'] = x_waterfall__mutmut_11 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_12'] = x_waterfall__mutmut_12 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_13'] = x_waterfall__mutmut_13 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_14'] = x_waterfall__mutmut_14 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_15'] = x_waterfall__mutmut_15 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_16'] = x_waterfall__mutmut_16 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_17'] = x_waterfall__mutmut_17 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_18'] = x_waterfall__mutmut_18 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_19'] = x_waterfall__mutmut_19 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_20'] = x_waterfall__mutmut_20 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_21'] = x_waterfall__mutmut_21 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_22'] = x_waterfall__mutmut_22 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_23'] = x_waterfall__mutmut_23 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_24'] = x_waterfall__mutmut_24 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_25'] = x_waterfall__mutmut_25 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_26'] = x_waterfall__mutmut_26 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_27'] = x_waterfall__mutmut_27 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_28'] = x_waterfall__mutmut_28 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_29'] = x_waterfall__mutmut_29 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_30'] = x_waterfall__mutmut_30 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_31'] = x_waterfall__mutmut_31 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_32'] = x_waterfall__mutmut_32 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_33'] = x_waterfall__mutmut_33 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_34'] = x_waterfall__mutmut_34 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_35'] = x_waterfall__mutmut_35 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_36'] = x_waterfall__mutmut_36 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_37'] = x_waterfall__mutmut_37 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_38'] = x_waterfall__mutmut_38 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_39'] = x_waterfall__mutmut_39 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_40'] = x_waterfall__mutmut_40 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_41'] = x_waterfall__mutmut_41 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_42'] = x_waterfall__mutmut_42 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_43'] = x_waterfall__mutmut_43 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_44'] = x_waterfall__mutmut_44 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_45'] = x_waterfall__mutmut_45 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_46'] = x_waterfall__mutmut_46 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_47'] = x_waterfall__mutmut_47 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_48'] = x_waterfall__mutmut_48 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_49'] = x_waterfall__mutmut_49 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_50'] = x_waterfall__mutmut_50 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_51'] = x_waterfall__mutmut_51 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_52'] = x_waterfall__mutmut_52 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_53'] = x_waterfall__mutmut_53 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_54'] = x_waterfall__mutmut_54 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_55'] = x_waterfall__mutmut_55 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_56'] = x_waterfall__mutmut_56 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_57'] = x_waterfall__mutmut_57 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_58'] = x_waterfall__mutmut_58 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_59'] = x_waterfall__mutmut_59 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_60'] = x_waterfall__mutmut_60 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_61'] = x_waterfall__mutmut_61 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_62'] = x_waterfall__mutmut_62 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_63'] = x_waterfall__mutmut_63 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_64'] = x_waterfall__mutmut_64 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_65'] = x_waterfall__mutmut_65 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_66'] = x_waterfall__mutmut_66 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_67'] = x_waterfall__mutmut_67 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_68'] = x_waterfall__mutmut_68 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_69'] = x_waterfall__mutmut_69 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_70'] = x_waterfall__mutmut_70 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_71'] = x_waterfall__mutmut_71 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_72'] = x_waterfall__mutmut_72 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_73'] = x_waterfall__mutmut_73 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_74'] = x_waterfall__mutmut_74 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_75'] = x_waterfall__mutmut_75 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_76'] = x_waterfall__mutmut_76 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_77'] = x_waterfall__mutmut_77 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_78'] = x_waterfall__mutmut_78 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_79'] = x_waterfall__mutmut_79 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_80'] = x_waterfall__mutmut_80 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_81'] = x_waterfall__mutmut_81 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_82'] = x_waterfall__mutmut_82 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_83'] = x_waterfall__mutmut_83 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_84'] = x_waterfall__mutmut_84 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_85'] = x_waterfall__mutmut_85 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_86'] = x_waterfall__mutmut_86 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_87'] = x_waterfall__mutmut_87 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_88'] = x_waterfall__mutmut_88 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_89'] = x_waterfall__mutmut_89 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_90'] = x_waterfall__mutmut_90 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_91'] = x_waterfall__mutmut_91 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_92'] = x_waterfall__mutmut_92 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_93'] = x_waterfall__mutmut_93 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_94'] = x_waterfall__mutmut_94 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_95'] = x_waterfall__mutmut_95 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_96'] = x_waterfall__mutmut_96 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_97'] = x_waterfall__mutmut_97 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_98'] = x_waterfall__mutmut_98 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_99'] = x_waterfall__mutmut_99 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_100'] = x_waterfall__mutmut_100 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_101'] = x_waterfall__mutmut_101 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_102'] = x_waterfall__mutmut_102 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_103'] = x_waterfall__mutmut_103 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_104'] = x_waterfall__mutmut_104 # type: ignore # mutmut generated
mutants_x_waterfall__mutmut['x_waterfall__mutmut_105'] = x_waterfall__mutmut_105 # type: ignore # mutmut generated
mutants_x__table__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x__table__mutmut)
def _table(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_orig(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_1(head: list[str], rows: list[list[object]]) -> str:
    th = None
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_2(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(None)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_3(head: list[str], rows: list[list[object]]) -> str:
    th = "XXXX".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_4(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(None)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_5(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = None
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_6(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join(None)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_7(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "XXXX".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_8(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) - "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_9(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" - "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_10(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("XX<tr>XX" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_11(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<TR>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_12(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(None) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_13(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "XXXX".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_14(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(None)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_15(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "XX</tr>XX" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def x__table__mutmut_16(head: list[str], rows: list[list[object]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</TR>" for r in rows)
    return f'<div class="wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'

mutants_x__table__mutmut['_mutmut_orig'] = x__table__mutmut_orig # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_1'] = x__table__mutmut_1 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_2'] = x__table__mutmut_2 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_3'] = x__table__mutmut_3 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_4'] = x__table__mutmut_4 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_5'] = x__table__mutmut_5 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_6'] = x__table__mutmut_6 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_7'] = x__table__mutmut_7 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_8'] = x__table__mutmut_8 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_9'] = x__table__mutmut_9 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_10'] = x__table__mutmut_10 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_11'] = x__table__mutmut_11 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_12'] = x__table__mutmut_12 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_13'] = x__table__mutmut_13 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_14'] = x__table__mutmut_14 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_15'] = x__table__mutmut_15 # type: ignore # mutmut generated
mutants_x__table__mutmut['x__table__mutmut_16'] = x__table__mutmut_16 # type: ignore # mutmut generated
mutants_x_render__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_render__mutmut)
def render(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_orig(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_1(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "XXtracefault reportXX",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_2(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "TRACEFAULT REPORT",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_3(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 51,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_4(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = None
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_5(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(None)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_6(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = None
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_7(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(None)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_8(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = None
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_9(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["XXtraces scannedXX", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_10(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["TRACES SCANNED", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_11(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["XXtraces with findingsXX", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_12(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["TRACES WITH FINDINGS", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_13(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary = [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_14(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary -= [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_15(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(None, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_16(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, None)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_17(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_18(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, )] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_19(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 1)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_20(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = None
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_21(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:11]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_22(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = None
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_23(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "XX<h2>Summary</h2>XX",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_24(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_25(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<H2>SUMMARY</H2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_26(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(None, summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_27(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], None),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_28(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_29(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], ),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_30(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["XXwhatXX", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_31(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["WHAT", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_32(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "XXcountXX"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_33(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "COUNT"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_34(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "XX<h2>Top failure clusters</h2>XX",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_35(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_36(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<H2>TOP FAILURE CLUSTERS</H2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_37(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if (crows) and False else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_38(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if (crows) or True else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_39(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(None, crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_40(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], None) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_41(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_42(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], ) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_43(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["XXtracesXX", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_44(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["TRACES", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_45(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "XXtypeXX", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_46(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "TYPE", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_47(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "XXsignatureXX"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_48(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "SIGNATURE"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_49(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "XX<p>No failures found.</p>XX",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_50(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>no failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_51(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<P>NO FAILURES FOUND.</P>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_52(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "XX<h2>Failing traces</h2>XX",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_53(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_54(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<H2>FAILING TRACES</H2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_55(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = None
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_56(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = None
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_57(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(None)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_58(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(None)
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_59(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(None, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_60(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, None)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_61(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_62(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, )}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_63(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 81)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_64(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            None
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_65(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id]) - "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_66(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>" - "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_67(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "XX<ul>XX"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_68(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<UL>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_69(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(None)
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_70(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "XXXX".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_71(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(None)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_72(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(None)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_73(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "XX</ul>XX"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_74(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</UL>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_75(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = None
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_76(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if (m.cost_usd is None) and False else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_77(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if (m.cost_usd is None) or True else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_78(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "XXn/aXX" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_79(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "N/A" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_80(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is not None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_81(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            None
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_82(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens - m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_83(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(None)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_84(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(None)
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_85(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) - "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_86(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(None, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_87(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, None) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_88(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_89(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, ) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_90(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "XX</section>XX")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_91(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</SECTION>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_92(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) >= max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_93(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(None)
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_94(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) + max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_95(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = None
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_96(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(None)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_97(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = "XX XX".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_98(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(None)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_99(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(None)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_100(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(None)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(parts)}
</body>
</html>
"""


def x_render__mutmut_101(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"".join(None)}
</body>
</html>
"""


def x_render__mutmut_102(
    traces: list[Trace],
    findings: dict[str, list[Finding]],
    metrics: dict[str, TraceMetrics],
    clusters: list[Cluster],
    title: str = "tracefault report",
    max_traces: int = 50,
) -> str:
    failing = [t for t in traces if findings.get(t.trace_id)]
    by_type = Counter(f.type for fs in findings.values() for f in fs)
    summary = [["traces scanned", len(traces)], ["traces with findings", len(failing)]]
    summary += [[k, by_type.get(k, 0)] for k in DETECTORS]
    crows = [[c.size, c.type, c.signature] for c in clusters[:10]]
    parts = [
        "<h2>Summary</h2>",
        _table(["what", "count"], summary),
        "<h2>Top failure clusters</h2>",
        _table(["traces", "type", "signature"], crows) if crows else "<p>No failures found.</p>",
        "<h2>Failing traces</h2>",
    ]
    for t in failing[:max_traces]:
        m = metrics[t.trace_id]
        crit = {s.span_id for s in critical_path(t)}
        parts.append(f"<section><h3>Trace <code>{esc(t.trace_id, 80)}</code></h3>")
        parts.append(
            "<ul>"
            + "".join(f"<li><b>{esc(f.type)}</b>: {esc(f.message)}</li>" for f in findings[t.trace_id])
            + "</ul>"
        )
        cost = "n/a" if m.cost_usd is None else f"${m.cost_usd:.4f}"
        parts.append(
            f"<p>{m.spans} spans, {m.errors} errors, {m.retries} retries, "
            f"{m.input_tokens + m.output_tokens} tokens, cost {esc(cost)}, latency {m.latency_s:.2f} s, "
            f"critical path {len(m.critical_path)} spans covering {m.critical_path_s:.2f} s (bold labels).</p>"
        )
        parts.append(waterfall(t, crit) + "</section>")
    if len(failing) > max_traces:
        parts.append(f"<p>{len(failing) - max_traces} more failing traces are not drawn.</p>")
    legend = " ".join(f'<span style="color:{c}">&#9632; {esc(k)}</span>' for k, c in COLORS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<style>
:root {{ --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --line: #d1d9e0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #0d1117; --fg: #e6edf3; --muted: #9aa4ae; --line: #30363d; }} }}
body {{ background: var(--bg); color: var(--fg); font: 15px/1.5 system-ui, sans-serif; margin: 0 auto; max-width: 1200px; padding: 24px 16px; }}
.wrap {{ overflow-x: auto; }} table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th, td {{ border-bottom: 1px solid var(--line); padding: 6px; text-align: left; vertical-align: top; word-break: break-word; }}
svg.wf text {{ fill: var(--fg); font-family: ui-monospace, monospace; }} p {{ color: var(--muted); }}
section {{ border-top: 1px solid var(--line); margin-top: 16px; }}
</style>
</head>
<body>
<h1>{esc(title)}</h1>
<p>Static report. No script runs on this page. Legend: {legend}, red outline = error.</p>
{"XXXX".join(parts)}
</body>
</html>
"""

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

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


def span_text(t: Trace, span_id: str) -> str:
    tools = t.tools()
    idx = next((i for i, s in enumerate(tools) if s.span_id == span_id), None)
    s = next((x for x in t.spans if x.span_id == span_id), None)
    recent = [
        x.tool_name or x.name for x in (tools[max(0, idx - 2) : idx + 1] if idx is not None else tools[-3:])
    ]
    what = (s.error or str(s.attrs.get("gen_ai.tool.call.arguments", ""))) if s else ""
    return f"{what[:200]} | recent tools: {', '.join(recent)}"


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


def purity(assign: list[int], gold: list[str]) -> float:
    by: dict[int, Counter[str]] = {}
    for a, g in zip(assign, gold, strict=True):
        by.setdefault(a, Counter())[g] += 1
    return sum(max(c.values()) for c in by.values()) / len(gold)


def _cos(a: list[float], b: list[float]) -> float:
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b, strict=True)) / (na * nb) if na and nb else 0.0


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


def compare(its: list[dict[str, Any]], vectors: list[list[float]]) -> dict[str, Any]:
    gold = [i["gold"] for i in its]
    sigs = sorted({i["signature"] for i in its})
    sig_assign = [sigs.index(i["signature"]) for i in its]
    k = len(sigs)
    n = len(its)
    types = sorted({i["type"] for i in its})
    type_assign = [types.index(i["type"]) for i in its]

    def pur(assign: list[int]) -> dict[str, Any]:
        return rate(round(purity(assign, gold) * n), n)

    singles = sum(c == 1 for c in Counter(sig_assign).values())
    return {
        "n": n,
        "k": k,
        "gold": dict(Counter(gold)),
        "signature": {"purity": pur(sig_assign), "clusters": k, "singleton_clusters": singles},
        "embedding": {"purity": pur(agglomerate(vectors, k)), "clusters": k},
        # Coarse settings: with k near n, purity is high for any method. These are the informative rows.
        "coarse": {
            "by_detector_type": {"clusters": len(types), "purity": pur(type_assign)},
            "embedding_same_k_as_types": {
                "clusters": len(types),
                "purity": pur(agglomerate(vectors, len(types))),
            },
            "embedding_at_10": {"clusters": min(10, n), "purity": pur(agglomerate(vectors, min(10, n)))},
        },
    }

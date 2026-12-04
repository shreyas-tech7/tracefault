"""Embedding clustering versus signature clustering on the labeled runs. Runs in Actions only.

Embeds the text of each finding with a small FastEmbed model, clusters with the same k as the
signature clusters, and writes purity for both to results/embed-compare.json. The model's source
repo and its Hub revision are recorded, because the download is not pinned by fastembed itself.
"""

import datetime as dt
import json
import sys
import urllib.request
from pathlib import Path

import fastembed
from fastembed import TextEmbedding

from tracefault import embedcmp, public, realeval
from tracefault.cli import _record_traces
from tracefault.detect import load_thresholds


def main(req_path: str, out_path: str) -> None:
    req = json.load(open(req_path))
    root = Path(".")
    cases = realeval.load_cases(root / "evals" / "cases.jsonl")
    traces = {t.trace_id: t for t in _record_traces(root)}
    traces |= {t.trace_id: t for t in public.load_sample(root / "data" / "public" / "sample.jsonl.gz")}
    th = load_thresholds()
    its = embedcmp.items(traces, cases, th)
    model = TextEmbedding(model_name=req["model"])
    vectors = [list(map(float, v)) for v in model.embed([i["text"] for i in its])]
    src = next(m for m in TextEmbedding.list_supported_models() if m["model"] == req["model"])
    repo = src["sources"].get("hf")
    sha = None
    if repo:
        info = json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{repo}", timeout=60))  # noqa: S310
        sha = info.get("sha")
    res = embedcmp.compare(its, vectors)
    res["meta"] = {
        "date": dt.date.today().isoformat(),
        "embed_id": req["embed_id"],
        "model": req["model"],
        "hf_repo": repo,
        "hf_revision": sha,
        "fastembed": fastembed.__version__,
        "dim": len(vectors[0]) if vectors else 0,
        "labels": "evals/cases.jsonl",
        "note": "same number of clusters for both methods; embedding text omits the detector name",
    }
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(res, indent=2, sort_keys=True) + "\n")
    print(json.dumps(res["signature"]["purity"]), json.dumps(res["embedding"]["purity"]))


if __name__ == "__main__":
    main(*sys.argv[1:3])

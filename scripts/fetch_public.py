"""Fetch a seeded sample of a public trajectory dataset. Runs in Actions, never in tests.

Reads the pinned revision (the commit sha the Hub reports), samples rows with a fixed seed,
caps long strings and long turn lists, and writes a compact gzipped JSON Lines file plus
`meta.json` with the dataset, revision, license and column names. Downloaded text is data only.
"""

import gzip
import json
import random
import sys
import urllib.request
from pathlib import Path

import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download


def shrink(x, max_str, max_turns, depth=0):
    if isinstance(x, str):
        return x if len(x) <= max_str else x[:max_str] + f"...[cut {len(x) - max_str}]"
    if isinstance(x, list):
        return [shrink(v, max_str, max_turns, depth + 1) for v in x[:max_turns]]
    if isinstance(x, dict):
        return {k: shrink(v, max_str, max_turns, depth + 1) for k, v in x.items()}
    return x


def main(req_path, out_dir):
    req = json.load(open(req_path))
    api = f"https://huggingface.co/api/datasets/{req['dataset']}"
    info = json.load(urllib.request.urlopen(api, timeout=60))  # noqa: S310
    sha = info["sha"]
    card = info.get("cardData") or {}
    files = sorted(s["rfilename"] for s in info["siblings"] if s["rfilename"].endswith(".parquet"))
    files = [f for f in files if req["split_glob"] in f]
    rows = []
    rng = random.Random(req["seed"])
    for f in files:
        p = hf_hub_download(req["dataset"], f, repo_type="dataset", revision=sha)
        t = pq.ParquetFile(p)
        for i in range(t.num_row_groups):
            rows += t.read_row_group(i).to_pylist()
        if len(rows) > 3000:
            break
    rng.shuffle(rows)
    sample = rows[: req["sample"]]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with gzip.open(out / "sample.jsonl.gz", "wt") as f:
        for r in sample:
            f.write(
                json.dumps(shrink(r, req["max_str"], req["max_turns"]), sort_keys=True, default=str) + "\n"
            )
    meta = {
        "dataset": req["dataset"],
        "revision": sha,
        "license": card.get("license"),
        "columns": list(sample[0].keys()) if sample else [],
        "rows_read": len(rows),
        "sampled": len(sample),
        "seed": req["seed"],
        "files": files,
        "cap": {"max_str": req["max_str"], "max_turns": req["max_turns"]},
    }
    (out / "meta.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta))


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))

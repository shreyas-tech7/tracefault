"""Run the agent over seeded tasks (record) or from the cache alone (replay), and merge shards.

`record/request.json` describes a run: models, task count, seed, limits, shard count.
One shard of one model runs in one Actions job. `merge` joins the shard outputs into
`results/record/<run_id>/` as gzipped JSON Lines plus a `meta.json` with model tags and digests.
"""

from __future__ import annotations

import gzip
import json
import re
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any

from .agent import SYSTEMS, CachedChat, OllamaChat, make_tasks, run_task
from .convert import to_jsonl

BASE_TIME = 1_800_000_000.0
DEFAULT = {
    "run_id": "dev",
    "models": [],
    "tasks": 150,
    "seed": 7,
    "ctx": 4096,
    "budget": 6000,
    "timeout_s": 30.0,
    "max_steps": 8,
    "num_predict": 200,
    "shards": 1,
    "prompt": "terse",
    "mix": "single",
    "sticky_p": 0.25,
}


def slug(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("-")


def load_request(path: str | Path) -> dict[str, Any]:
    return {**DEFAULT, **json.loads(Path(path).read_text())}


def options(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def model_digest(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def run_shard(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, host) if mode == "record" else None
    chat = CachedChat(inner, cpath, mode, model, opts)
    tasks = make_tasks(req["seed"], req["tasks"], req["mix"], req["sticky_p"])
    traces = []
    try:
        for i in range(shard, len(tasks), req["shards"]):
            chat.scope = tasks[i].id
            traces.append(
                run_task(chat, tasks[i], model=model, ctx=req["ctx"], budget=req["budget"],
                         timeout_s=req["timeout_s"], t0=BASE_TIME + i * 1000.0, max_steps=req["max_steps"],
                         system=SYSTEMS[req["prompt"]])
            )  # fmt: skip
    finally:
        if mode == "record":
            chat.save()  # keep every reply recorded so far, even if a call raised
    (out / f"traces-{s}-{shard}.jsonl").write_text(to_jsonl(traces))
    meta = {
        "model": model,
        "digest": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def _own(src: Path, kind: str, s: str, ext: str) -> list[Path]:
    """Shard files of exactly this model slug. A plain `kind-slug-*` glob would also match a model whose
    slug starts with this one, such as `qwen2.5:3b-instruct` next to `qwen2.5:3b`."""
    pat = re.compile(rf"{kind}-{re.escape(s)}-\d+\.{re.escape(ext)}")
    return sorted(q for q in src.rglob(f"{kind}-{s}-*.{ext}") if pat.fullmatch(q.name))


def merge(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in _own(src, "traces", s, "jsonl"):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in _own(src, "cache", s, "jsonl.gz"):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in _own(src, "meta", s, "json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta

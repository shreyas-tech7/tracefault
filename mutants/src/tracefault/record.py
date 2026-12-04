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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
mutants_x_slug__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_slug__mutmut)
def slug(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("-")


def x_slug__mutmut_orig(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("-")


def x_slug__mutmut_1(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", model.lower()).strip(None)


def x_slug__mutmut_2(model: str) -> str:
    return re.sub(None, "-", model.lower()).strip("-")


def x_slug__mutmut_3(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", None, model.lower()).strip("-")


def x_slug__mutmut_4(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", None).strip("-")


def x_slug__mutmut_5(model: str) -> str:
    return re.sub("-", model.lower()).strip("-")


def x_slug__mutmut_6(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", model.lower()).strip("-")


def x_slug__mutmut_7(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", ).strip("-")


def x_slug__mutmut_8(model: str) -> str:
    return re.sub(r"XX[^a-z0-9]+XX", "-", model.lower()).strip("-")


def x_slug__mutmut_9(model: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "-", model.lower()).strip("-")


def x_slug__mutmut_10(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "XX-XX", model.lower()).strip("-")


def x_slug__mutmut_11(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", model.upper()).strip("-")


def x_slug__mutmut_12(model: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", model.lower()).strip("XX-XX")

mutants_x_slug__mutmut['_mutmut_orig'] = x_slug__mutmut_orig # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_1'] = x_slug__mutmut_1 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_2'] = x_slug__mutmut_2 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_3'] = x_slug__mutmut_3 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_4'] = x_slug__mutmut_4 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_5'] = x_slug__mutmut_5 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_6'] = x_slug__mutmut_6 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_7'] = x_slug__mutmut_7 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_8'] = x_slug__mutmut_8 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_9'] = x_slug__mutmut_9 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_10'] = x_slug__mutmut_10 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_11'] = x_slug__mutmut_11 # type: ignore # mutmut generated
mutants_x_slug__mutmut['x_slug__mutmut_12'] = x_slug__mutmut_12 # type: ignore # mutmut generated
mutants_x_load_request__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_load_request__mutmut)
def load_request(path: str | Path) -> dict[str, Any]:
    return {**DEFAULT, **json.loads(Path(path).read_text())}


def x_load_request__mutmut_orig(path: str | Path) -> dict[str, Any]:
    return {**DEFAULT, **json.loads(Path(path).read_text())}


def x_load_request__mutmut_1(path: str | Path) -> dict[str, Any]:
    return {**DEFAULT, **json.loads(None)}


def x_load_request__mutmut_2(path: str | Path) -> dict[str, Any]:
    return {**DEFAULT, **json.loads(Path(None).read_text())}

mutants_x_load_request__mutmut['_mutmut_orig'] = x_load_request__mutmut_orig # type: ignore # mutmut generated
mutants_x_load_request__mutmut['x_load_request__mutmut_1'] = x_load_request__mutmut_1 # type: ignore # mutmut generated
mutants_x_load_request__mutmut['x_load_request__mutmut_2'] = x_load_request__mutmut_2 # type: ignore # mutmut generated
mutants_x_options__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_options__mutmut)
def options(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_orig(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_1(req: dict[str, Any]) -> dict[str, Any]:
    return {"XXtemperatureXX": 0, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_2(req: dict[str, Any]) -> dict[str, Any]:
    return {"TEMPERATURE": 0, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_3(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 1, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_4(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "XXseedXX": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_5(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "SEED": req["seed"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_6(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["XXseedXX"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_7(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["SEED"], "num_ctx": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_8(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "XXnum_ctxXX": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_9(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "NUM_CTX": req["ctx"], "num_predict": req["num_predict"]}


def x_options__mutmut_10(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["XXctxXX"], "num_predict": req["num_predict"]}


def x_options__mutmut_11(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["CTX"], "num_predict": req["num_predict"]}


def x_options__mutmut_12(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["ctx"], "XXnum_predictXX": req["num_predict"]}


def x_options__mutmut_13(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["ctx"], "NUM_PREDICT": req["num_predict"]}


def x_options__mutmut_14(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["XXnum_predictXX"]}


def x_options__mutmut_15(req: dict[str, Any]) -> dict[str, Any]:
    return {"temperature": 0, "seed": req["seed"], "num_ctx": req["ctx"], "num_predict": req["NUM_PREDICT"]}

mutants_x_options__mutmut['_mutmut_orig'] = x_options__mutmut_orig # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_1'] = x_options__mutmut_1 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_2'] = x_options__mutmut_2 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_3'] = x_options__mutmut_3 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_4'] = x_options__mutmut_4 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_5'] = x_options__mutmut_5 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_6'] = x_options__mutmut_6 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_7'] = x_options__mutmut_7 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_8'] = x_options__mutmut_8 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_9'] = x_options__mutmut_9 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_10'] = x_options__mutmut_10 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_11'] = x_options__mutmut_11 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_12'] = x_options__mutmut_12 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_13'] = x_options__mutmut_13 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_14'] = x_options__mutmut_14 # type: ignore # mutmut generated
mutants_x_options__mutmut['x_options__mutmut_15'] = x_options__mutmut_15 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_model_digest__mutmut)
def model_digest(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_orig(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_1(model: str, host: str) -> str:
    with urllib.request.urlopen(None, timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_2(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=None) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_3(model: str, host: str) -> str:
    with urllib.request.urlopen(timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_4(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", ) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_5(model: str, host: str) -> str:
    with urllib.request.urlopen(host - "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_6(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "XX/api/tagsXX", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_7(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/API/TAGS", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_8(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=31) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_9(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get(None, []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_10(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", None):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_11(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get([]):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_12(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", ):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_13(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(None).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_14(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("XXmodelsXX", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_15(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("MODELS", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_16(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model and m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_17(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get(None) == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_18(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("XXnameXX") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_19(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("NAME") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_20(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") != model or m.get("model") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_21(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get(None) == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_22(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("XXmodelXX") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_23(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("MODEL") == model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_24(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") != model:
                return str(m.get("digest", ""))
    return ""


def x_model_digest__mutmut_25(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(None)
    return ""


def x_model_digest__mutmut_26(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get(None, ""))
    return ""


def x_model_digest__mutmut_27(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", None))
    return ""


def x_model_digest__mutmut_28(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get(""))
    return ""


def x_model_digest__mutmut_29(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ))
    return ""


def x_model_digest__mutmut_30(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("XXdigestXX", ""))
    return ""


def x_model_digest__mutmut_31(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("DIGEST", ""))
    return ""


def x_model_digest__mutmut_32(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", "XXXX"))
    return ""


def x_model_digest__mutmut_33(model: str, host: str) -> str:
    with urllib.request.urlopen(host + "/api/tags", timeout=30) as r:  # noqa: S310  fixed local http host
        for m in json.loads(r.read()).get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return str(m.get("digest", ""))
    return "XXXX"

mutants_x_model_digest__mutmut['_mutmut_orig'] = x_model_digest__mutmut_orig # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_1'] = x_model_digest__mutmut_1 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_2'] = x_model_digest__mutmut_2 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_3'] = x_model_digest__mutmut_3 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_4'] = x_model_digest__mutmut_4 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_5'] = x_model_digest__mutmut_5 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_6'] = x_model_digest__mutmut_6 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_7'] = x_model_digest__mutmut_7 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_8'] = x_model_digest__mutmut_8 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_9'] = x_model_digest__mutmut_9 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_10'] = x_model_digest__mutmut_10 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_11'] = x_model_digest__mutmut_11 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_12'] = x_model_digest__mutmut_12 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_13'] = x_model_digest__mutmut_13 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_14'] = x_model_digest__mutmut_14 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_15'] = x_model_digest__mutmut_15 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_16'] = x_model_digest__mutmut_16 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_17'] = x_model_digest__mutmut_17 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_18'] = x_model_digest__mutmut_18 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_19'] = x_model_digest__mutmut_19 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_20'] = x_model_digest__mutmut_20 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_21'] = x_model_digest__mutmut_21 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_22'] = x_model_digest__mutmut_22 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_23'] = x_model_digest__mutmut_23 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_24'] = x_model_digest__mutmut_24 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_25'] = x_model_digest__mutmut_25 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_26'] = x_model_digest__mutmut_26 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_27'] = x_model_digest__mutmut_27 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_28'] = x_model_digest__mutmut_28 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_29'] = x_model_digest__mutmut_29 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_30'] = x_model_digest__mutmut_30 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_31'] = x_model_digest__mutmut_31 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_32'] = x_model_digest__mutmut_32 # type: ignore # mutmut generated
mutants_x_model_digest__mutmut['x_model_digest__mutmut_33'] = x_model_digest__mutmut_33 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_run_shard__mutmut)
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


def x_run_shard__mutmut_orig(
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


def x_run_shard__mutmut_1(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "XXrecordXX", cache: str | Path | None = None,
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


def x_run_shard__mutmut_2(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "RECORD", cache: str | Path | None = None,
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


def x_run_shard__mutmut_3(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "XXhttp://127.0.0.1:11434XX",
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


def x_run_shard__mutmut_4(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "HTTP://127.0.0.1:11434",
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


def x_run_shard__mutmut_5(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = None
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


def x_run_shard__mutmut_6(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(None)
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


def x_run_shard__mutmut_7(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=None, exist_ok=True)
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


def x_run_shard__mutmut_8(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=None)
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


def x_run_shard__mutmut_9(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(exist_ok=True)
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


def x_run_shard__mutmut_10(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, )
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


def x_run_shard__mutmut_11(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=False, exist_ok=True)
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


def x_run_shard__mutmut_12(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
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


def x_run_shard__mutmut_13(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = None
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


def x_run_shard__mutmut_14(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(None)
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


def x_run_shard__mutmut_15(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = None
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


def x_run_shard__mutmut_16(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(None)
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


def x_run_shard__mutmut_17(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = None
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


def x_run_shard__mutmut_18(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if (cache) and False else out / f"cache-{s}-{shard}.jsonl.gz"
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


def x_run_shard__mutmut_19(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if (cache) or True else out / f"cache-{s}-{shard}.jsonl.gz"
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


def x_run_shard__mutmut_20(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(None) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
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


def x_run_shard__mutmut_21(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out * f"cache-{s}-{shard}.jsonl.gz"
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


def x_run_shard__mutmut_22(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = None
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


def x_run_shard__mutmut_23(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, host) if (mode == "record") and False else None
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


def x_run_shard__mutmut_24(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, host) if (mode == "record") or True else None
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


def x_run_shard__mutmut_25(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(None, opts, host) if mode == "record" else None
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


def x_run_shard__mutmut_26(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, None, host) if mode == "record" else None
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


def x_run_shard__mutmut_27(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, None) if mode == "record" else None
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


def x_run_shard__mutmut_28(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(opts, host) if mode == "record" else None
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


def x_run_shard__mutmut_29(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, host) if mode == "record" else None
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


def x_run_shard__mutmut_30(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, ) if mode == "record" else None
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


def x_run_shard__mutmut_31(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, host) if mode != "record" else None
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


def x_run_shard__mutmut_32(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, host) if mode == "XXrecordXX" else None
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


def x_run_shard__mutmut_33(
    req: dict[str, Any], model: str, shard: int, out: str | Path, mode: str = "record", cache: str | Path | None = None,
    host: str = "http://127.0.0.1:11434",
) -> dict[str, Any]:  # fmt: skip
    """Run tasks `shard, shard+shards, ...` for one model. Writes traces, cache and a small meta file."""
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    s = slug(model)
    opts = options(req)
    cpath = Path(cache) if cache else out / f"cache-{s}-{shard}.jsonl.gz"
    inner = OllamaChat(model, opts, host) if mode == "RECORD" else None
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


def x_run_shard__mutmut_34(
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
    chat = None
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


def x_run_shard__mutmut_35(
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
    chat = CachedChat(None, cpath, mode, model, opts)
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


def x_run_shard__mutmut_36(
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
    chat = CachedChat(inner, None, mode, model, opts)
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


def x_run_shard__mutmut_37(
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
    chat = CachedChat(inner, cpath, None, model, opts)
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


def x_run_shard__mutmut_38(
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
    chat = CachedChat(inner, cpath, mode, None, opts)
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


def x_run_shard__mutmut_39(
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
    chat = CachedChat(inner, cpath, mode, model, None)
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


def x_run_shard__mutmut_40(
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
    chat = CachedChat(cpath, mode, model, opts)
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


def x_run_shard__mutmut_41(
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
    chat = CachedChat(inner, mode, model, opts)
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


def x_run_shard__mutmut_42(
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
    chat = CachedChat(inner, cpath, model, opts)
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


def x_run_shard__mutmut_43(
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
    chat = CachedChat(inner, cpath, mode, opts)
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


def x_run_shard__mutmut_44(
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
    chat = CachedChat(inner, cpath, mode, model, )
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


def x_run_shard__mutmut_45(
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
    tasks = None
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


def x_run_shard__mutmut_46(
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
    tasks = make_tasks(None, req["tasks"], req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_47(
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
    tasks = make_tasks(req["seed"], None, req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_48(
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
    tasks = make_tasks(req["seed"], req["tasks"], None, req["sticky_p"])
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


def x_run_shard__mutmut_49(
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
    tasks = make_tasks(req["seed"], req["tasks"], req["mix"], None)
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


def x_run_shard__mutmut_50(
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
    tasks = make_tasks(req["tasks"], req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_51(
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
    tasks = make_tasks(req["seed"], req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_52(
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
    tasks = make_tasks(req["seed"], req["tasks"], req["sticky_p"])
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


def x_run_shard__mutmut_53(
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
    tasks = make_tasks(req["seed"], req["tasks"], req["mix"], )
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


def x_run_shard__mutmut_54(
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
    tasks = make_tasks(req["XXseedXX"], req["tasks"], req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_55(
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
    tasks = make_tasks(req["SEED"], req["tasks"], req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_56(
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
    tasks = make_tasks(req["seed"], req["XXtasksXX"], req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_57(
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
    tasks = make_tasks(req["seed"], req["TASKS"], req["mix"], req["sticky_p"])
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


def x_run_shard__mutmut_58(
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
    tasks = make_tasks(req["seed"], req["tasks"], req["XXmixXX"], req["sticky_p"])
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


def x_run_shard__mutmut_59(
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
    tasks = make_tasks(req["seed"], req["tasks"], req["MIX"], req["sticky_p"])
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


def x_run_shard__mutmut_60(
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
    tasks = make_tasks(req["seed"], req["tasks"], req["mix"], req["XXsticky_pXX"])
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


def x_run_shard__mutmut_61(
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
    tasks = make_tasks(req["seed"], req["tasks"], req["mix"], req["STICKY_P"])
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


def x_run_shard__mutmut_62(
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
    traces = None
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


def x_run_shard__mutmut_63(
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
        for i in range(None, len(tasks), req["shards"]):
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


def x_run_shard__mutmut_64(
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
        for i in range(shard, None, req["shards"]):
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


def x_run_shard__mutmut_65(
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
        for i in range(shard, len(tasks), None):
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


def x_run_shard__mutmut_66(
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
        for i in range(len(tasks), req["shards"]):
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


def x_run_shard__mutmut_67(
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
        for i in range(shard, req["shards"]):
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


def x_run_shard__mutmut_68(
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
        for i in range(shard, len(tasks), ):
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


def x_run_shard__mutmut_69(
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
        for i in range(shard, len(tasks), req["XXshardsXX"]):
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


def x_run_shard__mutmut_70(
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
        for i in range(shard, len(tasks), req["SHARDS"]):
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


def x_run_shard__mutmut_71(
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
            chat.scope = None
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


def x_run_shard__mutmut_72(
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
                None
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


def x_run_shard__mutmut_73(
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
                run_task(None, tasks[i], model=model, ctx=req["ctx"], budget=req["budget"],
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


def x_run_shard__mutmut_74(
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
                run_task(chat, None, model=model, ctx=req["ctx"], budget=req["budget"],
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


def x_run_shard__mutmut_75(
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
                run_task(chat, tasks[i], model=None, ctx=req["ctx"], budget=req["budget"],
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


def x_run_shard__mutmut_76(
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
                run_task(chat, tasks[i], model=model, ctx=None, budget=req["budget"],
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


def x_run_shard__mutmut_77(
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
                run_task(chat, tasks[i], model=model, ctx=req["ctx"], budget=None,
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


def x_run_shard__mutmut_78(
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
                         timeout_s=None, t0=BASE_TIME + i * 1000.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_79(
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
                         timeout_s=req["timeout_s"], t0=None, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_80(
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
                         timeout_s=req["timeout_s"], t0=BASE_TIME + i * 1000.0, max_steps=None,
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


def x_run_shard__mutmut_81(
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
                         system=None)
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


def x_run_shard__mutmut_82(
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
                run_task(tasks[i], model=model, ctx=req["ctx"], budget=req["budget"],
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


def x_run_shard__mutmut_83(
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
                run_task(chat, model=model, ctx=req["ctx"], budget=req["budget"],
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


def x_run_shard__mutmut_84(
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
                run_task(chat, tasks[i], ctx=req["ctx"], budget=req["budget"],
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


def x_run_shard__mutmut_85(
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
                run_task(chat, tasks[i], model=model, budget=req["budget"],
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


def x_run_shard__mutmut_86(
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
                run_task(chat, tasks[i], model=model, ctx=req["ctx"], timeout_s=req["timeout_s"], t0=BASE_TIME + i * 1000.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_87(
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
                         t0=BASE_TIME + i * 1000.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_88(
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
                         timeout_s=req["timeout_s"], max_steps=req["max_steps"],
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


def x_run_shard__mutmut_89(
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
                         timeout_s=req["timeout_s"], t0=BASE_TIME + i * 1000.0, system=SYSTEMS[req["prompt"]])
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


def x_run_shard__mutmut_90(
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
                         )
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


def x_run_shard__mutmut_91(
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
                run_task(chat, tasks[i], model=model, ctx=req["XXctxXX"], budget=req["budget"],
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


def x_run_shard__mutmut_92(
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
                run_task(chat, tasks[i], model=model, ctx=req["CTX"], budget=req["budget"],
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


def x_run_shard__mutmut_93(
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
                run_task(chat, tasks[i], model=model, ctx=req["ctx"], budget=req["XXbudgetXX"],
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


def x_run_shard__mutmut_94(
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
                run_task(chat, tasks[i], model=model, ctx=req["ctx"], budget=req["BUDGET"],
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


def x_run_shard__mutmut_95(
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
                         timeout_s=req["XXtimeout_sXX"], t0=BASE_TIME + i * 1000.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_96(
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
                         timeout_s=req["TIMEOUT_S"], t0=BASE_TIME + i * 1000.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_97(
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
                         timeout_s=req["timeout_s"], t0=BASE_TIME - i * 1000.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_98(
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
                         timeout_s=req["timeout_s"], t0=BASE_TIME + i / 1000.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_99(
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
                         timeout_s=req["timeout_s"], t0=BASE_TIME + i * 1001.0, max_steps=req["max_steps"],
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


def x_run_shard__mutmut_100(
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
                         timeout_s=req["timeout_s"], t0=BASE_TIME + i * 1000.0, max_steps=req["XXmax_stepsXX"],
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


def x_run_shard__mutmut_101(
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
                         timeout_s=req["timeout_s"], t0=BASE_TIME + i * 1000.0, max_steps=req["MAX_STEPS"],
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


def x_run_shard__mutmut_102(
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
                         system=SYSTEMS[req["XXpromptXX"]])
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


def x_run_shard__mutmut_103(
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
                         system=SYSTEMS[req["PROMPT"]])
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


def x_run_shard__mutmut_104(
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
        if mode != "record":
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


def x_run_shard__mutmut_105(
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
        if mode == "XXrecordXX":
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


def x_run_shard__mutmut_106(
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
        if mode == "RECORD":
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


def x_run_shard__mutmut_107(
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
    (out / f"traces-{s}-{shard}.jsonl").write_text(None)
    meta = {
        "model": model,
        "digest": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_108(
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
    (out * f"traces-{s}-{shard}.jsonl").write_text(to_jsonl(traces))
    meta = {
        "model": model,
        "digest": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_109(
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
    (out / f"traces-{s}-{shard}.jsonl").write_text(to_jsonl(None))
    meta = {
        "model": model,
        "digest": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_110(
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
    meta = None
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_111(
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
        "XXmodelXX": model,
        "digest": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_112(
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
        "MODEL": model,
        "digest": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_113(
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
        "XXdigestXX": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_114(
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
        "DIGEST": model_digest(model, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_115(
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
        "digest": model_digest(model, host) if (mode == "record") and False else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_116(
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
        "digest": model_digest(model, host) if (mode == "record") or True else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_117(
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
        "digest": model_digest(None, host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_118(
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
        "digest": model_digest(model, None) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_119(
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
        "digest": model_digest(host) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_120(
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
        "digest": model_digest(model, ) if mode == "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_121(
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
        "digest": model_digest(model, host) if mode != "record" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_122(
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
        "digest": model_digest(model, host) if mode == "XXrecordXX" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_123(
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
        "digest": model_digest(model, host) if mode == "RECORD" else "",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_124(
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
        "digest": model_digest(model, host) if mode == "record" else "XXXX",
        "shard": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_125(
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
        "XXshardXX": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_126(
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
        "SHARD": shard,
        "traces": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_127(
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
        "XXtracesXX": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_128(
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
        "TRACES": len(traces),
        "options": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_129(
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
        "XXoptionsXX": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_130(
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
        "OPTIONS": opts,
    }
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_131(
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
    (out / f"meta-{s}-{shard}.json").write_text(None)
    return meta


def x_run_shard__mutmut_132(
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
    (out * f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=1))
    return meta


def x_run_shard__mutmut_133(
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
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(None, indent=1))
    return meta


def x_run_shard__mutmut_134(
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
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=None))
    return meta


def x_run_shard__mutmut_135(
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
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(indent=1))
    return meta


def x_run_shard__mutmut_136(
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
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, ))
    return meta


def x_run_shard__mutmut_137(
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
    (out / f"meta-{s}-{shard}.json").write_text(json.dumps(meta, indent=2))
    return meta

mutants_x_run_shard__mutmut['_mutmut_orig'] = x_run_shard__mutmut_orig # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_1'] = x_run_shard__mutmut_1 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_2'] = x_run_shard__mutmut_2 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_3'] = x_run_shard__mutmut_3 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_4'] = x_run_shard__mutmut_4 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_5'] = x_run_shard__mutmut_5 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_6'] = x_run_shard__mutmut_6 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_7'] = x_run_shard__mutmut_7 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_8'] = x_run_shard__mutmut_8 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_9'] = x_run_shard__mutmut_9 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_10'] = x_run_shard__mutmut_10 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_11'] = x_run_shard__mutmut_11 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_12'] = x_run_shard__mutmut_12 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_13'] = x_run_shard__mutmut_13 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_14'] = x_run_shard__mutmut_14 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_15'] = x_run_shard__mutmut_15 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_16'] = x_run_shard__mutmut_16 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_17'] = x_run_shard__mutmut_17 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_18'] = x_run_shard__mutmut_18 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_19'] = x_run_shard__mutmut_19 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_20'] = x_run_shard__mutmut_20 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_21'] = x_run_shard__mutmut_21 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_22'] = x_run_shard__mutmut_22 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_23'] = x_run_shard__mutmut_23 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_24'] = x_run_shard__mutmut_24 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_25'] = x_run_shard__mutmut_25 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_26'] = x_run_shard__mutmut_26 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_27'] = x_run_shard__mutmut_27 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_28'] = x_run_shard__mutmut_28 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_29'] = x_run_shard__mutmut_29 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_30'] = x_run_shard__mutmut_30 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_31'] = x_run_shard__mutmut_31 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_32'] = x_run_shard__mutmut_32 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_33'] = x_run_shard__mutmut_33 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_34'] = x_run_shard__mutmut_34 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_35'] = x_run_shard__mutmut_35 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_36'] = x_run_shard__mutmut_36 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_37'] = x_run_shard__mutmut_37 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_38'] = x_run_shard__mutmut_38 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_39'] = x_run_shard__mutmut_39 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_40'] = x_run_shard__mutmut_40 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_41'] = x_run_shard__mutmut_41 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_42'] = x_run_shard__mutmut_42 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_43'] = x_run_shard__mutmut_43 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_44'] = x_run_shard__mutmut_44 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_45'] = x_run_shard__mutmut_45 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_46'] = x_run_shard__mutmut_46 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_47'] = x_run_shard__mutmut_47 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_48'] = x_run_shard__mutmut_48 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_49'] = x_run_shard__mutmut_49 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_50'] = x_run_shard__mutmut_50 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_51'] = x_run_shard__mutmut_51 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_52'] = x_run_shard__mutmut_52 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_53'] = x_run_shard__mutmut_53 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_54'] = x_run_shard__mutmut_54 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_55'] = x_run_shard__mutmut_55 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_56'] = x_run_shard__mutmut_56 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_57'] = x_run_shard__mutmut_57 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_58'] = x_run_shard__mutmut_58 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_59'] = x_run_shard__mutmut_59 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_60'] = x_run_shard__mutmut_60 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_61'] = x_run_shard__mutmut_61 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_62'] = x_run_shard__mutmut_62 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_63'] = x_run_shard__mutmut_63 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_64'] = x_run_shard__mutmut_64 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_65'] = x_run_shard__mutmut_65 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_66'] = x_run_shard__mutmut_66 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_67'] = x_run_shard__mutmut_67 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_68'] = x_run_shard__mutmut_68 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_69'] = x_run_shard__mutmut_69 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_70'] = x_run_shard__mutmut_70 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_71'] = x_run_shard__mutmut_71 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_72'] = x_run_shard__mutmut_72 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_73'] = x_run_shard__mutmut_73 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_74'] = x_run_shard__mutmut_74 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_75'] = x_run_shard__mutmut_75 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_76'] = x_run_shard__mutmut_76 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_77'] = x_run_shard__mutmut_77 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_78'] = x_run_shard__mutmut_78 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_79'] = x_run_shard__mutmut_79 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_80'] = x_run_shard__mutmut_80 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_81'] = x_run_shard__mutmut_81 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_82'] = x_run_shard__mutmut_82 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_83'] = x_run_shard__mutmut_83 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_84'] = x_run_shard__mutmut_84 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_85'] = x_run_shard__mutmut_85 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_86'] = x_run_shard__mutmut_86 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_87'] = x_run_shard__mutmut_87 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_88'] = x_run_shard__mutmut_88 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_89'] = x_run_shard__mutmut_89 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_90'] = x_run_shard__mutmut_90 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_91'] = x_run_shard__mutmut_91 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_92'] = x_run_shard__mutmut_92 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_93'] = x_run_shard__mutmut_93 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_94'] = x_run_shard__mutmut_94 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_95'] = x_run_shard__mutmut_95 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_96'] = x_run_shard__mutmut_96 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_97'] = x_run_shard__mutmut_97 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_98'] = x_run_shard__mutmut_98 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_99'] = x_run_shard__mutmut_99 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_100'] = x_run_shard__mutmut_100 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_101'] = x_run_shard__mutmut_101 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_102'] = x_run_shard__mutmut_102 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_103'] = x_run_shard__mutmut_103 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_104'] = x_run_shard__mutmut_104 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_105'] = x_run_shard__mutmut_105 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_106'] = x_run_shard__mutmut_106 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_107'] = x_run_shard__mutmut_107 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_108'] = x_run_shard__mutmut_108 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_109'] = x_run_shard__mutmut_109 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_110'] = x_run_shard__mutmut_110 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_111'] = x_run_shard__mutmut_111 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_112'] = x_run_shard__mutmut_112 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_113'] = x_run_shard__mutmut_113 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_114'] = x_run_shard__mutmut_114 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_115'] = x_run_shard__mutmut_115 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_116'] = x_run_shard__mutmut_116 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_117'] = x_run_shard__mutmut_117 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_118'] = x_run_shard__mutmut_118 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_119'] = x_run_shard__mutmut_119 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_120'] = x_run_shard__mutmut_120 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_121'] = x_run_shard__mutmut_121 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_122'] = x_run_shard__mutmut_122 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_123'] = x_run_shard__mutmut_123 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_124'] = x_run_shard__mutmut_124 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_125'] = x_run_shard__mutmut_125 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_126'] = x_run_shard__mutmut_126 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_127'] = x_run_shard__mutmut_127 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_128'] = x_run_shard__mutmut_128 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_129'] = x_run_shard__mutmut_129 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_130'] = x_run_shard__mutmut_130 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_131'] = x_run_shard__mutmut_131 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_132'] = x_run_shard__mutmut_132 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_133'] = x_run_shard__mutmut_133 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_134'] = x_run_shard__mutmut_134 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_135'] = x_run_shard__mutmut_135 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_136'] = x_run_shard__mutmut_136 # type: ignore # mutmut generated
mutants_x_run_shard__mutmut['x_run_shard__mutmut_137'] = x_run_shard__mutmut_137 # type: ignore # mutmut generated
mutants_x_merge__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_merge__mutmut)
def merge(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_orig(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_1(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = None
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_2(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(None), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_3(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(None)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_4(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=None, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_5(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=None)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_6(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_7(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, )
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_8(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=False, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_9(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=False)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_10(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = None
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_11(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["XXmodelsXX"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_12(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["MODELS"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_13(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = None
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_14(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(None)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_15(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = None
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_16(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(None):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_17(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(None)):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_18(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines = [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_19(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines -= [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_20(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = None
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_21(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(None):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_22(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(None)):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_23(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(None, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_24(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, None) as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_25(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open("rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_26(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, ) as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_27(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "XXrtXX") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_28(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "RT") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_29(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = None
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_30(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(None)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_31(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["XXkXX"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_32(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["K"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_33(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip(None)
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_34(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.lstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_35(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("XX\nXX")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_36(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(None, "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_37(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", None) as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_38(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open("wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_39(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", ) as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_40(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest * f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_41(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "XXwtXX") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_42(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "WT") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_43(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write(None)
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_44(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(None))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_45(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("XXXX".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_46(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln - "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_47(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "XX\nXX" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_48(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(None, "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_49(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", None) as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_50(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open("wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_51(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", ) as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_52(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest * f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_53(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "XXwtXX") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_54(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "WT") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_55(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write(None)
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_56(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(None))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_57(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("XXXX".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_58(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] - "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_59(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "XX\nXX" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_60(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(None)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_61(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = None
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_62(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get(None) for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_63(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(None).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_64(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("XXdigestXX") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_65(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("DIGEST") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_66(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(None)}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_67(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = None
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_68(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "XXtracesXX": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_69(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "TRACES": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_70(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "XXdigestXX": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_71(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "DIGEST": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_72(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(None),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_73(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = None
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_74(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"XXrun_idXX": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_75(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"RUN_ID": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_76(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["XXrun_idXX"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_77(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["RUN_ID"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_78(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "XXdateXX": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_79(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "DATE": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_80(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "XXrequestXX": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_81(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "REQUEST": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_82(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "XXmodelsXX": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_83(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "MODELS": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_84(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(None)
    return meta


def x_merge__mutmut_85(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest * "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_86(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "XXmeta.jsonXX").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_87(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "META.JSON").write_text(json.dumps(meta, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_88(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(None, indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_89(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=None, sort_keys=True))
    return meta


def x_merge__mutmut_90(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=None))
    return meta


def x_merge__mutmut_91(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(indent=1, sort_keys=True))
    return meta


def x_merge__mutmut_92(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, sort_keys=True))
    return meta


def x_merge__mutmut_93(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, ))
    return meta


def x_merge__mutmut_94(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=2, sort_keys=True))
    return meta


def x_merge__mutmut_95(src: str | Path, dest: str | Path, req: dict[str, Any]) -> dict[str, Any]:
    """Join shard outputs: one gzipped trace file and one cache per model, plus meta.json."""
    src, dest = Path(src), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    models = {}
    for model in req["models"]:
        s = slug(model)
        lines: list[str] = []
        for p in sorted(src.rglob(f"traces-{s}-*.jsonl")):
            lines += [ln for ln in p.read_text().splitlines() if ln]
        cache: dict[str, str] = {}
        for p in sorted(src.rglob(f"cache-{s}-*.jsonl.gz")):
            with gzip.open(p, "rt") as f:
                for ln in f:
                    cache[json.loads(ln)["k"]] = ln.rstrip("\n")
        with gzip.open(dest / f"traces-{s}.jsonl.gz", "wt") as f:
            f.write("".join(ln + "\n" for ln in lines))
        with gzip.open(dest / f"cache-{s}.jsonl.gz", "wt") as f:
            f.write("".join(cache[k] + "\n" for k in sorted(cache)))
        digests = {json.loads(p.read_text()).get("digest") for p in src.rglob(f"meta-{s}-*.json")}
        models[model] = {
            "traces": len({json.loads(ln)["trace_id"] for ln in lines}),
            "digest": sorted(d for d in digests if d),
        }
    meta = {"run_id": req["run_id"], "date": date.today().isoformat(), "request": req, "models": models}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1, sort_keys=False))
    return meta

mutants_x_merge__mutmut['_mutmut_orig'] = x_merge__mutmut_orig # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_1'] = x_merge__mutmut_1 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_2'] = x_merge__mutmut_2 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_3'] = x_merge__mutmut_3 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_4'] = x_merge__mutmut_4 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_5'] = x_merge__mutmut_5 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_6'] = x_merge__mutmut_6 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_7'] = x_merge__mutmut_7 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_8'] = x_merge__mutmut_8 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_9'] = x_merge__mutmut_9 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_10'] = x_merge__mutmut_10 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_11'] = x_merge__mutmut_11 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_12'] = x_merge__mutmut_12 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_13'] = x_merge__mutmut_13 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_14'] = x_merge__mutmut_14 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_15'] = x_merge__mutmut_15 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_16'] = x_merge__mutmut_16 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_17'] = x_merge__mutmut_17 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_18'] = x_merge__mutmut_18 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_19'] = x_merge__mutmut_19 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_20'] = x_merge__mutmut_20 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_21'] = x_merge__mutmut_21 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_22'] = x_merge__mutmut_22 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_23'] = x_merge__mutmut_23 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_24'] = x_merge__mutmut_24 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_25'] = x_merge__mutmut_25 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_26'] = x_merge__mutmut_26 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_27'] = x_merge__mutmut_27 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_28'] = x_merge__mutmut_28 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_29'] = x_merge__mutmut_29 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_30'] = x_merge__mutmut_30 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_31'] = x_merge__mutmut_31 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_32'] = x_merge__mutmut_32 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_33'] = x_merge__mutmut_33 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_34'] = x_merge__mutmut_34 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_35'] = x_merge__mutmut_35 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_36'] = x_merge__mutmut_36 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_37'] = x_merge__mutmut_37 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_38'] = x_merge__mutmut_38 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_39'] = x_merge__mutmut_39 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_40'] = x_merge__mutmut_40 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_41'] = x_merge__mutmut_41 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_42'] = x_merge__mutmut_42 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_43'] = x_merge__mutmut_43 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_44'] = x_merge__mutmut_44 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_45'] = x_merge__mutmut_45 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_46'] = x_merge__mutmut_46 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_47'] = x_merge__mutmut_47 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_48'] = x_merge__mutmut_48 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_49'] = x_merge__mutmut_49 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_50'] = x_merge__mutmut_50 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_51'] = x_merge__mutmut_51 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_52'] = x_merge__mutmut_52 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_53'] = x_merge__mutmut_53 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_54'] = x_merge__mutmut_54 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_55'] = x_merge__mutmut_55 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_56'] = x_merge__mutmut_56 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_57'] = x_merge__mutmut_57 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_58'] = x_merge__mutmut_58 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_59'] = x_merge__mutmut_59 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_60'] = x_merge__mutmut_60 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_61'] = x_merge__mutmut_61 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_62'] = x_merge__mutmut_62 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_63'] = x_merge__mutmut_63 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_64'] = x_merge__mutmut_64 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_65'] = x_merge__mutmut_65 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_66'] = x_merge__mutmut_66 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_67'] = x_merge__mutmut_67 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_68'] = x_merge__mutmut_68 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_69'] = x_merge__mutmut_69 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_70'] = x_merge__mutmut_70 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_71'] = x_merge__mutmut_71 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_72'] = x_merge__mutmut_72 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_73'] = x_merge__mutmut_73 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_74'] = x_merge__mutmut_74 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_75'] = x_merge__mutmut_75 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_76'] = x_merge__mutmut_76 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_77'] = x_merge__mutmut_77 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_78'] = x_merge__mutmut_78 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_79'] = x_merge__mutmut_79 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_80'] = x_merge__mutmut_80 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_81'] = x_merge__mutmut_81 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_82'] = x_merge__mutmut_82 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_83'] = x_merge__mutmut_83 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_84'] = x_merge__mutmut_84 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_85'] = x_merge__mutmut_85 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_86'] = x_merge__mutmut_86 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_87'] = x_merge__mutmut_87 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_88'] = x_merge__mutmut_88 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_89'] = x_merge__mutmut_89 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_90'] = x_merge__mutmut_90 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_91'] = x_merge__mutmut_91 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_92'] = x_merge__mutmut_92 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_93'] = x_merge__mutmut_93 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_94'] = x_merge__mutmut_94 # type: ignore # mutmut generated
mutants_x_merge__mutmut['x_merge__mutmut_95'] = x_merge__mutmut_95 # type: ignore # mutmut generated

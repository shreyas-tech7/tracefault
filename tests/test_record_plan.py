"""The record workflow must not overwrite a run that is already committed."""

import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "record_plan.py"


def plan(tmp_path, event, run_exists):
    req = {"run_id": "r9", "models": ["a:1b", "b:2b"], "shards": 2}
    (tmp_path / "record").mkdir()
    (tmp_path / "record" / "request.json").write_text(json.dumps(req))
    if run_exists:
        d = tmp_path / "results" / "record" / "r9"
        d.mkdir(parents=True)
        (d / "meta.json").write_text("{}")
    r = subprocess.run(
        [sys.executable, str(SCRIPT), "record/request.json"],
        cwd=tmp_path,
        env={"EVENT": event, "PATH": ""},
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert r.returncode == 0, r.stderr
    return dict(line.split("=", 1) for line in r.stdout.splitlines())


def test_push_for_a_run_that_already_exists_is_skipped(tmp_path):
    out = plan(tmp_path, "push", run_exists=True)
    assert out["skip"] == "true"
    assert json.loads(out["matrix"])["include"]  # still a valid matrix, so the jobs can be skipped cleanly


def test_push_for_a_new_run_id_runs_every_model_and_shard(tmp_path):
    out = plan(tmp_path, "push", run_exists=False)
    assert out["skip"] == "false"
    assert len(json.loads(out["matrix"])["include"]) == 4


def test_a_manual_start_may_record_again(tmp_path):
    assert plan(tmp_path, "workflow_dispatch", run_exists=True)["skip"] == "false"

"""Print the Actions job matrix for record/request.json: models times shards.

Also prints `skip=true` when a push names a run id whose results are already committed.
A push must not record that run again, because a second recording gives different traces and
would change the data that the labels and the README numbers were made from. A manual start
(`workflow_dispatch`) always runs.
"""

import json
import os
import sys
from pathlib import Path

req = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "record/request.json"))
inc = [{"model": m, "shard": s} for m in req["models"] for s in range(int(req.get("shards", 1)))]
done = Path("results", "record", str(req["run_id"]), "meta.json").exists()
skip = done and os.environ.get("EVENT", "") != "workflow_dispatch"
print("skip=" + ("true" if skip else "false"))
print("matrix=" + json.dumps({"include": inc}))

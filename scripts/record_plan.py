"""Print the Actions job matrix for record/request.json: models times shards."""

import json
import sys

req = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "record/request.json"))
inc = [{"model": m, "shard": s} for m in req["models"] for s in range(int(req.get("shards", 1)))]
print("matrix=" + json.dumps({"include": inc}))

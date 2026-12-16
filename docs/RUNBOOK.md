# Runbook

How to run the pieces that need the network or a runner. Everything else runs offline with `./init.sh`.

## Rebuild the scripted numbers

These run offline and rewrite every generated block in the README.

```bash
.venv/bin/tracefault tune --write-thresholds      # seed 1 only
.venv/bin/tracefault bench --seed 2026 --out results/final-seed2026.json
.venv/bin/tracefault bench --seed 7 --out results/second-seed7.json
.venv/bin/tracefault readme                       # rewrites the number blocks in the README
```

## Record a new run of real models

1. Edit `record/request.json`: set a new `run_id`, the models, `tasks`, `shards`, `seed` and the options.
2. Commit and push. The push changes `record/request.json`, which starts `.github/workflows/record.yml` (it can also be started by hand from the Actions tab).
3. The workflow plans a matrix of models times shards, records each shard against Ollama on its own runner, then merges the shards and commits `results/record/<run_id>/` with the message `record: <run_id>`.
4. Fetch and merge the bot commit before you push again: `git fetch origin <branch> && git merge --no-edit FETCH_HEAD`.
5. Replay it offline. One command replays one shard (shard 0 by default), so loop over every shard, once for each model in the request. Then merge the shards.

   ```bash
   for n in 0 1 2 3 4   # one number for each shard in the request
   do
     .venv/bin/tracefault record --mode replay --request <request> --model <tag> --shard $n \
       --cache results/record/<run_id>/cache-<slug>.jsonl.gz --out OUT/shards
   done
   .venv/bin/tracefault record-merge --request <request> --in OUT/shards --out OUT/merged
   ```

The workflow does not run on fork pull requests, because it spends runner minutes.

## Fetch the public sample

Edit `data/public/request.json` and push. `fetch-data.yml` downloads the pinned dataset revision, samples with the stated seed and commits `data/public/`. The license and revision are in [DATA.md](DATA.md).

## Compare embeddings with signatures

Edit `embed/request.json` (new `embed_id`) and push. `embed.yml` downloads the small embedding model, clusters the labeled runs both ways and commits `results/embed-compare.json`.

## Label new runs

`tracefault label-prep` writes a sample and blind reading sheets. Labelers see no detector output. `tracefault label-merge` joins two label files and an adjudication into `evals/cases.jsonl`. `tracefault evalreal` scores the detectors. See [LABELING.md](LABELING.md).

## Refresh the numbers and the README

`scripts/record_summary.py`, `scripts/quality.py` and `tracefault readme` rebuild the derived files. CI runs `tracefault readme --check`.

## Release

1. Update `CHANGELOG.md` and the version in `pyproject.toml` and `src/tracefault/__init__.py`.
2. Merge to `main`, then publish a GitHub release. `release.yml` builds, checks and attaches the files.
3. To publish to PyPI, add a trusted publisher for this repository on PyPI, create an environment named `pypi`, and set the repository variable `PUBLISH_PYPI` to `true`. See [HUMAN_STEPS.md](HUMAN_STEPS.md).

## When something fails

- **Replay raises `CacheMiss`:** the agent code or the request changed after the recording. Record again, or restore the code.
- **`tracefault readme --check` fails:** run `tracefault readme` and commit the result.
- **A workflow cannot push:** the bot needs `contents: write` on that job. Check the job's `permissions`.

- **A push re-recorded a finished run:** a new branch, or a merge, counts `record/request.json` as changed. `record_plan.py` now skips a push whose run id already has `results/record/<run_id>/meta.json`. To record that run again on purpose, use "Run workflow" by hand, and expect different traces: a second recording is not the same as the first, so labels made on the first no longer fit.

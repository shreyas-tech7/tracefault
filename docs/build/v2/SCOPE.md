# Scope: tracefault v0.2

- **Problem.** v0.1 detectors were scored only on traces from a generator written with the rules. The score is an upper bound.
- **User.** An engineer who runs agents and wants a CI gate that names the runs that went wrong.
- **Flow.** trace file (OTLP JSON or JSON Lines) -> converter -> internal model -> eight rule detectors -> signature clustering -> HTML report and exit code. No model in the loop.
- **v2 goals.** (1) Score the detectors on traces this repo did not generate: real small-model agent runs from the record lane and a public trajectory dataset. (2) Blind double labels with kappa. (3) `--baseline`, span-level scores, multi-fault interference table. (4) Embedding clustering versus signature clustering. (5) Composite GitHub Action. (6) Pyodide demo. (7) Wheel, release workflow, coverage, property tests, mutation score, mypy strict, supply-chain checks, docs site.
- **Non-goals.** No hosted service. No model in the detector loop. No claim about frontier models. No Langfuse or Phoenix import (logged in PROPOSALS).
- **Data permission.** Synthetic traces, traces made by our own agent on synthetic tasks, and one public dataset whose license allows redistribution of derived results (see `docs/DATA.md`). No private data.
- **Human approval points.** Merge the PR, publish the release, PyPI trusted publisher, spot-check 20 labels. All in `docs/HUMAN_STEPS.md`.
- **Failure handling.** A run that fails in Actions leaves `status.json`. Two failed runs mean a blocker and the fallback. Blocked hosts from the cloud VM are reached only from Actions.
- **Success measure.** Per-detector precision and recall with Wilson intervals on labeled real traces. Pass mark: numbers are reported honestly next to the synthetic ones, with the gap explained. There is no pass mark on the score itself.
- **Deploy path.** `pip install` from a wheel, GitHub release, optional PyPI via trusted publishing, Pages site with a Pyodide demo.
- **Costs.** Zero. Free Actions minutes, Ollama open models, no keys.
- **Assumptions.** See `DECISIONS.md`.

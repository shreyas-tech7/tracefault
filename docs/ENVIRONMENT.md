# Environment

Probed on 2026-11-21 with `curl -sS -o /dev/null -w '%{http_code}' -m 10 <url>`.

| Host | Answer | Used for |
| --- | --- | --- |
| https://pypi.org/pypi/tracefault/json | 404 (reachable, name free) | Name check |
| https://registry.npmjs.org/tracefault | 404 (reachable, name free) | Name check |
| raw.githubusercontent.com, semantic-conventions-genai gen-ai-spans.md and gen-ai-agent-spans.md | 200 | OTel field names |
| https://huggingface.co | 000 (proxy refused) | Embedding clustering. Not shipped |
| https://api.groq.com, https://openrouter.ai | 000 (proxy refused) | Not needed. No record mode in this brief |
| https://api.osv.dev, https://semgrep.dev | 000 (proxy refused) | Not used. pip-audit and ruff S rules instead |

Machine: Intel(R) Xeon(R) Processor @ 2.10GHz, 4 cores, Python 3.11.18 in `.venv` (VM Python 3.13.18), uv 0.11.32.
No provider key variables were set. Nothing in this project needs one.

## Probe of 2026-12-04 (v0.2 build session)

Same command as above. This session runs in a cloud container behind an allowlisting proxy.

| Host | Answer | Used for |
| --- | --- | --- |
| https://pypi.org/pypi/tracefault/json | 404 (reachable, name still free) | Name check, `pip install` of dev tools |
| https://registry.npmjs.org/pyodide | 200 | Pyodide for the demo (tested locally, Pages installs it from npm) |
| https://api.github.com | 200 | `gh api` for this repository only |
| `git ls-remote` on github.com | works | Checking action SHAs against tags |
| https://github.com/gitleaks/gitleaks/releases | works | gitleaks 8.18.4 binary |
| https://huggingface.co | 403 from the proxy | Blocked here. The fetch and embed steps run in Actions instead (`fetch-data.yml`, `embed.yml`) |
| https://cdn.jsdelivr.net | 403 from the proxy | Blocked here. The demo self-hosts Pyodide |
| https://ollama.com, https://registry.ollama.ai | 403 from the proxy | Blocked here. Models run on Actions runners (`record.yml`) |
| https://api.osv.dev | 403 from the proxy | Not needed. `pip-audit` reaches PyPI's own audit endpoint |

What this means: real models, the Hugging Face download and the embedding model cannot run in this container, so each has its own workflow that runs on a GitHub runner and commits results back. The session reads them with `git fetch`.

Tools in the container: Python 3.11 in `.venv`, uv, ruff, mypy, pytest, hypothesis, mutmut, mkdocs-material, actionlint (pip package `actionlint-py`), zizmor, pip-audit, Chromium with Playwright. gitleaks 8.18.4 was downloaded to a temp folder. That version has `detect` and `protect --staged` and no `git` subcommand.

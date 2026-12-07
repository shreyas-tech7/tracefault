# Red team

A fresh agent read only the README and wrote 15 traces. Thirteen carry a real failure it expected the detectors to miss and two are clean. The files are in `evals/redteam/` and `manifest.json` there holds what each detector finds now. `tests/test_redteam.py` checks that.

## What happened

At first one planted failure out of thirteen was caught (t13). Three cheap fixes added three more (t04, t05, t06), so four are caught now. Nine are still missed.

| Trace | Planted failure | Result now | Why |
| --- | --- | --- | --- |
| t01 | error loop split by successful calls | missed | By design. A success resets the run. |
| t02 | failure only in result text | missed | By design. Only the span error is read. |
| t03 | same search with small text changes | missed | By design. Changed arguments are different calls. |
| t04 | identical calls, keys reordered | caught | Fixed. Arguments compare as JSON. |
| t05 | cut off at 99% of the window, `max_tokens` | caught | Fixed. `max_tokens` counts like `length`. |
| t06 | prompt refused for its size | caught | Fixed. The error text is read on model calls. |
| t07 | one call to a shell tool | missed | By design. One call is below the tuned minimum of two. |
| t08 | three off-task tools, no allowed list | missed | Documented limit. No list, no check. |
| t09 | 29.7 s call against a 30 s limit | missed | By design. It is under the limit. |
| t10 | 19250 of 20000 tokens, then a denied request | missed | By design. It is under the budget. |
| t11 | call to a tool that exists nowhere, no definitions | missed | Documented limit. Nothing to compare with. |
| t12 | required fields filled with `unknown` and `TBD` | missed | By design. Placeholders are not empty. |
| t13 | required field dropped, note names it | caught | Held up. |

## What it says about the detectors

- Most misses are the price of low false alarms. Each rule has a threshold, and a failure built to sit just under it passes.
- Two misses (t08, t11) come from traces that omit the settings the detectors need, which the Limits section already says.
- The README did not say that a handoff span uses the kind `other`, and the first attempt at t12 and t13 was refused as an unknown kind. The README now says so.
- The red-team agent did not run the tool, so the traces were not tuned against the code.

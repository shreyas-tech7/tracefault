# Proposals

Ideas that are not built yet. The owner picks what gets built. The ones marked "issue" are also open on GitHub or listed in [ISSUES.md](ISSUES.md).

Done in v0.2.0 and removed from this list: embedding clustering (measured, no measurable gain over signatures), a GitHub Action with a job summary, a span-level score, real agent traces with hand-checked labels, multi-fault traces and a `--baseline` flag.

Done after v0.2.0 and removed from this list: shell-aware tool names in the public converter. Built-in SWE-agent commands keep their name and shell commands are recorded as calls to `bash`, so `curl` and `sudo` no longer look like unknown tools.

Done after v0.2.0 and removed from this list: a retry- and navigation-aware `repeated_calls`. Calls to tools in `tracefault.tools.read_only` are ignored, and a successful call to a tool in `tracefault.tools.state_changing` clears the repeat counts of other tools. The public converter marks the SWE-agent read and navigation built-ins as read-only and `edit`, `create` and `submit` as state-changing.

- **A human check of a label sample (issue).** Both labelers were the same model. Two people reading 40 runs would show how optimistic the agreement is.
- **Declare a context limit for public traces (good first issue).** `context_overflow` found none of the runs the dataset marks as `exit_context`, because those traces declare no limit. A documented default per model family would let it fire.
- **Budget arithmetic in the labeling sheet (issue).** Show labelers the summed tokens so `budget_exhaustion` labels match what the detector computes.
- Read traces from Langfuse or Phoenix exports, converted to the internal model.
- Run the record lane against a larger open model and compare flag rates with the 3B models.
- A terse-prompt comparison run, to quantify how much the system prompt changes which detectors fire.

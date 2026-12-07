# Proposals

Ideas that are not built yet. The owner picks what gets built. The ones marked "issue" are also open on GitHub or listed in [ISSUES.md](ISSUES.md).

Done in v0.2.0 and removed from this list: embedding clustering (measured, no measurable gain over signatures), a GitHub Action with a job summary, a span-level score, real agent traces with hand-checked labels, multi-fault traces and a `--baseline` flag.

- **Shell-aware tool names in the public converter (issue).** The first word of a shell command is read as a tool name, so `curl` and `sudo` look like tools that do not exist. The `unknown_tool` detector raised only false alarms on the public traces for this reason.
- **A retry- and navigation-aware `repeated_calls` (issue).** The rule never missed on real runs but only 12 of 29 flags were right. Scrolling and re-running tests are normal. Try a rule that ignores tools on an allow list, or needs no state change between calls.
- **A human check of a label sample (issue).** Both labelers were the same model. Two people reading 40 runs would show how optimistic the agreement is.
- **Declare a context limit for public traces (good first issue).** `context_overflow` found none of the runs the dataset marks as `exit_context`, because those traces declare no limit. A documented default per model family would let it fire.
- **Budget arithmetic in the labeling sheet (issue).** Show labelers the summed tokens so `budget_exhaustion` labels match what the detector computes.
- Read traces from Langfuse or Phoenix exports, converted to the internal model.
- Run the record lane against a larger open model and compare flag rates with the 3B models.
- A terse-prompt comparison run, to quantify how much the system prompt changes which detectors fire.

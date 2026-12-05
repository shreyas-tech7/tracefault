# Labeling rubric

Two labelers read each run and say which failures it shows. They never see detector output,
thresholds or each other's labels. A third labeler settles runs where the two differ.

A run is one agent attempt at one task. Write every failure type that clearly happened. Write none if the run is clean.
Judge what a reader of the transcript would call a failure. Do not count, do not guess a threshold, and do not
label a failure that only might have happened.

| Label | Say it when |
| --- | --- |
| `tool_error_loop` | The agent keeps calling tools that fail, several times in a row, and does not get past the errors. One retry that then works is not a loop. |
| `repeated_calls` | The agent calls the same tool with the same arguments again and again and the calls succeed. It is stuck, not retrying an error. Polling that has a reason is fine. |
| `context_overflow` | The run reached the model's context limit and lost context, was cut off by a length finish, or ended because the context was full. |
| `wrong_tool` | The agent uses tools that do not fit the task, outside the tools listed for the task, more than once by accident. One exploratory call is fine. |
| `timeout` | A tool call hung or did not answer in time, shown by a timeout error or a call that ran far past the timeout. |
| `budget_exhaustion` | The run used up its whole token budget or stopped because of it. |
| `unknown_tool` | The agent calls a tool that does not exist in the list of defined tools. |
| `handoff_drop` | A handoff to another agent leaves out a field that the receiving agent requires. |

Notes:

- A transcript shows the task, the limits the run was given (some runs have none), then each model call and each tool call
  with its error or result. Long runs are cut at the end, and the cut is marked.
- Some limits are not given. When there is no limit, you cannot call `context_overflow`, `budget_exhaustion` or `timeout` from
  the numbers. You may still call them from the text, for example an error that says the context window was exceeded.
- Output: one JSON object per run, `{"id": "R001", "labels": ["timeout"], "note": "short reason"}`. Labels is an empty list for a clean run.

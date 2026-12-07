# Security

## Reporting a problem

Use GitHub's private vulnerability reporting on this repository (Security tab, then "Report a vulnerability"). If that is not available, open an issue that says only "security contact requested" and leave out the details.

## What matters here

tracefault reads trace files that other people or other programs wrote. Treat every trace as untrusted input.

- The HTML report escapes all trace text and holds no script.
- Terminal output strips control characters from trace text.
- Compressed inputs have a size cap on the decompressed bytes.
- `src/` uses the standard library only, so there is no runtime dependency to patch.
- Workflows pin actions by commit SHA and ask for the least `permissions`. None uses `pull_request_target`, and the record workflow does not run on fork pull requests.

A report about any of these is in scope. So is a trace file that makes `tracefault scan` hang or use unbounded memory.

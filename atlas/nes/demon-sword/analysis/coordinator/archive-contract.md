# Archive preparation contract

Coordinator inspected `/root/romatlas/scripts/archive.py`, `FINAL` and `archive()` document selection (lines 17–28 and 378–404). No archive execution is authorized or performed.

`archive-options.json` will contain `documents` and `omitted_documents` arrays of workspace-relative Markdown paths. Additional selected documents must exist under analysis/ or commentary/, have .md suffix, contain no parent traversal, and exclude analysis/toolkit-issues.md. Default FINAL documents are already selected. Selected documents cannot also be omitted.

Every other Markdown file recursively under analysis/ and commentary/ must be explicitly selected or omitted, except toolkit-issues.md, commentary/prompt.md, commentary/workflow.md, commentary/AGENTS.md, and paths containing before or source, which the script recognizes or excludes. Final conclusions, investigation decisions and phase handoffs must be retained. Disposable scratch may be omitted only with a stated rationale. The final inventory must be rechecked after all workers finish.

This inspection does not execute archive(), its editorial verification, reconstruction, destination writes or cleanup. Archive readiness still requires current final phase and verification artifacts.

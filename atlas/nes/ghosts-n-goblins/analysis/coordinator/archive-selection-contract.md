# Archive selection contract inspection

Inspected `/root/romatlas/scripts/archive.py`, especially `FINAL` and `archive()` document selection (lines 378–404). No archive was executed.

For NES, built-in `.sym` selections are converted to `.json`. Existing standard final artifacts are selected automatically. Additional final Markdown must be workspace-relative, inside `analysis/` or `commentary/`, exist, contain no `..` component, and exclude `analysis/toolkit-issues.md`. Omission cannot overlap selected artifacts. The recognized exceptions are `analysis/toolkit-issues.md`, `commentary/prompt.md`, `commentary/workflow.md`, and `commentary/AGENTS.md`; Markdown under `before` or `source` is ignored by this document-selection check.

Before terminal handoff, `archive-options.json` will explicitly list additional final documents in `documents` and disposable scratch Markdown in `omitted_documents`. A read-only inventory check must account for every other Markdown path under analysis and commentary. Preserve conclusions, research outcomes, phase handoffs and the stopping rationale. This selection check alone does not prove editorial acceptance or authorize archive execution, cleanup or publication.

Round002 preparation preserves the entire prior commentary locally under `analysis/round-002/commentary-pass-001/`. Select its final `progress.md` and `uncertainties.md` for preservation. Omit its copied `AGENTS.md`, `prompt.md` and `workflow.md` from future archive document selection: these are duplicate phase instructions, not final analysis/results. Omission is selection metadata only; these local files have not been deleted. Current final conclusions, phase handoffs and research results remain selected.

# Archive preparation contract

Coordinator inspected `/root/romatlas/scripts/archive.py`, `archive()` document
selection (lines 378–404), read-only. No archive execution is authorized or run.

Before terminal handoff, refresh `archive-options.json` with `documents` and
`omitted_documents` arrays of workspace-relative Markdown paths. Additional final
documents must exist under `analysis/` or `commentary/`; `analysis/toolkit-issues.md`
is excluded by the archive tool. Built-in final documents are selected by `FINAL`
(with `.sym` replaced by `.json` for NES). Tool-known Markdown exceptions are
`analysis/toolkit-issues.md`, `commentary/prompt.md`, `commentary/workflow.md`, and
`commentary/AGENTS.md`. The recursive unrecognized-document check excludes paths
with a `before` or `source` component.

Every other Markdown file under analysis/commentary must be explicitly selected
or omitted. Preserve final conclusions, phase handoffs, investigation outcomes and
stopping rationale. Omit only disposable scratch, never final results to satisfy
the selector. Selection accounting alone does not establish source readability,
classification completion, or archive acceptance. Recheck current files and the
contract at terminal handoff; this note records preparation, not completion.

During round02 preparation, `archive-options.json` selects all additional current
analysis conclusions, phase handoffs, research/rejection notes, review findings,
per-bank report and preserved prior commentary progress/uncertainties. Six copied
`AGENTS.md`, `prompt.md` and `workflow.md` files inside the two preserved r01
commentary directories are classified for omission as duplicate administrative
instructions, not results. They remain local. No final conclusions or historical
handoffs are omitted. Refresh this accounting after terminal documents are written.

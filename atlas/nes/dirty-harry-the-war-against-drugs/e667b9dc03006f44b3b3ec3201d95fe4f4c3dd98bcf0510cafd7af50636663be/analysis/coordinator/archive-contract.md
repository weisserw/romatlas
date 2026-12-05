# Archive preparation contract

Inspected `/root/romatlas/scripts/archive.py`, especially `FINAL` and `archive()` document selection (lines 345–404), before terminal handoff. No archive command executed.

The script automatically selects its FINAL metadata paths when present, translating `.sym` paths to `.json` for NES. Additional final Markdown must be explicitly listed as workspace-relative paths beneath analysis/ or commentary/; toolkit-issues.md is excluded from explicit document selection. Extra Markdown is otherwise rejected unless explicitly omitted. Recognized exceptions are analysis/toolkit-issues.md and commentary/{prompt,workflow,AGENTS}.md; Markdown under before/ or source/ is excluded from the unrecognized scan. Selected final artifacts cannot be omitted.

At terminal handoff, archive-options.json must enumerate additional final documents and disposable scratch documents. Preserve phase handoffs, terminal reasoning, final conclusions and historical research needed to understand the result. Verify every Markdown path against the exact current script contract without executing archive or cleanup. The JSON file prepares options only; it does not authorize archiving.

# Archive document selection contract

Coordinator inspected `/root/romatlas/scripts/archive.py`, notably `FINAL` and `archive()` document selection, during round 1 orchestration. No archive execution is authorized or performed.

Before terminal handoff, `archive-options.json` must contain `documents` and `omitted_documents` arrays of workspace-relative Markdown paths. Additional final analysis/commentary Markdown must be selected explicitly; scratch omissions must be explicit. Final handoffs, conclusions, rejection reviews and explanations needed to understand the result must be preserved. Selection cannot omit an artifact already in the script’s default final selection.

The script accepts additional documents only inside `analysis/` or `commentary/`, with `.md` suffix and no parent traversal, excluding `analysis/toolkit-issues.md`. Defaults include investigation, gameplay, analysis progress, commentary progress, uncertainties and editorial audit. Toolkit issues and commentary prompt/workflow/AGENTS are specially recognized. Markdown under source/before directories is excluded from the unrecognized-document scan. Every other Markdown file under analysis/commentary must appear in the default selection or one of the two arrays. Historical final records should remain selected, not be called scratch merely to satisfy selection.

Terminal preparation will re-enumerate current Markdown and validate these exact rules without invoking archive. The current commentary/research files are still changing; the final arrays are therefore intentionally pending.

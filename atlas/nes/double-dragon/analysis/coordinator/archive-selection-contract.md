# Archive document selection contract

Inspected `/root/romatlas/scripts/archive.py` (`FINAL` and `archive` document-selection logic) on 2026-12-04. No archive was executed.

The archive preserves its built-in FINAL selection when present. NES `.sym` entries are translated to `.json`. Additional selections must be existing workspace-relative Markdown files under `analysis/` or `commentary/`, excluding `analysis/toolkit-issues.md`; traversal is rejected. `documents` records additional final documents, and `omitted_documents` records disposable scratch Markdown. A selected artifact cannot also be omitted.

Every Markdown file recursively under analysis/commentary must be built-in, explicitly selected, explicitly omitted, or one of the built-in exclusions: toolkit-issues.md, commentary/prompt.md, commentary/workflow.md, commentary/AGENTS.md, or files under before/source directories. Final conclusions, phase handoffs, rejection review and verification interpretation must be retained, even when their linked local evidence is not an archive payload. Historical plans/results are preserved locally regardless of selection.

The coordinator will enumerate current Markdown at terminal handoff, write archive-options.json with documents and omitted_documents arrays, and verify complete/disjoint accounting against the actual script contract without running archive. This record is a final explanation of the selection policy and should itself be selected.

Round 002 preservation creates a historical commentary directory. Its progress and uncertainties are selected because they retain accepted conclusions and correction history. Its duplicate AGENTS.md/prompt.md/workflow.md are omitted as regenerated phase instructions, matching the archive contract’s exclusions for their current commentary counterparts. They remain intact locally; omission performs no cleanup. Final inventory will be refreshed after later phases.

Round 003 historical commentary is handled the same way: preserve its progress and uncertainties; omit only duplicate generated phase instructions (AGENTS/prompt/workflow), with all local copies intact.

Two round-002 commentary-work snapshots (`handoff-before-readable-data.md`, `uncertainties-before-readable-data.md`) were inspected and explicitly omitted as superseded intermediate copies. Their resolved questions, final source links and conclusions are retained in the selected final round-002 commentary handoff and preserved round-002 commentary uncertainty/progress records under round-003/commentary-prior-accepted. The snapshots remain intact locally.

Round 004 likewise selects historical commentary progress/uncertainties and omits duplicate generated phase instructions only; all local history remains preserved.

Round 005 selects the preserved ROUND004 commentary conclusions and uncertainties; duplicate generated AGENTS/prompt/workflow instructions are explicitly omitted. No local files are removed.

ROUND006 batch recovery: re-inspected actual scripts/archive.py FINAL and archive() selection logic (2026-12-05). Preserve the new explicit Manual fallback record, phase handoffs, requirements and final acceptance alongside historical terminal-incomplete conclusions. The entire prior commentary tree is retained locally; select its historical progress, uncertainty and editorial conclusions, omitting only duplicate generated phase instructions. The current rebuilt baseline supersedes the old one without deleting its preserved copy. Refresh the full recursive inventory after the final worker finishes. No archive is executed.

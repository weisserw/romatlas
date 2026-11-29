# Archive document selection review

Inspected /root/romatlas/scripts/archive.py FINAL, archive() document validation and editorial_status() directly. No archive invocation was made. This is preparation only; it authorizes neither publication nor cleanup.

archive-options.json lists workspace-relative additional Markdown paths in documents and omitted_documents. The supported contract automatically selects the FINAL artifacts (NES .json maps), recognizes analysis/toolkit-issues.md and current commentary instruction files separately, and ignores Markdown nested beneath a before or source path component. Every other Markdown under analysis/ and commentary/ must be accounted for. Additional documents must exist under those two roots, have .md suffix, contain no parent traversal, and exclude toolkit issues. An omitted path cannot also be selected.

Preserve all additional conclusions, phase handoffs, investigation and structural reviews, prior progress/uncertainty records, coordinator terminal reasoning and final acceptance documentation. Omit only historical instruction copies whose bytes match the corresponding current commentary instruction file; these duplicate instructions are not investigation evidence or conclusions. If a copy differs, preserve it. Omission is only an archive-selection classification and does not delete the local file.

The terminal selection check records exact inventories in analysis/final-coordinator/document-selection-check.json. Historical local evidence links remain local; a supported future portable sharing workflow must exclude ROM, source/assets, internal state and traces. archive-options.json is a selection recipe, not a portable map or authorization to archive.

# Archive document selection

The coordinator inspected `/root/romatlas/scripts/archive.py`, especially its `FINAL` list and `archive(..., documents=(), omitted_documents=())` document-selection contract. No archive function or command was executed.

Root `archive-options.json` explicitly lists workspace-relative Markdown paths. Additional documents must exist under analysis/ or commentary/, have the .md suffix, contain no parent traversal, and exclude analysis/toolkit-issues.md. Default final artifacts and the script's four known instruction/issue exceptions require no additional selection. The archive scanner excludes paths containing before or source.

All substantive additional Markdown is selected: phase handoffs, independent reviews, investigation findings, rejection reviews, coordinator conclusions, durable frontiers, historical progress and uncertainty records, and final acceptance records. Historical corrections remain alongside their original records. Selecting a document does not publish internal state or constitute a portable mapping export.

Only duplicated frozen copies named AGENTS.md, prompt.md or workflow.md are classified as disposable instruction scratch for omission. They describe phase instructions rather than investigation results; the current instruction copies are already known exceptions in the archive contract. Their local files remain untouched. No final conclusion, handoff, historical finding, progress record or uncertainty record is omitted to satisfy the scanner.

The final coordinator accounting regenerates the explicit arrays after the last worker finishes and independently verifies that every Markdown file seen by the archive scanner is either default-selected, a known exception, explicitly selected, or explicitly omitted. This is preparation only. No archive execution, publication, deletion or cleanup is authorized or performed.

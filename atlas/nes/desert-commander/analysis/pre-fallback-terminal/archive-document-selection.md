# Archive document selection

Selection follows the document contract inspected in `/root/romatlas/scripts/archive.py`: the built-in FINAL list (NES JSON substitutions), explicit additional analysis/commentary Markdown, and explicit omitted scratch. The scan excludes any path component named `before` or `source`; toolkit-issues.md and the current commentary instruction files are recognized separately. This is preparation only: archive execution, deletion, cleanup and publication are not authorized.

All additional final conclusions, phase handoffs, investigation plans/results, rejection reviews, readability assessments and historical continuation/progress/uncertainty records are selected for preservation. Superseded investigation decisions remain understandable alongside their corrections. No final result is omitted to bypass selection checks.

Only exact duplicate instruction snapshots (AGENTS.md, prompt.md, workflow.md beneath preserved prior-commentary trees) are disposable document copies selected for omission. Their hashes are checked against the corresponding current recognized instruction files. They contain copied phase instructions, not investigation conclusions. Original local files remain intact. Historical progress and uncertainties are selected even in these snapshot trees.

The machine-readable options are ../archive-options.json. analysis/document-selection.json records the complete inventory, omission reasons and contract digest. Final terminal inventory includes final acceptance artifacts and is fully accounted for; see the machine-readable report.

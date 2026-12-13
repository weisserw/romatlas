# Archive document selection review

Inspected /root/romatlas/scripts/archive.py FINAL, archive() document validation and known_docs/unselected scan. NES substitutes .json for default .sym names. Additional final documents must be existing workspace-relative .md paths under analysis/ or commentary/, excluding toolkit-issues.md. Selected documents cannot be omitted. The scan covers recursive Markdown except before/source and the explicitly known instruction/issue files.

archive-options.json preserves all additional phase handoffs, redirect plan/results, final acceptance, this selection review and terminal conclusions. Historical plans/results explain the evidence and are not disposable scratch. No disposable Markdown scratch documents currently exist; omitted_documents is empty. Every recursive Markdown path is accounted for by defaults, explicit additional selection or the contract's known exclusions. This is preparation only; archive() has not been invoked.

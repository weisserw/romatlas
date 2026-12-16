# Archive document selection contract

Coordinator inspected `/root/romatlas/scripts/archive.py` before terminal preparation.
No archive execution is authorized or performed.

`archive()` automatically selects existing FINAL artifacts (NES substitutes `.json`
for `.sym`): analysis/investigation.md, analysis/gameplay.md,
analysis/progress.md, commentary/progress.md, commentary/uncertainties.md and
commentary/editorial-audit.md are the automatic Markdown documents.

Additional documents must be existing workspace-relative `.md` files below
analysis/ or commentary/, without `..`, excluding analysis/toolkit-issues.md.
`documents` in archive-options.json supplies these explicit selections;
`omitted_documents` supplies disposable Markdown exclusions. A selected final
artifact cannot also be omitted. The archive CLI uses repeated `--document` and
`--omit-document` flags; archive-options.json is a coordinator handoff manifest,
not a claimed native CLI argument.

The unrecognized-document check recursively inventories analysis/ and commentary/
Markdown, excluding paths containing a `before` or `source` component. It recognizes
automatic selections, explicit selections/omissions, analysis/toolkit-issues.md,
commentary/prompt.md, commentary/workflow.md and commentary/AGENTS.md.

At terminal handoff, inventory the current files again and account for every
unrecognized document. Preserve final conclusions, phase handoffs and rejection
review; historical references do not authorize omitting final findings. The
archive excludes source/assets and most scratch evidence, so selected documents
must explain conclusions and limits without depending solely on unavailable logs.
Internal state remains local; only supported ROM-free portable maps are sharing
deliverables under workspace rules.

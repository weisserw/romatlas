# Archive preparation contract

The coordinator inspected `/root/romatlas/scripts/archive.py` (FINAL list and archive document selection, lines 16–25 and 375–404) on 2026-12-05. No archive was executed.

For this NES workspace the built-in final selection translates `.sym` entries to `.json`. It includes analysis investigation, gameplay and progress and commentary progress, uncertainties and editorial audit. Additional final Markdown under analysis/ or commentary/ must be explicitly selected in `archive-options.json` documents. Disposable scratch Markdown must be explicitly listed in omitted_documents. Selected files cannot also be omitted. Toolkit issues and commentary prompt/workflow/AGENTS are recognized exclusions; Markdown below source/ or before/ is exempt from the unrecognized-document scan.

At terminal handoff, inventory every Markdown path in both trees against this contract and preserve final conclusions, investigation results and phase handoffs. The options file prepares future archive arguments; it does not authorize archive execution, publication or cleanup. Internal state, source, assets and traces remain local; these options are not a portable sharing map.

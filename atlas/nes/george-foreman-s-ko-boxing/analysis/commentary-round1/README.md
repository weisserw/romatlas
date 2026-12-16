# Round 1 commentary edit history

`annotate.py`, `refine.py` and `finalize.py` preserve the reviewed interpretation/edit recipes and metadata checks used in this phase. They are not an idempotent build pipeline. Do not rerun annotation/refinement over the maintained source or overwrite the only source copy. The source itself and frozen commentary/before baseline are authoritative local artifacts. Only toolkit commentary verify/read commands are required to rebuild/check the edited source.

`coverage-check.json` records3859 emitted instruction starts covered by168 connected-unit scopes. `readability-checks.json` records the intact604-range inventory,500 classified ranges,104 explained unknown ranges,882 referenced symbols and pending final editorial audit. Mechanical counts supplement the manual full-source review; they do not establish semantic truth or whole-ROM classification.

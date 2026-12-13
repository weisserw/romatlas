# Coordinator preparation requirements

## Fresh commentary baseline on the next changed map

The coordinator's earlier round prompts overconstrained preservation of the canonical frozen baseline. The original files and all reviewed source are preserved, but the current commentary manifest describes the round003 map while canonical `baseline.json` and `phase1-state.json` still hold round001. This is a workspace preparation mistake, not a toolkit defect.

`prompts/commentary.txt` requires preserving the entire previous commentary under `analysis/round-N/` before preparing a fresh baseline when the map changes. The toolkit's `scripts/archive.py::editorial_status` checks canonical baseline hashes against the manifest and requires review IDs/ranges to match that baseline's scaffold. Its contract does not use the added `frozen_baseline_map_sha256` field as an alternative.

At the next commentary phase, preserve the entire current `commentary/` directory in a unique round-history location (a move preserves every original without cleanup), then use the documented commentary `prepare` workflow on the newly verified current map. Carry maintained source, symbols, explanations and valid review credit by physical ranges/dependencies from the preserved directory; review additions and concrete affected records. Keep all older snapshots and original frozen files in history unchanged. Do not silently generate over the only reviewed source, discard records, modify the toolkit, or execute archive.

Before terminal handoff verify canonical frozen hashes, manifest and baseline review scaffold agree, current-source fidelity/readability is current, and the archive document-selection inventory is refreshed. The final editorial audit remains a separate final acceptance step. Archive execution, cleanup and publication remain unauthorized.

## Markdown selection

The archive document-selection contract has been inspected. `archive-options.json` is currently an interim inventory and must be refreshed after final handoffs. Preserve additional final conclusions, readability assessments, research decisions and historical continuation handoffs. Omit only disposable scratch or byte-identical copied instruction scaffolding with recorded reasons. Account for every unrecognized Markdown file in `analysis/` and `commentary/`; preserve final results even if doing so exposes an archive limitation. No archive has been executed.

## Round004 resolution

The entire previous commentary was preserved at `analysis/round-004/commentary-round-003` and fresh preparation completed. Coordinator independently reran `analysis/commentary-round-004/check-scope.py`: historical hashes unchanged, canonical frozen/manifest identities and scaffold match, all 2092 rows and 3063 unit records reviewed, all 2340 prior units retained, source locations valid, no pending classified rows, fresh byte-identical verification and refreshed reading. See `analysis/handoff-commentary-round-004.md`. The preparation defect is resolved; final editorial acceptance and final Markdown inventory remain pending.

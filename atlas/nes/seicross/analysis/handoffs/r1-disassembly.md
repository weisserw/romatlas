# Round 1 disassembly handoff

- Scope: whole ROM, Seicross (USA, FCI 1988), NROM. Checkpoint pass-001: maps/pass-001.json = maps/current.json = analysis/state.json; source generated/pass-001.
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Per-bank table in analysis/progress.md.
- Verification: map.validate ok, rebuild byte-identical (analysis/pass-001-verification.json), input hash unchanged, toolkit static discovery stays inside Code regions.
- Findings: analysis/investigation.md (dispatch tables, formats, extent proofs). RAM map and routes: analysis/gameplay.md.
- Remaining unknown ranges: none. Generic data: $FD0F-$FFF9 build residue; $9FC3-$9FC4 has no known reader.
- Leads: none at start, none open.
- Gameplay: all 14 checklist milestones visited (analysis/scenarios.json), including GET TO PET and the loop. Most used RAM patches. No credits exist.
- Unresolved: callers of $928D, $9F6E, $9F95 (static-only); natural reachability of patched states; object-type names.
- Deferred: 1401 static opcodes not executed (rare collision/branch variants); commentary and editorial review.
- Incident: an overbroad pkill stopped another batch job's server once; see analysis/progress.md.

Scripts (run from the workspace root, analysis/tools/):
- dis6502.py [START END], compact.py START END: static listings (hex CPU addresses); extra roots in roots.json.
- scenarios/pN.py uses play.py/rpc.py: replay; writes analysis/scratch/pN.{png,json}. Copy JSON to analysis/coverage/ to count it. Set PYTHONPATH=analysis/tools.
- classify.py: rebuilds state.json and current.json from its tables. It REPLACES existing map regions, so do not run it after commentary edits.
- check_map.py: contiguity, map equality and discovery cross-check.

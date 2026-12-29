# Handoff: disassembly round 1

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

- Game: Rollerball (NES, HAL America, Feb 1990). Facts and sources: gameplay.md.
- Checkpoint: **pass-002** (maps/pass-002.json, generated/pass-002), byte-identical. pass-001 superseded.
- Tools: analysis/tools/ (nesdis.py listing, static.py traversal, build_map.py + tables.json classification, apply_map.py store rebuild, crosscheck.py, scenarios.py + scen_extra.py runtime). apply_map.py regenerates the whole store and would discard hand edits: commentary should edit through map.annotate and not rerun it.
- Structure summary, cross-checks and weak-evidence list: investigation.md.
- Unknown ranges: none.
- The map has evidence text but no labels or comments; role text for lamp/marker tables is approximate (lead L2).

Unresolved: purpose of duplicate bank 5; whether 13 caller-less routines are dead; unreferenced SFX.
Deferred: multiball/saver and SKY HIGH completion at runtime (static code classified; needs a locked-ball setup, no byte gain).

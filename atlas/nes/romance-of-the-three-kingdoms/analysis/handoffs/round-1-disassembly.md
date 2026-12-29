# Handoff: round 1 disassembly

- **Scope:** one full disassembly pass from the raw baseline. Complete.
- **Checkpoint:** `maps/pass-001-final.json`, `generated/pass-001-final`, [verification](../pass-001-final-verification.json): valid, byte-identical. `pass-001` is an earlier copy.
- **Classification:** 262159 / 262160 bytes; 1 unknown at 0x3C254. Per-page counts: [progress.md](../progress.md).
- **Findings:** the game is a small native kernel plus 468 bytecode procedures for a stack/register interpreter. Structure, evidence and weak points: [investigation.md](../investigation.md).
- **Gameplay:** [scenarios.json](../scenarios.json) separates natural from artificial routes; background in [gameplay.md](../gameplay.md).
- **Unresolved:** byte 0x3C254; column meanings of scenario tables; song names; no load, attacker win or scenarios 2-5.
- **Leads:** ready R1-L1, R1-L2, R1-L3, R1-L5, R1-L6; blocked R1-L4 ([leads.json](../leads.json)).
- **Toolkit:** three missing features, TK-1 to TK-3 ([toolkit-issues.md](../toolkit-issues.md)).

## For commentary

The generated assembly shows bytecode as data. Use `python3 analysis/r1decomp.py PAGE STUB` (names from `analysis/r1names.json`) and `python3 analysis/r1vm.py PAGE STUB` to comment it. `python3 analysis/r1map.py commit` rebuilds the map from scratch and would discard later hand edits; do not run it after commentary changes the map.

`r1play.py`, `r1cases.py` and `r1bot.py` read snapshots from `analysis/scratch/`; copy the needed `analysis/evidence/r1-*.snap` there without the `r1-` prefix.

# Round 2 disassembly handoff

- Status: **finished pass, INCOMPLETE ROM** (345 unknown bytes).
- Input checkpoint pass-002 (50.41%). Output checkpoint **pass-003**, verified byte-identical (analysis/pass-003-verification.json).
- ROM classification: 99.91% (392887 / 393232 bytes classified; 345 bytes unknown).
- Per-bank counts: analysis/round2-stats.txt; residual list: analysis/round2-residual.txt.

## What was done
- Applied verified redirect leads L008-L019 (data ~182K bytes with labels `<Kind>_B<bank16>_<cpu>` on first chunks; static code banks $0D/$0E/$06/$0A).
- Corrected two over-long data regions ($946A table 69 words; $A2E5 split around code $A2ED-$A2FB).
- Bounded new tables: bank $0E $91E5 (16 words), fixed $F1F5 (4), $F6D7 (16); trampolines; JSR continuations; residual generic data and three $FF pads.
- Scripts/evidence: analysis/round2/ (build2/3/4.py apply steps; trav2.py, trav16_r2.py traversals + trav_*.json outputs; vdata.py checks; refs.py residual analysis; exp.py gameplay helper; PNGs). Build scripts read trav outputs from scratch/r2/ — copies are in analysis/round2/.

## Gameplay
- Area-14 boss chain ($24 -> $25 -> Medusa $1D) killed via RAM patches; temple door exit -> area 11. Snapshots traces/snaps/boss14_down.json, boss14_medusa_down.json. Stage clear NOT reached (lead L021). Recipe in analysis/scenarios.json (boss-chain-area14).

## Open leads for redirect / next pass
- L020: 345 bytes of unreferenced code-like fragments (fixed $D626, $F3D6, $F462-$F47D, $F496-$F4AA, $F4FE-$F527, $F566-$F597; bank $0D $87B6, $89AD, $8C23, $A036, $A8A9; bank $0E $8DEB, $B687; lone RTS $A98D/$9B2B/$BF01/$EFDE/$F03B). Need a caller/table/observed fetch; legal decoding alone insufficient.
- L021: stage-clear contract (PasswordStage writers / script that triggers the wake-up scene).
- Commentary: ~190K new data bytes and ~7.7K new static code bytes need labels/comments (labels on data are provisional structural names).

## Toolkit
No new toolkit issues found (TK-001..TK-004 unchanged; analysis/toolkit-issues.md). Daemon note: emulator.step needs <=1,000,000 ops per call (~25 frames).

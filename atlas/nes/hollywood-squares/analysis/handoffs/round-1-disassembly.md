# Handoff: round 1 disassembly (complete)

Checkpoint pass-002, verified byte-identical. ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

- All banked code traced: bank 5 (sound driver, asset lookup; entries $BFF1-$BFFD), bank 6 ($8F5E, $9025 screen builders), fixed bank 7. Banks 0-4 hold only questions.
- Dispatch: frame handler pointer $00/$01 (installed by $D567); button tables $5D mask, $5E/$5F pointer ($C490); sound commands $B2A2.
- All game milestones visited, including the car win/loss and high scores. Recipes: analysis/scenarios.json; snapshots: analysis/snapshots/.
- Rebuild the map: `python3 analysis/tools/annotate.py` (labels in names.json, extents asserted). Map edits made elsewhere would be overwritten by it.

For commentary: names come from reading the code; 28 routines had no recorded fetch. Comments are mostly empty.
For redirect: R1-L1 ($C24C, `4C 00 58`) is the only unknown range. Optional: use of the unreferenced music $BB66, celebrity pose $9B67 and `_Unref` routines is unproven; they are already classified.

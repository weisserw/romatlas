# Round 3 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Input pass-002, output pass-003, byte identical. Map: analysis/state.json = maps/current.json = maps/pass-003.json (1693 regions).

## Map changes
| Region id | Range | Change |
|---|---|---|
| 1013 | 64333-64524, 3:BB3D-BBFC | Life table, length 200 to 192. Old evidence kept, extent proof added. |
| 1691 (new) | 64525, 3:BBFD | Data, Static. Operand $FF of a cut lda #$FF. |
| 1692 (new) | 64526-64527, 3:BBFE-BBFF | Code, Static, confidence 0.85, banks [6,7,14,15], no label. sta $A5, stale copy of 2:BBFE; reachability not claimed. |
| 1693 (new) | 64528-64532, 3:BC00-BC04 | Data, Static. Five $0A, origin not proven. |

The other 1689 regions are identical. Two bytes changed kind, Data to Code. Bank 3 now has 8398 code and 7986 data bytes.
`python3 analysis/round-3/mapdiff.py maps/pass-002.json maps/pass-003.json` repeats the comparison.
The new regions stand at the end of the region list; sort it by offset before walking it in address order.

## Checked
- The only located reader, 3:BAA1, forms monster * 16 + level. Twelve monsters and four-bit levels give 192 entries.
- All 192 bytes equal the life table at 7:D74F. That one ends at 7:D80F, where the power table with its own reader begins.
- FF 85 A5 equals live 2:BBFD-BBFF at the same address, and 2:BBFE is an instruction start.
- Raw words in banks 3 and 7 that name 3:BBFD-BC04: four, none a reference. Three lie across instruction boundaries, one is inside tile data at 3:B0A3.
- analysis/round-2/stale_scan.py finds no further copy on pass-003. It needs 4 equal bytes, so a shorter fragment would not show.

## For commentary
- The frozen commentary baseline still holds the old map. It needs regions 1013, 1691, 1692 and 1693.
- 3:BB3D MaximumLifeByLevel: exactly 192 bytes. Remove "Eight bytes follow that no monster number reaches"; describe 3:BBFD-BBFF as a stale piece of bank 2 and 3:BC00-BC04 as five bytes of unproven origin.
- Corrections 1, 2, 4, 5 and 6 in analysis/round-2/redirect-handoff.md are still to be applied. None of them changes the map.

## Leads
R2-L1: verified and applied. No ready lead is left, and this pass adds none.

Gameplay was not repeated (analysis/scenarios.json). Toolkit: no new issues; TI-1 to TI-3 unchanged (analysis/toolkit-issues.md).
Do not rerun analysis/round-3/apply_r2l1.py (it refuses any state other than pass-002) or analysis/tools/annotate.py apply (it would undo rounds 2 and 3).

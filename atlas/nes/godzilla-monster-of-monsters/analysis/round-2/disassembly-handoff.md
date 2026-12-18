# Round 2 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Input pass-001, output pass-002, byte identical. Map: analysis/state.json = maps/current.json = maps/pass-002.json (1690 regions).

## Map changes
| Region id | Range | Change |
|---|---|---|
| 1240 ScreenMacroData | 82434, length 8846 to 8832 | Now ends at 91265 (5:A471). Evidence and label unchanged. |
| 1689 (new) | 91266-91278, 5:A472-A47E | Code, Static, confidence 0.85, banks [10,11,14,15], no label. Stale copy of 2:A472; reachability not claimed. |
| 1690 (new) | 91279, 5:A47F | Data, Static. Opcode of a jsr cut off at 5:A480. |
| 85, 512, 839, 1023, 1233, 1262 | BFC2-BFD7 in banks 0-5 | Evidence text extended only. |
| 1323 | BFC4-BFD7 in bank 6 | Evidence text extended only. |
| 1651 Foreign65C02Residue | 7:FC61-FFBC | Evidence text extended only: assembled for $4000-$5FFF. |

The other 1679 regions are identical. `python3 analysis/round-2/mapdiff.py maps/pass-001.json maps/pass-002.json` repeats the comparison.
The two new regions stand at the end of the region list, so the list is no longer sorted by offset. Sort it before walking it in address order.

## For commentary
- The frozen commentary baseline still holds the old map. It needs regions 1240, 1689 and 1690.
- 5:A472 ResidueAfterPictures is now code: a stale copy of 2:A472, followed by one cut opcode byte at A47F.
- The other corrections in analysis/round-1/redirect-handoff.md are still to be applied. None of them changes the map.

## Leads
R1-L1: verified and applied. No ready lead is left, and this pass adds none.

## Checked
- The 14 bytes equal 2:A472-A47F. The picture before them, decoded by the rules of 7:C7F0, ends with its 0 byte at 5:A471.
- Stale copies elsewhere: analysis/redirect/r1-a/hidden.py covered banks 0-6 at equal addresses, 8 bytes or longer. analysis/round-2/stale_scan.py uses the saved map, includes bank 7, and looks for 4 bytes or more at the same bank offset and 8 or more at any address. On pass-001 it finds only 5:A472; on pass-002 nothing.
- Limit: copies shorter than that, or of code that no longer exists in the ROM, would not be found this way.

Gameplay was not repeated. Toolkit: no new issues (analysis/toolkit-issues.md, TI-1 to TI-3).
Do not rerun analysis/round-2/apply_r1l1.py (it refuses any state other than pass-001) or analysis/tools/annotate.py apply (it would undo this pass).

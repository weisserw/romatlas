# Handoff: disassembly, round 2

ROM classification: 100.00% (163853 / 163856 bytes classified; 3 bytes unknown).
Rounded from 99.998%. Classification is incomplete by 3 bytes.

- Checkpoint: **pass-003**, byte-identical. It replaces pass-002.
- 147 of 2239 regions changed. Region ids and boundaries did not.
- Edits are in analysis/disassembly/r2/edits.py. Old and new maps are compared in analysis/disassembly/r2/diff.txt, with the full evidence text of each changed region.
- apply_map.py still builds the pass-002 map. Do not use it alone.

## Changed regions (bank:CPU+length)
### Kind changed from Code to Unknown, confidence 0
5:A931+1, 6:A931+1, 7:F0BD+1

### Evidence text corrected, confidence 1.0
- 1.0: 0:9096+14, 1:8B3C+5, 1:8B41+5, 2:8919+5, 2:891E+5, 4:8FA0+29, 4:8FBD+29, 5:AA02+76, 6:AA02+76

### Code without a known caller, confidence lowered
- 0.9: 0:8944+21, 4:8D20+25, 5:A54A+56, 5:A7BF+67, 6:A54A+56, 6:A7BF+67, 7:C36D+24
- 0.8: 2:84BA+12, 7:D6E1+11, 7:DE83+5, 7:E55A+6, 7:E560+10

### Data with weak evidence, confidence lowered
- 0.9: 0:8959+17, 4:8067+40, 5:819E+943, 5:854F+397, 6:819E+943, 6:854F+397, 7:E7D5+15
- 0.8: 5:8168+6, 5:817A+6, 5:8192+6, 5:8198+6, 5:B256+4, 6:8168+6, 6:817A+6, 6:8192+6, 6:8198+6, 6:B256+4
- 0.7: 0:8E0B+5, 0:8E20+5, 0:8E25+5, 5:A85E+5, 6:A85E+5

In 4:8067, 7:E7D5, 819E and 854F (banks 5 and 6) only part of the region is weak. The evidence text names the part.

### Sound bytes outside every walked stream (bank 6; the bank 5 copies at the same addresses changed too)
- 0.8: 6:854D+2, 6:8910+2, 6:8929+2, 6:896E+2, 6:8CA9+2, 6:8D17+2, 6:8ED9+2, 6:8EF1+2, 6:8FC2+2, 6:8FEE+2, 6:908B+2, 6:90B6+2, 6:9148+2, 6:922C+2, 6:92BD+2, 6:9318+2, 6:937B+2, 6:941D+2, 6:9432+2, 6:966F+2, 6:9694+2, 6:96CD+2, 6:977F+2, 6:97C9+2, 6:986F+2, 6:9924+2, 6:9969+2, 6:9B46+2, 6:9BC9+2, 6:9C70+2, 6:9D06+2, 6:9D51+2, 6:9DB1+2, 6:9E57+2
- 0.7: 6:88A3+10, 6:90ED+2, 6:9159+7, 6:923D+5, 6:92A7+10, 6:9351+6, 6:94F3+17, 6:98E1+38, 6:9948+4

### FF fill, confidence lowered
- 0.9: 0:A510+6885, 0:BFFE+2, 1:A3D4+7201, 1:BFFE+2, 2:9FBB+8250, 2:BFFE+2, 3:A4A1+6996, 3:BFFE+2, 4:AE53+4514, 4:BFFE+2, 5:B8B8+1853, 5:BFFE+2, 6:B8B8+1853, 6:BFFE+2, 7:F0BE+3900

## For commentary
1. The source still names 6:A931 UnusedDex and 7:F0BD UnusedReturn and presents them as instructions, with a copy in bank 5. The map now says Unknown. Adjust the wording, the form and the review records.
2. The commentary manifest and baseline refer to pass-002. Move them to pass-003.
3. Leads L6, L7, L8 and L9 are comment changes and were not worked here. The seven commentary proposals in handoff-redirect-r1.md also stand.

## Unresolved
- The three unknown bytes. A caller, a reader or build information would settle them; none was found in the ROM.
- Reachability of the caller-less routines and the purpose of bank 5, as before.

# Static findings, attempt r1-a1

Input map maps/current.json, SHA-256 8d3b3d53... Scripts named here are in this directory; run them from the workspace root.

## Map corrections (validate_proposals.py -> proposals.json, 223 regions)
All replacements stay Data and tile the 32 old regions exactly (17,963 bytes).
- Searchlight paths: parsing each of the six pointers at 4:$9404 with the rules in $8C40 ends exactly at the next object. Net movement per loop is 0 or 1 pixel.
- Dissolve masks: 6:$8010 computes frame*28 + row*2. In all 15 patterns the seven frames together set every bit of all 14 rows, which fits a dissolve and not a floor map.
- Title letters: 5 lists x 7 pointers = 35 distinct metasprites; each size byte ends the record at the next one, the last at 0:$9122.
- Rope layouts: 7 distinct targets spaced 52 bytes, ending at code 5:$8D9B.
- Visibility lists: 192 pointers, 151 distinct $FF-terminated lists, all values 0-191, ending at code 6:$AA8F.
- Facade: all 4096 map ids are below $80; the open-window block uses ids up to $B4, and $BB80 + 4*181 = $BE54, the next table.

## Callerless code (callerless_checks.py)
All 15 blocks decode to their exact ends. Every call and branch lands on an instruction start in validated code. No new selector found. The dead set is larger than INV-02 says: 309 more code bytes are reached only through these blocks (877 in total): 6:$ADF1-$AE08, 7:$C0B5-$C0D0, $F015-$F02E, $F073-$F0A9, $F193-$F1AC, $F1BC-$F251, among others printed by the script. 5:$958E prints scope coordinates and looks like a debugging aid. Class stays code; reachability stays unknown.

## Unreachable instructions inside live routines (orphans.py)
4:$8829 RTS; 7:$F3C5, $F3C9, $F3D3, $F3D7 (LDA immediates, two with BNE); 7:$EF41 and $EF66 are skipped by the preceding always-taken BEQ. Encoded fall-throughs, so code is right. "Entry via" evidence for 4:$8815 overstates reachability of its last byte.

## Corrections to the commentary handoff
7:$EF39 is called from 2:$8D8D, 7:$C96E and 7:$CE9C; $EF5E from 0:$8BF6, 2:$8D81 and 7:$CE73; $F3C1 from 7:$F47F and $F4C2; $F3CF from 7:$F45D and $F4A0. They are ordinary live entries, not dead code.

## Closed questions
- $EC: writers are 7:$D179 (always 1) and the callerless $D4FF. The only reader outside $D4FF is 6:$90B5. The map screen runs before every entry, so 6:$92F7 is unreachable on decoded paths.
- Sounds: every PlaySound argument resolves to an immediate or a bounded table. Never requested: 8-13, 15, 17-20, 24, 28.
- Transition pattern: one writer, 6:$91E9, always 2.
- 6:$A54B: no operand, immediate or pointer refers to it. Its three pointers and three sprites fill the 21 bytes exactly. Data stands; use unknown.

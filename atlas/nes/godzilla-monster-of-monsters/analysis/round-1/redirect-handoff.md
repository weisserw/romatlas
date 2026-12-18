# Round 1 redirect handoff

Input and output checkpoint: pass-001 (map, commentary source and ROM unchanged). Classified 262160 of 262160 bytes; no unknown ranges. Attempt directory: analysis/redirect/r1-a (notes.md holds the evidence, runs.log the raw results, the scripts reproduce them).

## Result
- One map correction, lead R1-L1. Nothing should return to Unknown.
- Natural level clear: done. Planet change and ending through the game's own question: done from a patched start.
- The commentary has the two unused players swapped and calls the wrong board cells the headquarters.

## Map correction (for disassembly)
R1-L1: file offsets 91266-91279 (5:A472-A47F, banks [10,11,14,15]) are a stale fragment of bank 2, equal to live code at 2:A472-A47F (file 42114-42127).
- Now: the last 14 bytes of Data region id 1240 (ScreenMacroData, 82434, length 8846).
- Should be: region 1240 ends at 91265 (the story picture's terminator is at 5:A471); Code 91266-91278; Data 91279 (opcode of a cut JSR).

Suggested, not required: in the evidence of 7:FC61 and the BFC2/BFC4 residue, add that the fragment is assembled for $4000-$5FFF (its table reads match that base), which is register space on the NES. This supports Data.

## Commentary corrections
1. Monster 2 is Rodan and monster 3 is Angilas. The name pointers at 7:DC02/DC0E select RODAN for 2 and ANGILAS for 3; the status bar shows the same. Swap the names in:
   - ram.txt $0127; const.txt SVC_RodanBody, SVC_RodanWings, SVC_Anguirus
   - bank1 B257, B25C (Angilas body and second half), B266 (Rodan)
   - bank3 A572, A59E, A5A0 (type 4, monster 2: Rodan) and A5A6, A5D7, A5D9 (type 5, monster 3: Angilas)
   - bank4 header, 8670, 8704 (the flyers are Mothra and Rodan), 898C, 89C6, 89CA, 89CE (Angilas), 8B12, 8B32 (Rodan)
   - bank7 DC1C: the strings are stored ANGILAS then RODAN, but the pointers cross
   - chr.txt: page $0C is the page of Rodan; page $0B is named by Angilas
2. 7:D99A PlayerBodyTypes: entry 3 ($0C) is correct. Entry 2 ($1A) is the stale one; type $0F is the routine for monster 2. $1A is 1:8940, which sets SCENE_DONE, so the level ends at once.
3. Headquarters: the cell that asks for the next planet is terrain 7 (value & 7 = 7). Cells 38, 52, 62, 70, 17, 30, 36, 63 for planets 0-7. Its level is value - 1, so terrain 6, the machine interior. Cells of terrain 0 with a difficulty lead to level terrain 7 (rock towers, battleship, living rock) and do not reach that question. Fix bank3 9790 and A40B, the bank6 header, and chr.txt pages ChrEarthSprites and ChrWarship.
4. bank5 A472 ResidueAfterPictures: stale copy of 2:A472-A47F.
5. bank7 FC32: operand of a cut branch; as a BCS it would reach 7:FC51.
6. bank2 807D: searches slots 24 down to 2, not "from 1 up". It and 8556 read one slot too far; slot 24 overlays objFlags[0] and objY[0], which are non-zero while a player exists, so it is not chosen.
7. bank2 9450: effect traced. It sets the X velocity of the removed object; the wipe on the next frame clears it.
8. bank7 DCEB: cannot show its text in this ROM. The text uses ASCII+1 tile codes and no CHR page has that font. The names do not look like this game's.
9. bank7 EC48 and ram.txt $05: $01 starts the duel in $017E, $10 skips to the next planet, $20 does nothing. No located setter: pad 2 is cleared in UpdateInput, the only located reader of the pads.
10. Sound $9A/$9B: no stream of the 70 sounds uses them.
11. 7:E92A and 7:E977: M0NSTER 0 leaves only King Ghidorah on Earth and resets both players to level index 0. DESTR0Y ALL M0NSTERS raises the players to index 7 as well.
12. 3:9BAE: clearing the board is not needed. No enemy may stand beside the cell, and every living player monster must leave. The next board restores full life, also to a defeated Mothra.

## Progression
| Milestone | Evidence |
|---|---|
| Level clear (level $08, Mothra) | natural, replayed from power-on |
| Passwords DESTR0Y ALL M0NSTERS, M0NSTER 0, JUP | natural, typed with the pad |
| Planet 0 to 1, 3 to 4, 6 to 7 | patched start (planet, cells, lives, PC=$EAD1), then pad input |
| Planet 7 to the ending | same patched start, then pad input |

## Still open, and why to stop
- A whole planet or the ending from power-on by play only: needs ground levels with Godzilla and duels on each board. The transition code has now run, so it would add no structure.
- 1:9C60 (bullet registered for both sides) and 4:9A27 (Baragon state 4x): not examined in this pass. Both are questions of intent in code that is already classified and described.
- 0:86E0, 1:81D0, 3:9C24, 4:81BE: no reader found. No static reference left to follow; plain data is enough.
- Origin of the $4000-$5FFF program and of the staff roll names: not recoverable from this ROM.

Not checked: planet changes from planets 1, 2, 4 and 5; the remaining words typed with the pad; 4:9A53 at run time (settled from the instructions). The 251 gaps that have a direct reference were covered by the automatic searches only, not read one by one.

Toolkit: no new issues. TI-1 to TI-3 unchanged.

Housekeeping: analysis/scratch was not emptied; the cleanup command was denied by the permission system. It holds only disposable snapshots, logs and pictures (regenerated by boot.py and the other scripts). Everything cited is in analysis/redirect/r1-a.

# R1-A2: bounded play tests for the commentary questions

All runs use the auxiliary emulator (emu_watch.c = analysis/tools/emu.c plus a log of PPU pattern writes and hatch drawing). Nothing was repeated in the toolkit emulator. States are artificial: stage and loop are patched at stage load, players are invulnerable, inputs are seeded random.
Build: `gcc -O2 -w -shared -fPIC -o scratch/emu_watch.so analysis/redirect/R1-A2-play-tests/emu_watch.c`. analysis/tools/aux.py also needs scratch/emu.so.

| Question | Test | Result |
|---|---|---|
| Hatch write to $14xx (5:ADA8) | hatch.py, 6 runs (hatch-results.txt) | Not reached. Needs a top left address of $23xx; the highest seen is $22B4 |
| Hunter headings (6:B354) | stage5.py 0 11 | All 10 hatch hunters start with heading 0-3, equal to the hatch direction |
| Type $51 | stage5.py 0 11 | Invisible spot that drops a power capsule when shot |
| Battleship state 4 | loops.py and list of state writers | Never entered; states 2,3,5,6,7 seen |
| Sine tables E939, E951, E9A9 | loops.py, operand search | 0 bytes read; no operand or pointer table reaches them |
| Later loops, endings | loops.py (loops.txt, loops.png) | All six stages run in loops 2 and 3; ending from each loop |
| Stage 1 boss | boss1.py 11 0 (stage1-boss.png) | Brain with arms; destroyed, stage cleared |

**Hatches.** Only type $56 uses the picture routine. A hatch scrolls with the wall, so its spawn scroll value fixes its row: 25 - scroll/8. The 13 spawn records give rows 1-21; the branch needs row 24 or lower on the screen. Forcing hatches into the destroyed state (option w) also drew every wreck without the branch. $14 is 20 in decimal, so `#20` written for `#$20` would explain the value; that is a guess.

**Hidden spots.** 26 spawn records, all in stage 5, pages 22-28, ObjDrop $08 or $0C: bit 3 = drop an item, bit 4 clear = capsule, bit 2 = first loop only. For this test the ship was held level with the spot.

**Uncalled entries.** entries.txt searches every address and address-1 as a word. Hits are inside sound, picture or instruction bytes; the dispatch tables hold none of them. There is no RTS trick and no other computed jump (R1-A1). Conclusion: no way in found; "never used" is not claimed.

loops-coverage.pkl holds the executed offsets of loops.py (57 instructions not in the older store). The older store was not changed.

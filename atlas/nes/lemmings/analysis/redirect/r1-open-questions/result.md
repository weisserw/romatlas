# Result
"Natural" = controller only. "Assisted" = level selected by RAM and, where a skill was used, cursor written; the level itself ran unedited.
"Artificial" = other RAM edits, listed.

| Q | Result | Kind | Evidence |
|---|---|---|---|
| Q1 | Fun shows FUN; Tricky 1, Taxing 1 and Mayhem 1 show no rating | natural | exp1.py, briefings-four-ratings.png |
| Q2 | Digger is used up (10 to 9) with no digging on floating, drowning, splatting, snap-trapped and column-trapped lemmings. Floater keeps wLemmingNext = 6 after landing and walks on; a second digger works. In both traps the write moves the index into the height table to 6, so the rise is cut short and the body ends lower; removal still happens | artificial (skill count, slot; floater: other lemmings removed) | exp2.py digger, exp3.py floater |
| Q3 | State 12: four updates, then walking (Tricky 4, climber). State 20: 24 height steps, then removed (Taxing 4, no input). State 21: seven updates between Y 72 and 74, then removed (Fun 25, no input) | assisted | idle.py, exp3.py shaken, exp2.py climb, states-12-20-21.png |
| Q4 | A collapsing floor. Tiles $C8-$CB have class 0 but solid collision masks. The last frame blanks $22F6-$22F8, and lemmings fall through and leave the map at the bottom. Fun 16 contains no class 5 tile | assisted, no input | exp3.py trigger, trap-kind2-frames.png |
| Q5 | Class 2 erased in tilesets 2, 3, 4, 5 (one or two tiles); class 1 unchanged in tileset 4 (Fun 14). Tileset 1 not completed: the bomber fell off the map | artificial (bomber count 9, slot) | exp2.py explode, explosions.png |
| Q6 | No lasting wrong tiles. Builder: tile $7A for 3 frames during one step, then $70. Basher and blocker start at once. A shrug always begins at Y mod 8 = 0, because bricks come in 16s and obstructions are tested only there, so a basher never walks first | artificial (skill counts, slot) + static | exp3.py shruganim, exp2.py shrug |
| Q7 | LoadLevel, DrawLevelMap and helpers, PlaySong, states 12/20/21 and trap kind 2 traced; 494 instruction starts new against pass 001; no fetch outside Code regions | natural for Fun 1 load and song, assisted for the rest | trace_load.py, new-observed-offsets.json |
| Q8 | Tricky 11 completed 6/6, code XCSDCX. Taxing 11 completed 10/10, code BHYWKL. Mayhem 18 played to time-out, 3 of 13 saved. Taxing 24 ended at 5 of 14. Snapshots were used to discard bad tries in Taxing 11 and Mayhem 18 | assisted | solve.py, taxing11.py, mayhem18.py, three end screens |
| Q9 | See below | static | residue.py, buffer_model.py, residue2.py, residue3.py |
| Q10 | US 1992 well supported, not proven by a dump comparison | static + sources | gameplay.md |

Side finding (Q6): a miner or digger assigned at the edge of a staircase falls before it is aligned, becomes a walker and loses the skill. LEMMING_ALIGNING stays set; no effect found.

## Residue sources
| Region | Range | Source |
|---|---|---|
| Bank 0 | all 504 | EndingCrowdPatternTiles+3160 (CHR), same offset within 8 KiB |
| Banks 1-4 | last 1,424 | 1,140 bytes LevelPreviewTiles from +4620; 180 bytes older LevelPreviewTable, every pointer $190 higher, same CHR banks; 104 bytes ending crowd tiles |
| Bank 2 | +0, 1,776 | bank 1 at the same address (masks, classes, miner edges) |
| Bank 3 | +0, 408 / +408, 1,776 | bank 2 / bank 1 at the same address |
| Bank 4 | +0, 1,648 | bank 1 at the same address |
| Bank 5 | +0, 2,468 / +2468, 180 | LevelPreviewTiles from +3292 / the older LevelPreviewTable |
| Bank 5 | +2648, 104 | no source found |
| Before cutscene code | all 485 | no source; bit statistics change exactly at $9F00 |
| Bank 6 | first 113 or so / rest | shifted palette bytes / no source |
| Bank 7 $FB45 | all 779 | equal to the older image in CHR at the same address; its own origin unknown |
| Stub gaps | 23 each | equal in all banks and in the older image; origin unknown |

This fits banks being written over a buffer that was not cleared, with an older bank 0 whose preview data stood $190 bytes higher.
That mechanism is an inference; the equalities are measured. In the unexplained parts single bits are strongly biased (up to 1.00 set) and
change at page boundaries, which suits uninitialised memory; also an inference. Code scan: longest plausible instruction run 10, no coherent routine;
real routines of similar size give 36 to 139.

## Older program image in CHR
It is real, coherent older code at the same origin ($E000-$FFFF). It differs from bank 7 by one edit: menu block $B3 (tiles F8 F9 FA FB, 4 bytes at $F4C9)
was still present and used at MenuMetatileMap+45. Removing it moved all data up to $FAC6 by 4 bytes, which explains the changed operands. Two more
bytes differ at old $F800 and $F900 ($18 and $26 where the text has a space). CPU fetches cannot reach CHR ROM, so Data stays right.

# Redirect r3-acceptance

Input: generated/pass-003 (100% classified) and commentary/source (sha256 01276a7e...). Nothing in the map, state, commentary, ROM or toolkit was changed.
Question: can the result be accepted as complete, or does a useful step remain?

## 1. Third read

sample.py, seed 0x33A11, ten per bank A-F, probability by length. 60 of 550 eligible routines, 2306 of 12421 instructions.
Excluded: the 72 routines of r2-review and the three units of the round 3 spot check that are named in its records. Its other 15 units were not recorded, so an overlap with them cannot be excluded.
The code was read first, with comments, own name and local labels hidden. Names of called routines and RAM were visible.

| Set | Read | Material | Minor |
|---|---|---|---|
| Fresh sample | 60 | 0 | 3 (AlignToSlope, JumpUpdate_button_down, ScriptOp_GotoUnlessLeftOf) |
| Comments with counts or limits, outside the samples (claims.py lists 250; code and comment both visible) | about 110 routines and 8 tables | 0 | 1 wrong fact of small effect (ResetPpuAddress) |
| Stage handlers against table B:A3E9, script comparison of stage ids, animation, goal and camera lock | 53 | 0 | 0 |

Rate: 0 of 60 material (95% upper limit about 5%). With r2-review, 1 of 132, or 0.8% (upper limit about 4%).
ChooseNextNode was a wrong count. That class was followed in the second row: no other wrong count was found. ResetPpuAddress is a wrong hardware address,
so all comments on PPU, mapper, NMI and sound registers were then listed and the main routines compared: no other case. The remaining entries of the 250 were not read again.

## 2. Open items

| Item | Own check | Verdict |
|---|---|---|
| PRG checksum 43E7 | The CHR checksum 4E37 is the plain big-endian sum, and header bytes FFF2-FFF9 sum to 0. So the convention is known and only the PRG sum (98C3) differs. New tests: bytes swapped between FF and 00 (would need 12508 bytes; padding has 2528) and sums of bank subsets (3 hits, 2 expected by chance) | The PRG was probably changed after the sum was made, but one ROM cannot show it. Stop is sound |
| Debug menu route | open_items.py decodes all stores to $70, $8C and $FF. 0B is stored at A:AA55 (world select, substate 0A), A:AA6E and A:AA77 (uncalled), A:BCA8 and B:B91E; 0C only at B:B507. DebugReturn becomes nonzero only at B:B539. Indexed zero page stores do not reach these bytes | Sound |
| Unread tables | Operands into each block and split immediate pointers: none | Data role stands; reader unknown |
| Uncalled routines | Same search for their addresses: none. The first 20 bytes of all 28 entries were viewed: ordinary code. r1-semantics read them in full and r2-review also searched pointer words | Sound |
| Ids 28, 2E, 38 | Motion pictures viewed again: white arched crawler, orange wriggling thing, striped ball | Description is all the ROM gives |
| Flag $20 | All stores to ObjFlags grouped by value, title table and inline objects included: no value has the bit | Sound |

## 3. Weak classifications

All 39 regions below 0.95 confidence and the 14 padding regions were viewed (first 20 bytes of each). Padding is only FF (2528 bytes). Residues have the record shape or text of their neighbours.
D:B0C2 and the two lead bytes D:B600 and F:E4BF have no operand. No role, kind or boundary was refuted.

## 4. Runtime transitions

flows.py starts from scratch/ig.snap and loads stages through the game's own return contract (ReturnStage, ReturnScreen). Positions are patched, so this shows mechanics, not natural reachability.

| Flow | Result |
|---|---|
| Stages 01 and 03, hidden egg to bonus areas 59 and 5E | Key, lift, bonus area, fall by ordinary input, return to the saved screen without losing a life; the egg stays used |
| Stage 20, item room | Bees as first gift, return, room marked as used |
| Stage 21, warp room | NO returns to the stage; YES leads to the world map and a walk of 128 frames |
| Stage 15 goal to stage 00 | Tally, node marked F0, egg of one life picked, walk from node 18 to 11, item screen, next stage |
| CONTINUE | Stock kept only with bees and a held direction (three cases) |

Two attempts failed and are kept: stage 07 (egg outside the start view, eggs.log) and a death before the goal (chain-attempt1.log).
All observed behaviour agrees with the comments.

## Files

sample.py, cmt.py, rd.py and claims.py (reading), open_items.py and its log, flows.py with chain.log, eggs.log, egg_b.log and cont.log, captures/, corrections.json (E01-E04).

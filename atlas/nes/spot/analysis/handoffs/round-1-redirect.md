# Round 1 redirect handoff

- Input: pass-001 (131088/131088 classified, 0 unknown). ROM, maps/, state, commentary/ and toolkit unchanged.
- Proposed: one boundary change (R1-C1, data to data), five text corrections (R1-T1 to R1-T5). No byte changes between code and data.
- Evidence and scripts: analysis/redirect/round-1/ (static_checks.py, model.py, model_stats.py, rt.py; one JSON per run).
  Runs with RAM or register edits show mechanics, not natural use. level5 and the first bonus run used buttons only.

## Challenge review
| Claim | Test | Verdict |
|---|---|---|
| All mapped code | Every region decodes to its exact end with official opcodes only; every direct branch, call or jump lands on an instruction start; no code runs into data | Stands |
| Eight pieces without a caller | No operand, branch or immediate pair names an entry. The entry address (or minus 1) occurs as a word only inside clip data in banks 2-6. $E07D counted correctly on 3 boards; $E8D2, $E1DA and $F0BF returned cleanly; the other four are a JMP to an instruction start after a JMP | Stands as code; reachability not shown |
| $C8E5 (4 bytes) | As code it needs the unofficial opcode $03, used nowhere in mapped code; no reference | Stands as data. A default seed for the generator that follows is only a guess |
| $AE59 (8 bytes) | Four words equal $23C0 plus the offsets in the table after it | Stands |
| $B10A stream | Complete stream filling the gap between two named ones; its second instrument is also used by the stream before it | Stands |
| $BBB3 text, bank 2 | No reference | Stands |
| Bank 1 stub remainder | Same bytes as working code in banks 0 and 2-6. Execution can enter this bank in mid-stub and fetches $BF32-$BF3B, but the copy loop starts with a chance X (failed for 0, 1, 5, $15; worked for $80) | Stands as code; the stated reason is wrong (R1-T2) |
| Stubs in banks 0, 2-6 | Reached Reset in all 11 mapper states that start or continue in them | Stands |
| LZSS bounds | A second decoder ends 60 of 60 blocks exactly at the region end | Stands |
| Padding | 17 uniform runs. Those after a 0 follow a parsed end marker | Stands, except the start of the $FF run in bank 1 |
| PeriodTable, 80 words | Pitch formula fits 72 words. Sound $14 reads word 75, an $FFFF | Correct the extent (R1-C1) |

What these tests do not rule out: a computed jump from code nobody has mapped. None exists in the ROM as classified, and the
only indirect jumps go through known tables or through pointers stored by known code.

## Questions from commentary
1. Levels: 1-2 are identical and 3-5 are identical. Measured on 8 boards, and follows from the compares.
2. MoveKind: the misprediction is real. Measured: the ROM follows the slip on two boards where it changes the choice. By the
   model it never matters with two players, and changes 21% (three players) or 28% (four) of choices on random boards.
3. Top edges: never visible. Reasoned from the draw order; measured on 16 of 16 shared edges.
4. BonusCell 49-255: no bonus cell. Reasoned from the compare; one control run agrees. New: the first game always uses cell 11.
5. Music: the clock does reset, after 74 seconds. Measured. No time limit lasts that long.
6. No input reaches sound $14 (all PlaySound callers and MoveSoundByVector checked) or SpriteRowStep $10 (one writer, value 8).
   Reasoned. No caller was found for the eight pieces.

New: equal scores are decided by bit 7 of the call counter $FB, not by a random bit (R1-T1). The model with this rule matched
the ROM in 40 of 40 searches, including the random state.

## Milestones
Both visited: tie sign (two and four winners, edited board) and a level 5 computer turn (buttons only). See analysis/scenarios.json.

## Still open
- Purpose of $C8E5, $AE59, $B10A, $BBB3 and the unread RAM bytes: no consumer exists, so there is nothing left to trace.
- Whether a real MMC1 board ever powers on with another bank at $C000: a hardware question the emulator cannot answer.
- The 827 instructions not fetched in sampled tracing: all are static code with checked flow; TK-001 makes a full run slow.
No further classification question has a credible next test. Toolkit issues: none new.

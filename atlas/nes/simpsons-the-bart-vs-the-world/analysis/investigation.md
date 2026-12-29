# Investigation ledger

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown). Round 1 ended with 7 bytes unknown; see the last section.

Execution coverage (separate from classification): 39279 of 73288 code bytes executed (53.6%); 17395 by controller input alone, the rest only after RAM patches. Coverage is sampled, so a byte not listed may still have run.

## Method and strength of evidence
1. Bank-aware recursive traversal from the vectors, the 18-entry game state table 1F:FA68, handler/trigger/dispatch tables and pushed return addresses.
2. Format parsers for data. Strong internal checks: all parsed compressed screens decode to exactly 1024 bytes; 22 of 23 room maps parse and tile end to end; dialogue and credits decode to readable text.
3. Execution check: 14,440 distinct executed opcode addresses, none disagreeing with a static instruction boundary. Most came from RAM-patched stage loads and are marked artificial.
4. Remaining referenced tables are bounded by the next consumer or neighbour. Their start and purpose come from the reading instruction; their exact length is inferred.
5. CHR ROM is mapped as 32 blocks of 256 tiles after viewing rendered tile sheets.

## Correction made at pass-004: code filed as data
Cause: a table starting at a named operand was extended to the next consumer or known neighbour, so code after the table was absorbed. Pass-003 and earlier contain the error.

Screen (tools/screen.py, results in embedded-code-screen.json): every start offset in all 3,981 non-code structures plus fill. Paths were followed to a terminator, rejecting illegal opcodes, BRK, misaligned branches, unknown call targets and absolute operands outside valid ranges. A second pass merged adjacent data and allowed unknown call targets; a third listed 1-2 instruction runs and region tails. The first run gave 170 hits in 103 regions; every printed hit was read by hand.

| Range | Bytes | Change | Reason and caller status |
|---|---|---|---|
| 1F:E1AD-E1E4 | 56 | data -> code | screen-position routine calling $DBDD, $DBB2 and $D9EF; no caller, pointer word or execution found. Mask table is E194-E1AC, 25 bytes |
| 1E:DBAC-DBB1 | 6 | data -> code | LDA $54 / CMP #$79 / BCC $DBCB, falls into $DBB2, mirrors $DBD7; no caller found. Song threshold table is DB94-DBAB, 24 bytes |
| 17:A803-A816 | 20 | data -> code | compares object Y with $0552/$0558, clears $83,X, branches to $A817; no caller found. Preceding table is A7AF-A802, 84 bytes |
| 00:9661, 04:936A, 06:902D, 07:AE0A, 08:84D6, 09:A7E8, 1F:E66E | 7 | code -> unknown | lone $60 between finished code and a table: unused RTS or table byte |

The other 161 hits were rejected as chance decodes inside tables, text, tile maps or trigger lists. Converse check: each unreferenced routine was listed and read; the rest have coherent register and RAM use, so they stay code with no known caller. Lone RTS bytes between two code blocks also stay code.

## Findings
- PRG is used as 16K pairs (`$D40D`); pair F is fixed. Pairs 0-4 hold stages, 5 dialogue, 5, 6, 7, 9, C, D and E also room maps, 8 menus and mini-games, A sound, B player code and object scripts, E screens and RAM overlays.
- 1D:B0FF-B4B7 is six code overlays copied to $0200. ROM coverage there is zero because the copies execute from RAM. Overlays 2 and 3 contain MMC1 register code that no caller selects.
- 14:83B6 is a BIT-absolute opcode that skips the overlapping entry at 14:83B7; it is stored as one data byte.
- Player pose tables 17:AAC7-ACC0: resolved by a ROM read watch and the pointer setup at 17:B97E (12x17, 7x14 and 12x17 columns by player form).
- 11:ADFB maps each world-map spot to a game state and stage entry.
- Room 10 in the room table points into the text decoder and does not parse; state 9 entries 2-3 that load such data are invalid and were excluded from coverage.

## Open questions
See leads.json.

## Round 1, redirect (input pass-004; map unchanged)
Records: analysis/redirect/r1-attempt1/ (unknown-ledger.json, unreferenced-after-terminal.json, evidence/). Leads L010 to L015 are new. Most runs patched RAM and are marked artificial-state in scenarios.json.

- **Seven unknown $60 bytes:** each is best explained as an unused RTS (L010). This is static inference; none was executed. 08:84D6 has the weakest support, because the three bytes after it have no reader.
- **Stage exits:** the MAP sign (1F:ECBB) is the normal exit. It returns to the map, records the item and opens the next spot, without a tally. 1F:ECAC is the boss finish and leads to the tally.
- **Valley MAP sign:** room 1 hides it on entry (HideRoomOneExtra clears bit 7 of $05CE). The setup for start record 1 shows it. In the emulator it works only with the bit set.
- **Bosses:** all four were beaten with real collision hits after moving the player or the ball in RAM. Both endings were read to the last page. The pie game follows the full ending.
- **Hidden features:** the dedication, the Soundstage 3 names and controller 2 are confirmed. The bonus menu is the PRACTICE choice of the title menu, so it is not hidden.
- **Junk page 4 list (07:A332):** confirmed. An invisible wall stops the player at X=$4FB in row 4, and page 5 has none.
- **Tables:** exact boundaries are in L011, tables that turned out to have a reader in L012, and those still without one in L014.
- **Rooms 16, 17 and 20:** no code selects them, but they draw when forced (L015).
- **Uncalled routines:** 72 roots reviewed; all stay code with no known caller.
- **Failed attempts:** the first Snow Burns run tested the wrong object slot, the first exit teleports read the zone rows and columns in the wrong order, and the first valley sign tries ran while the sign was hidden.

## Round 2, disassembly (pass-004 to pass-005)
Records: round-2-changes.json (every changed region and label), round-2/ (run logs), tools r2_apply.py, r2_cov.py, r2_watch.py.

### L010: the seven lone $60 bytes, reviewed independently
Checks made for each byte: all 16-bit words in the same 16K pair and the fixed pair that equal the byte's address or lie within 3
of it; indexed operands with a base up to 40 bytes earlier; immediate low/high pairs; the start of the next structure; the code
before it; a ROM read watch over 24 frames in the matching stage or arena (no hit; weak evidence by itself).

| Byte | Decision | Decisive points |
|---|---|---|
| 07:AE0A, 09:A7E8 | Code | Both close the same setup loop with JMP $E1EF, then $60. Four of the six JMP $E1EF in the ROM have this $60; at 00:828B and 06:83A7 it lies between two code blocks. The next table is read at byte+1 (07:ADFA, 09:A7D8). |
| 00:9661 | Code | After JMP $EE14. The zone rows behind it start at $9662 in two pointer blocks. |
| 04:936A | Code | After a one-byte empty object handler. $9361,Y is the only indexed operand near it; Y is |heading|>>4, at most 8, and reaches only $9369. The zone rows start at $936B in two pointer blocks. |
| 06:902D | Code | After an RTS. The zone rows start at $902E in three pointer blocks. |
| 1F:E66E | Code | After JMP $D9EF. The colour table is read as $E66F,Y, and every caller passes Y=0. |
| 08:84D6 | Code, confidence 0.8 | See below. |

08:84D6, tested as element 0 or prefix of C2 B2 A2 at 84D7: the bytes 84F3 (A3 93 83) and 9551 (5A 4A 3A) are line lists for
floors 1-3, indexed by the high byte of the player's Y. Floors are $F0 apart, so each value is $10 lower than the one before.
C2 B2 A2 has the same step ($1C2, $2B2, $3A2). An element for floor 0 would be $D2, not $60. In both lists with a reader, the
operand is table-1 and that byte is the RTS of the code before; the watch saw 08:84F2 being read that way. No operand or word equal
to $84D6 exists in pair 4 or the fixed pair, so no reader at table-1 was found either.

What remains: this is inference. No byte has a caller and none was seen running. The rival reading, a stray data byte, is possible in
principle: 11:AB75 ($FF after a JMP, never indexed) is one. This corrects the redirect claim that the ROM has no single-byte data
orphan. Known unused data bytes hold $FF, $00, $08, $38 or $4B, never $60, and $60 makes up 0.4% of small tables. Unused RTS bytes
between two code blocks occur 16 times, in every 16K pair that holds one of the seven. Another correction: 00:828B, 06:83A7, 04:98C4,
1E:CB1C and 1F:EB21 are themselves unreferenced, so they are examples of the same habit and not proof from a caller.

### L011 to L013
- Applied after reading each consumer. Two statements in L011 were wrong and are corrected in the map: 02:89B7 and 02:89BD are each a
  pair of 3-byte records (room, vertical scroll), record chosen by scroll direction; the last instrument envelope (14:919E, 32 bytes)
  runs on through the 8 bytes at 14:91B6, which 14:805A also reads as a table.
- New format facts: 17:A7BB is 18 lists because the 24 pointers name exactly 18 starts, 4 apart; 03:B66F is 4 records of 6 bytes.
- 07:A332: the two shared bytes stay a separate region, because the page 5 list starts and ends there.
- Metatiles: the row drawer writes the first and second table side by side, and the column drawer writes the first and third one below
  the other. So the second table is top right and the third bottom left. 45 room labels swapped.

### Coverage of the redirect scenes
The redirect scripts were run unchanged through r2_cov.py. When a 6-frame window showed a new state, the window was rewound and run again
with tracing; the replay ended in the same RAM every time. 13,647 distinct opcode addresses were traced, 2,952 of them new. All 17,392
known executed addresses fall on instruction starts of the map and none in Data, Text or Padding. The boss logs for three fights are
identical to the redirect logs. Opcodes seen only between sampled windows are missing from the figure.

## Round 2, redirect phase
Checked with scripts written for this pass (tools/rr_*.py); output is in redirect/r2-attempt1/.

- Map: an independent decoder found no gap, overlap, illegal opcode, cut instruction or target inside an instruction. 12 calls from the fixed bank need bank context, and 9 targets are RAM overlays. The JSR sites that fall into data are the known inline-argument calls, and 14:83B4 falls into the BIT skip byte at 14:83B6.
- 17 operands point into code. All are base addresses 1 to 4 bytes before a table.
- Weakest classifications: no new reader or caller for L014 tables, uncalled code or 08:84D6. None was changed.
- Table ends: comparison with parallel tables and pointer targets gave the seven corrections of L016. Bytes shared by two tables need no split: LightningSky index $0D, DynamiteFlipsLeft index 7, the last start record.
- Original game data slips: three trigger zones with reversed limits (00:97AC, 00:97F3, 06:96AA), and flyer script 3 (04:8BF8) starting on a tail pointer.
- Commentary: list in L017. Verdict per sampled item in sample.json; emulator results in tests.txt. A separate set of 43 short routines with carry or zero-flag claims had no error.
- Cape at X=$5EA: a search and 44 running jumps failed (cape-search.txt, cape-jump.txt). A deck jump rises to line $3C2 and the cape is at $38B. The cape at X=$30 is reachable from the boom at line $360.

## Round 3, disassembly (pass-005 to pass-006)
Records: round-3-changes.json, round-3/ (screens before and after, coverage), tools r3_apply.py, r3_screen.py, r3_index.py, r3_ptr.py, r3_ctx.py, r3_dis.py.

- **L016:** applied after reading each reader. One refinement: script 08:8F0D needs the $FF at 8F11. The table after it is read as $8F11 + 4*target + count with count 1-3, so 8F11 is not an element.
- **Why earlier passes missed these:** tables were started at the operand. That is wrong when the index starts at 1 (the first byte goes to the table before), when an absolute operand names one element, and when one routine reads two alternating blocks.
- **Screen 1, operand base:** 735 ROM reads in code. 582 bases were a region start, 136 fell inside a data region and 17 on code. All 153 were read.
- **Screen 2, index range:** for all indexed reads the setting of the index register and the loop bounds were listed and read. This finds one-based tables whose operand happens to be a region start.
- **Screen 3, pointers:** immediate pairs, pointer words and low/high tables. It found the L016 scripts again and 14:8D39.
- **Corrected:** 20 groups (L018), listed in handoffs/round-3-disassembly.md.
- **Mismatches left, explained:** record fields and high bytes of words (+1 to +10); one-based tables (operand on the byte before); 14:853D and 1E:DC4E with index from 2; 1F:E1FF with index from 4; 17:AAE9, row 2 of the pose table; 03:BED4 with room number from 3; 1C:8006-800B, read by RAM overlay code from the header of whichever pair is mapped; $E18C and $E6DF elements read by absolute address.
- **Not boundary errors:** loops at 00:9415 and 10:8D6E copy one byte more than the table holds. The loop at 04:81FF copies 72 bytes, 04:9F63 and the row at 9F9F together. Entry 4 of 00:87B8 and the second half of 04:89D8 lie outside the masked index but continue the same series.
- **08:8F84 ($60):** the table before it has three floor entries (86 76 66), as in all five floor lists of this pair. A lone $60 also stands directly before the first zone row table in three other pairs. No operand or pointer names it. Accepted as an unused RTS, confidence 0.85; a stray data byte is not excluded.
- **Coverage:** junk exit and cape routes replayed to the expected end state. 6,783 opcodes traced, all on instruction starts of the map.

## Round 3, redirect phase
Input pass-006. Scripts: tools/r3r_*.py. Output: redirect/r3-attempt1/. Map, state, commentary source and ROM were not changed.

- **Accuracy sample:** seed 904177, 129 items (69 routines, 42 tables, 18 routines with inner notes) from all 32 banks. 5 are wrong (3.9%), 7 are wording nits. 17 items were also run in the emulator and 15 compared with pictures. Verdict per item: sample.json.
- **Siblings:** all handler type numbers (107), the table sizes of all 22 rooms, all motion script ends and the start of every phrase were checked by script. This found AnimScript83 and the room length words. 63 comments that give a number of frames, steps or lines were listed; about 20 were read again and all are right.
- **Mixed ADC and SBC:** the commentary phase did not save its list of 23 places. A wider search gives 29 places, and all 29 were read. No comment is wrong. ReadTileAtPlayer (04:83CF) was also run for seven lines on pages 0 to 2 and does what its note says.
- **Finer boundaries (L019):** all four are right, but optional.
- **Room length words (L020):** each screen map has its own length word. The map now counts it as the end of the column table.
- **AnimScript83:** the two bytes behind its $FF are its tail address ($9833) and also the first two bytes of script 43. The emulator loads both that way. The boundary is right; the comment is not.
- **HideValleyMapSign:** the call in EgyptStages_Main has no effect, because SetupEgyptRoom returns A = 0. The call in EgyptStages_Init loads RoomId first and works.
- **Continue screen:** not reachable. See the handoff.
- **Balloon:** the object that rises on the game over screen is a balloon. This closes the open question at 11:B4EF.

## Round 4, disassembly phase
Input pass-006, output pass-007. Script: tools/r4_apply.py; it stops if any check below fails.

- **L019, patches in bank 10:** a patch is a size byte and columns * rows tiles. The word at 9932 is 9934, and 1 + 3*6 bytes end at 9947. The words at 9996 are 999A and 99A1, and two patches of 1 + 3*2 bytes end at 99A8. The table addresses 9932 and 9996 are in the records at 11:A5E9, read at 11:A615.
- **L019, motion scripts in bank 16:** all 86 pointers were followed. Script 31 is 993C (9 bytes), and 9945 (9) is the tail of scripts 21 to 26. Scripts 84 and 85 are 9955 (7), and 995C (9) is the tail of scripts 27 to 31.
- **L020:** LoadRoom adds the first word of the column table plus 2 (ADC #$02 at 1E:C0D1) to reach width and height. The two bytes it steps over are width*height+4 in all 22 rooms, and that is also the size of the screen map with its word. The rest of each column table is a whole number of 15-byte columns.
- **Second parts:** the column table crosses an 8K bank boundary in rooms 1, 14, 15 and 16. There the second part lost the two bytes; the first part is unchanged. No length word crosses a bank boundary.
- **Room 10:** its header pointer (pair $05, $8F93) does not lead to a room map, as noted in round 1. It has no such regions, so nothing was changed.
- **Not changed:** the evidence text of the second parts still says "length word then 15 metatile bytes per column", although the word is in the first part.

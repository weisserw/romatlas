# Round 1 redirect handoff (attempt r01-a1)

Input: checkpoint pass-001 plus commentary round 1. The ROM, state.json, maps/current.json and commentary/ were not changed.

## Result
- Classification stays at 100.00%. Unknown-byte gain: 0.
- 19 map corrections are ready, 17 firm and 2 optional. They cover 8,807 bytes; 37 bytes change kind, the rest are boundary changes.
- The whole batch was applied to a scratch copy of the map: `map validate` ok, `verify` byte identical, 1,674 regions become 1,673.
- The comment corrections below are ready for commentary.

## Proposals for disassembly
Machine-readable: `analysis/redirect/r01-a1/proposals.json`. Ranges are file offset + length. Use provenance Static.

| ID | Lead | Old | New | Bytes changing kind | Evidence | Context |
|---|---|---|---|---|---|---|
| P-01 | L-008 | 16409+4 Padding; 16413+3 Data | 16409+3 Padding bank1_head_fill; 16412+4 Data PausePictureTable | 1 | Words $8471,$84D2. RAM stub from 5:8734 reads $800C,Y and $800D,Y with bank 1 at $8000; 5:921F calls it with Y=2 | bank 1 at $8000 |
| P-02 | L-009 | 122828+67 Data; 122895+13 Data | 122828+80 Data table at 7:DFBC | 0 | 7:DF73 reads across $DFFF in one run; $DFFF is referenced only by STA to MMC1 (2:8146-8156) | bank 7 fixed |
| P-03 | L-009 | 24541+50 Data; 24591+8 Data | 24541+58 Data table at 1:9FCD | 0 | Script at 1:9FD6 is 1+4*12 bytes and ends at $A006; $9FFF is referenced only by STA to MMC1 (7:C556-C566) | bank 1 at $8000 |
| P-04 | L-010 | 26626+14 Data; 26640+18 Data | 26626+32 Data table at 1:A7F2 | 0 | 1:A798 reads all 32 bytes as one table; 7:C40A reads $A800 only with bank 6 mapped | bank 1 at $8000 |
| P-05 | L-010 | 108560+2560 Data; 111120+730 Data | 108560+3290 Data SideObjectFrames | 0 | Metasprite walker tiles the whole run; metasprite at 6:B1DE crosses $B200; 7:C417 reads $B200 only with bank 1 mapped | bank 6 at $8000 |
| P-06 | L-011 | 117019+4 Data; 117023+26 Data | 117019+30 Data CompassTemplates | 0 | Five 6-byte records read with X=0,6,12,18,24 (7:C87B-C899) | bank 7 fixed |
| P-07 | L-011 | 115543+6 Data; 115549+8 Data | 115543+14 Data range pairs at 7:C347 | 0 | Seven low/high pairs indexed as a whole (7:C30E, 4:B483) | bank 7 fixed |
| P-08 | L-012 | 130700+14 Data; 130714+4 Data; 130718+25 Data | 130700+16 Data hex digit tiles; 130716+27 Data level-select pairs | 0 | 16 tiles E4..9E, then 13 pairs from 00 00 to 49 0F and $FF at 7:FE8C | bank 7 fixed |
| P-09 | L-013 | 34492+256 Data | 34492+208 Data EnemyCounterRecords; 34700+48 Data counter panel template | 0 | 26 eight-byte scene records, then the 48-byte template copied by 2:8614 | bank 2 at $8000 |
| P-10 | L-014 | 37179+37 Data | 37179+8 Data counter VRAM low bytes; 37187+27 Code stale_bank6_gun_fragment; 37214+2 Data cut-off JSR of the stale fragment | 27 | 2:90C6/90F1 index 8 bytes. The other 29 equal 6:9133-914F (inside FireAssassinGun); branches stay inside; the fixed table at 2:9150 cuts the last JSR. Unreachable leftover. Fallback: 29 bytes Data | bank 2 at $8000, 8 KiB view [4,5,14,15] |
| P-11 | L-014 | 28294+49 Data; 28343+89 Padding | 28294+48 Data gunfight reward pairs; 28342+90 Padding fill_before_AF00 | 1 | 24 types x 2 bytes (the behaviour table also has 24); the 00/FF alternation starts at 1:AEA6 | bank 1 at $8000 |
| P-12 | L-017 | 35622+1434 Data | 35622+1393 Data placement lists and pointers; 37015+41 Data stale copy of bank 6 | 0 | Last list (2:9054) ends at $9087; 2:9087-90AF equals 6:9087-90AF and has no reader | bank 2 at $8000 |
| P-13 | L-017 | 42840+1624 Data | 42840+1424 Data column set 2; 44264+200 Data stale copy of bank 6 | 0 | 178 eight-byte columns, highest id used 177; 2:ACD8-AD9F equals 6:ACD8-AD9F and has no reader | bank 2 at $8000 |
| P-14 | L-018 | 91188+24 Data; 91212+8 Data | 91188+32 Data SoundPeriodTable | 0 | 5:A145/A14A index 16 words (AND #$0F, ASL); $A43C on was read in play | bank 5 at $8000 |
| P-15 | L-018 | 54838+1220 Data | 54838+1028 Data dialogue lists; 55866+192 Data expression records | 0 | 3:8A98 computes $9A2A + 12*n, 16 records; the last list ends at $9A2A | bank 3 at $8000 |
| P-16 | L-019 | 81904+28 Padding; 81932+2 Data; 81934+2 Padding | 81904+26 Padding bank4_tail_fill; 81930+6 Data bank 4 vectors | 4 | Bytes 00 C0 00 C0 00 C0: NMI, reset and IRQ words, all $C000 | bank 4 if mapped at $C000 at power-on |
| P-17 | L-019 | 98237+79 Padding; 98316+2 Data; 98318+2 Padding | 98237+77 Padding bank5_tail_fill; 98314+6 Data bank 5 vectors | 4 | Same three words as bank 4 | bank 5 if mapped at $C000 at power-on |
| P-18 (optional) | L-018 | 97704+97 Data | 97704+73 Data VRAM string BD98; 97777+12 Data VRAM string BDE1; 97789+12 Data VRAM string BDED | 0 | Optional. Each is a separate inline-pointer target and ends with its own terminator | bank 5 at $8000 |
| P-19 (optional) | L-018 | 124738+300 Data | 124738+296 Data restart records; 125034+4 Data final-battle restart record | 0 | Optional. 7:E6D7 uses $E85A directly; the lists before it end there | bank 7 fixed |

P-10: if unreachable code is not wanted as Code, keep 37187+29 as one Data region named as a stale copy.
Label only, no boundary change: 4:80A3 (65715+16), probably an older restart-maze table (L-004).

## Comment and name corrections for commentary
| Location | Now | Correction |
|---|---|---|
| 2:8938, symbol $049E | clock "starts just under four minutes"; `battle_clock_running` | The display starts at 3:00 (2:8060). $049E is a separate counter of 167 seconds (2:8051). Suggested name `battle_seconds_left` |
| 2:88AA | defeat when the clock runs out | Defeat comes when $049E reaches 0; the display then reads 0:13 |
| 2:8488, 2:8A0F | random health value, `@strengthen_one` | The write goes to OBJ_STEP_TIMER ($0368/$0378, $0358/$0348): a random start delay |
| 7:E089 | a zone at least eight units tall is a doorway | Bit 7 of zone byte 1 means Up is required |
| 7:E192 | zone format | Byte 1: flag and top nibble. Byte 2: height nibble and width nibble |
| 2:ADA0 | left column then right column | Top-left, top-right, bottom-left, bottom-right (7:C77C, 7:CFC2) |
| 4:826D, 4:833D | Start steps back | Down steps back; rename `@check_start` |
| 4:AE50 | with a spare byte | Address, count 1, data $FF, terminator $FF; no spare byte |
| 4:85F4 | first-person code $30 | Side-view scene $30 |
| 4:86AB | `DoorToRoomForty` | The code is $45 |
| 6:88BB, 6:A44C | floating plate | Flat mine-like object lying at ground height in scenes $1D, $38 and $3C. Contact costs 80 life and removes it (7:FA1D, 7:F984) |
| 6:88CB | spawn not seen in play | The spawn list of scene $1E places it five times (columns $78-$7C) |
| 7:D6A4 | flag value $0C not seen in play | None of the 46 meeting records has it, so the shipped data cannot reach this routine |
| 1:8147, 1:8600, 1:8FDE, 2:83C7, 2:8A0F, 7:C100, 7:C10F, 7:DB07, 7:E089, 7:EBE4 | OBJ_* offsets | These pointers are not object records; use plain offsets |
| 1:8EA2, 1:946C, 1:97B7, 1:A72E, 1:AAD5, 1:AFC6, 4:86D1, 4:B4BB | `object_loop_index`, `dispatch_ptr`, `dispatch_ptr_hi`, `object_count`, `object_sprite_layout` with ,X or ,Y | These are object-field bases; the scalar names mislead |
| 2:912B, 2:8B16, 2:A748, 1:AE76, 5:A424/A43C and the "split is accidental" notes | old boundaries | Rewrite when the proposals are applied |

commentary/uncertainties.md can drop: meeting flag $0C, type 34, and the doubt about the maze message.

## Experiments
Two emulators: the helper interpreter and the toolkit (untraced). All start from patched states, so none shows natural reachability.

| Question | Patches | Result | Where |
|---|---|---|---|
| L-005 maze message | position, object count | Message opens with A, closes with B | helper, toolkit |
| L-006 jam at $0524 | level-select entry | Scene $44 door without a started maze skips the upload-stub setup; game freezes. With a maze started first it works | freeze: both; working case: helper |
| L-007 continue limit | $050F, life | $33: END picture, cold restart. $32: normal continue screen, counter $33 | $33: both; $32: helper |
| First sniper hit | scope position | Caption THE AIRBORNE HIT COMPLETED, then scene 03 | toolkit |
| Final boss | aim, life, battle timer | Beaten by the game's own damage code: phases 1 to 6, exit $91 | both, phase changes on the same frames |
| Final battle timer | life only | Defeat at frame 10,040 with 0:13 displayed | helper |
| END screen | exit code $DD | Cast roll, then END; staff roll skipped | both |

Evidence: `analysis/redirect/r01-a1/` (tk.json, tk2.json, tk3.json, tk-*.png, boss_sheet.png, scripts).
In the toolkit session `tk.json`, the entries l006* and end0-end8 are first tries that did not reach the target; use tk2.json and tk3.json for those two questions.

## Rejection review
- L-004: no reader found; 4:B1AE stays unexplained.
- L-015: the double decoding is real, but the map cannot hold overlapping decodes.
- L-016: the premise was wrong; all five bytes are used.
- More code hidden in data: ten candidates, one real (P-10). JSR/JMP encodings in data are the known RAM templates only.
- Never-executed code: every mapped region decodes to official opcodes, and every branch, jump and call lands on an instruction start or on a known BIT-skip entry. Static evidence only; it does not prove these routines run. Without any reference: the reset stubs of banks 0-6, 1:8147, 1:85B9, 4:9040, 4:B3E6, 5:906F, 7:C209, 7:C481, 7:D327.
- Padding: fill bytes without readers, except the bytes moved by P-01, P-16 and P-17. A single $EA sits before the fill at 6:A65E, 6:B4DA, 6:BEA0 and 7:FEDA.

## Open
- L-021: whether action 3 can select the missing fourth WarshipScripts pointer at 1:930D.
- Whether scene $44 can be reached from $40 without starting a maze (L-006).
- Side-view type 39: one small sprite; by code it stuns a standing player and refills life. Not identified. The object that falls for exit code $77 is also not identified.

## Not checked
- Commented code was read only in part, roughly a quarter to a third. Other wrong comments may remain.
- CHR tile classification, extracted text wording and music data contents were not reviewed again.
- No natural playthrough, and no new traced toolkit coverage. No claim about real hardware.

## Toolkit
TK-001 (slow NES execution) and TK-002 (documentation mismatch) stand. Neither blocked this phase, and there is no new issue.

## Next
- Another disassembly and commentary pass is justified, to apply the proposals and corrections.
- Another redirect round is not justified by the open items: they are low value and change no bytes. The best reason for one would be new errors found when commentary rereads the code not read here.

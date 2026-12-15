# Investigation ledger

Current to checkpoint pass-002. I-2 to I-7 describe pass-001-r2; where I-8 differs, I-8 holds. ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

## I-1 Method
analysis/tools/walk.py is a bank-aware static walker (constant tracking, far calls through $C10F, RAM overlays). Roots: vectors, the
two $8000 service tables (banks 10 and 12), object descriptors in bank 6, and dispatch tables, all in tools/config.py. Code is
whatever the walk reaches. Data ranges start at a structure with a named consumer (tools/datamap.py). build.py reports overlap
between the two; there is none.

## I-2 ROM layout
- MMC3: R6 -> $8000, R7 -> $A000; banks 14/15 fixed. Vectors NMI $EF46, RESET $EED2, IRQ $F34C.
- Banks 0-5: data. Banks 6-9 and 13: objects. 10/11 and 12/13: paired code; bank 11 from $A1BC is data. 14/15: fixed code.
- Stage table 14:$C000, 27 x 5 bytes; map records, screens, metatiles and object lists follow from it.
- CHR $00000-$1FFFF tiles, $20000-$21FFF music streams, $22000-$3A7FF tiles, $3A800-$3FFFF streams: scene records, text and
  **6502 overlays** copied to RAM $0200/$0300 by $DC20/$DC10. The overlays are mapped as Data because the toolkit rejects
  uploaded views (T-3); their comments say so.

## I-3 Runtime cross-check
observed PRG opcodes 13209 of static instruction starts 30727 ; outside static code/boundaries: [] 0
observed RAM opcodes 196
PRG bank  0: code     0 data  8192 classified  8192 unknown 0
PRG bank  1: code     0 data  8192 classified  8192 unknown 0
PRG bank  2: code     0 data  8192 classified  8192 unknown 0
PRG bank  3: code     0 data  8192 classified  8192 unknown 0
PRG bank  4: code     0 data  8192 classified  8192 unknown 0
PRG bank  5: code     0 data  8192 classified  8192 unknown 0
PRG bank  6: code  4587 data  3605 classified  8192 unknown 0 executed-opcodes 522
PRG bank  7: code  7830 data   362 classified  8192 unknown 0 executed-opcodes 1224
PRG bank  8: code  7787 data   405 classified  8192 unknown 0 executed-opcodes 863
PRG bank  9: code  8105 data    87 classified  8192 unknown 0 executed-opcodes 1135
PRG bank 10: code  7679 data   513 classified  8192 unknown 0 executed-opcodes 438
PRG bank 11: code   444 data  7748 classified  8192 unknown 0 executed-opcodes 102
PRG bank 12: code  6957 data  1235 classified  8192 unknown 0 executed-opcodes 2173
PRG bank 13: code  6939 data  1253 classified  8192 unknown 0 executed-opcodes 994
PRG bank 14: code  7965 data   227 classified  8192 unknown 0 executed-opcodes 3149
PRG bank 15: code  7554 data   638 classified  8192 unknown 0 executed-opcodes 2609
header: classified 16
Every observed PRG opcode falls on a static instruction start. Almost all were traced in RAM-patched scenarios, so they do not show
natural reachability; only the password-screen runs were traced with inputs alone.
No byte of the 17 unreferenced runs (I-7, 272 bytes) was observed.
Correction 2026-12-15: this section said 17 whole routines were never executed. Seven of those regions had executed bodies; only the bytes
before each body are unreferenced.
The check found a static gap: object descriptors longer than 24 bytes carry extra 12-byte hit-box records with their own hit handler
(+$1E, +$2A). Update code selects such a record with `lda $51 / clc / adc #$0C / sta $51`, e.g. 9:$B8AC and 8:$A859. 9:$BA83
executed while listed as unreferenced; 6:$908C and 8:$A902 have the same reference. No classification changed.

## I-4 Weakest classifications
- 13:$BFDF (file 0x1BFEF), one $00 byte. Only reference: `bne $BFDF` at 13:$BF8F. Code confidence 0.6. The other reading is filler under
  a label whose RTS is missing. The handler writes states 0-3 and $10 only, so the branch looks unselectable. Lead L-1.
- 15 lone $60 bytes after a `jmp` or `rts`: Code 0.7 (L-2); none observed. 17 unreferenced runs, 272 bytes: Code 0.85 (L-3, I-7).
  Word matches for some of these addresses exist inside unrelated data and code; none is in a dispatch table.
- 13:$BFE0-$BFFF: two near-identical 16-byte rows, no consumer: generic data.
- 8:$B02D `jmp $B0E0` is a branch into data: see I-6.
- One freeze in stage 3-4 under RAM patches, cause unknown (L-5). A second chain.py run and one hang34.py run did not freeze.
  Correction 2026-12-15: the other hang34.py run (HP left alone) stopped itself when the frame counter did not change over 8 frames, during a
  member-loss transition. It neither reproduces nor rules out the freeze.

## I-5 Per-bank classified/unknown
All 16 PRG banks and all 32 CHR banks: 8192 classified, 0 unknown. Header: 16 classified, 0 unknown.

## I-6 Branch into data at 8:$B02D (2026-12-15)
Object $16 (descriptor 6:$81A0, init 8:$AF94, update 8:$AFA0). With state $0420,x nonzero the update runs `cmp #$01 / beq $B030 /
jmp $B0E0`. $B0E0-$B0E4 is the 5-byte metasprite table read at 8:$B03D (index $0510,x & $0F, kept to 0-4).
- **States that can occur: 0 and 1.** Spawning clears $0420 (14:$DE47). Own code has two writers: `inc` at $B00D, reached only in state
  0, and `dec` at $B0D2, reached only in state 1. Shared code that writes $0420 also replaces the type: 15:$EAA2 (type 3, state 1) and
  15:$E3F1 (type $FD, state 0). No code writes another slot's state for type $16, which comes only from stage object lists.
- **Record:** an unselectable jump into data, statically; the table stays Data. Only state 0 was observed: the update ran, $B029 did not.
- **Competing reading:** $B0E0 as code. Its bytes 05 06 07 06 05 decode to `ora $06` and then an unofficial opcode, and the next table
  follows at $B0E5, so this is rejected. An off-by-one label is plausible: $B0DF, one byte earlier, is the routine's RTS.

## I-7 Unreferenced runs and the live code after them (2026-12-15)
From analysis/tools/unref.py, which walks again without these 17 entries. "Live" is the first instruction reached independently.
| Unreferenced | Bytes | Live from | Static entry to live code | Live code observed |
|---|---|---|---|---|
| 9:$A708-$A70C | 5 | $A70D | 9:$A705 jmp | no |
| 10:$9061-$9071 | 17 | $9072 | 10:$8F30 jmp | yes |
| 10:$947A-$947F | 6 | $9480 | 10:$9477 jmp | no |
| 12:$81DD-$81DF | 3 | $81E0 | 12:$80FF jmp | yes |
| 12:$8846-$8847 | 2 | $8848 | 12:$8843 jmp | yes |
| 12:$9A6C-$9A7A | 15 | (next row) | - | - |
| 12:$9A7B-$9A7F | 5 | $9A80 | 12:$9938, 12:$99FA jmp | yes |
| 13:$B54E-$B590 | 67 | $B591 | 13:$B0FB, $B1B9 jmp; $B2BB, $B4C2 jsr | yes |
| 13:$BA27-$BA2C | 6 | none, data follows | - | - |
| 13:$BE7D-$BE86 | 10 | $BE87 | object $0C update pointer | no |
| 14:$C592-$C597 | 6 | $C598 | 14:$C58F jmp | yes |
| 14:$C6C7-$C6CC | 6 | $C6CD | 14:$C6C4 jmp | yes |
| 14:$CAE0-$CAE5 | 6 | $CAE6 | 14:$CADD jmp | yes, from $CAFA |
| 15:$E036-$E048 | 19 | (next row) | - | - |
| 15:$E049-$E08A | 66 | (next row) | - | - |
| 15:$E08B-$E08D | 3 | $E08E | 9:$B0C4 jsr | no |
| 15:$E565-$E582 | 30 | $E583 | 15:$E562, $E514 jmp; 15:$E4EC, 7:$A6D9 jsr | yes |

12:$9A7B is the target of a `bne` in the unreferenced 12:$9A6C run, and 15:$E036 jumps to $E054 inside the $E049 run. Seven runs sit right after a `jmp` that
skips exactly them (9:$A708, 10:$947A, 12:$8846, 14:$C592, 14:$C6C7, 14:$CAE0, 15:$E565). 10:$9061 and 12:$81DD follow a `jmp` that
goes elsewhere.

## I-8 Round 2: region corrections (2026-12-15)
Input: 30 proposal groups of redirect r1-a. Each was checked against the ROM bytes and the consuming code. Changes are in analysis/tools/round2.py;
the list of regions is in handoff-round2-disassembly.md.

**Accepted as proposed:** P-02 to P-27, P-29, P-30. Deciding checks:
- Maps (P-02, P-03): every header word meets the start of a part, tiles = 4 x attributes, and no layout byte is above the last metatile.
- Screens (P-04 to P-08): every start but 0:$96D6 is a word in a screen index. 0:$96D6 fills the space between a screen and the tiles and its highest
  metatile number is the last of its set, so it is a screen without a pointer.
- Scenes (P-09 to P-11, P-29, P-30): tiles = 4 x attributes in all of them. The record at S4E62 names exactly the status portrait tiles and attributes.
- Sprites (P-12 to P-17): the metasprite grammar ends each frame at the next start. All 24 words of 5:$B408 match the 24 frames after it, once each.
- Tails (P-18 to P-27): every filler byte equals the CHR byte. The structures before them end by count or terminator.

**Adjusted:**
- P-01: 1:$BEF9-$BEFF is 00 03 07 0B 0F 13 00, not zeros. It repeats the start of layout row 6. Borders kept, label changed from Padding to Leftover.
- P-28: 0:$910B is two chained LoadPaletteSet entries (groups 6 and 7), label changed.

**Optional items:**
- All eight low/high table pairs merged, and a ninth, SoundPointerBlock (four regions). Their code reads base,y and base+1,y, and the words are all valid
  pointers or 0. Other neighbouring tables read that way are separate byte arrays and stay split.
- 14:$C08F, which the proposal counted in AltMapPointers, is no part of it: four pointers take 8 bytes, and the byte equals the CHR byte. Filler, 0.9.
- L-14: 5:$A204-$A250 and $AC5B-$AC8D relabelled. Both tables are used with frames 0 and 1 only.
- Lone RTS: 0.7 to 0.85. Fifteen of fifteen are $60, none equals the filler byte, each follows a jmp or rts.

**Rejected:** none of the groups.

**Leftover blocks.** Four are exact copies of bytes a fixed distance before them: 1:$BEF9 (16), 4:$8A44 (474), 3:$A1AC (548), S4F52 (80). S5778 nearly
is (121 of 136 bytes, distance 121). The likely reading is the end of an older, longer version that stayed in the image. 2:$888C has no copy.

**Evidence.** 2409 opcodes of r1-a merged: 15618 observed, none outside static code. They come from RAM-patched runs, except 133 from two
password-started runs with inputs only, which the record does not separate. 18 code regions became Observed.

**Weakest classifications now:** 3:$BFFF and 14:$C08F, Data 0.9 (one byte each); 15 lone RTS and 17 unreferenced runs, Code 0.85 (287 bytes);
13:$BFDF-$BFFF, Data 0.95. Bank 13 now has 6938 code and 1254 data bytes; all other banks are as in I-3.

## I-9 Round 3: region corrections (2026-12-15)
Input: 107 proposal groups of redirect r2-a, 38 relabels, 7 comments. Each was checked against the ROM bytes and the consuming code. Changes are in
analysis/tools/round3.py and config.py; the list of regions is in handoff-round3-disassembly.md. Borders, labels and kinds in pass-003 equal the proposal.
In 21 groups the role or evidence text was wrong or too strong and was changed. No group was rejected.

**Table ends.** This is what each rests on:
- Index limit in the code: 15:$F34F/$F387 (mode 0 skipped, code after entry 28), 10:$9128, 12:$8B85, 12:$866C (step 10 becomes 0), 8:$BEDA (both callers
  pass 0 or 1), 8:$BF50 (SceneVarEF at most $38), overlay digit, symbol, letter, attribute and password tables.
- First record directly behind the table: all nine Q-11 tables (the tail in bank 13 belongs to $9E74) and the overlay text, name and face pointer tables.
- Highest value of another table: S1EC8 (bomb count 8), S2072 (parade records give 33, so 34 records).
- 10:$9998 only by its selector: $998D holds 0-5, and 6 is added. See below.

**Changed against the proposal:**
- Q-06: redirect took the reads as limited to sets 0-11. 10:$9913-$9923 uses a random number (0-30) as index into the 11-byte table $998D, so colour bytes
  become set numbers and the code reads beyond both tables. The extent is still 48 bytes, because the 11 selectors are 0-5.
- Q-11a: sequences of nine and seven steps (12:$84D9 stops at 9, $84DD at 16), not two of eight.
- Q-11d to g: in 13:$B4DE-$B4E5 the low 7 bits of the end byte go to Y, so they are a byte offset. All lists end with $80.
- Q-12 (11 groups, 13 pieces): "probably an older or unused effect" has no evidence. Now: no caller, purpose not known.
- Q-13, S2693: read as plain characters to $FF; the proposal called it x,y text. S2BAA: third byte selects a start record.
- Q-09, Q-10: wording only (offsets; "older values" removed).
- The code parts of the overlays keep their upload-site evidence, which the proposal dropped.

**Sound (Q-12).** 12:$914E returns at once when the wait count is 0, so a length of 0 ends a channel. New check: every backward jump of $FD and $FE
stays inside its piece, no section is the target of a song loop, and each section ends with $FC. SoundSection_01D4 has three callers, two without reference.

**L-13.** The map texts for 0:$9113, 0:$9AF6, 3:$A249 and screens 0:$93D6, 0:$95D6 and 1:$A941 now state the r2-a reads.

**Weakest classifications now:** as in I-8: 3:$BFFF and 14:$C08F, Data 0.9; 15 lone RTS and 17 unreferenced runs, Code 0.85 (287 bytes);
13:$BFDF-$BFFF, Data 0.95. Weakest borders: 10:$9998 (above) and the unread tails 12:$8694, 8:$BEDC and 8:$BF58, which rest on the index limits before them.
Bytes per bank are as in I-8.

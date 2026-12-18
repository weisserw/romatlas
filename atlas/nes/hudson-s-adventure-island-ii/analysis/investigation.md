# Investigation ledger

## Pass 001 (disassembly, round 1)

### Review of the interrupted worker's draft map

| Draft item | Check | Result |
|---|---|---|
| No traced target in banks 0-9 | static trace plus fetch coverage | True; now asserted by mkmap.py |
| Code-likeness scan found no routine | hunt.py rerun; new tailscan.py for runs without JSR/JMP | Missed D:AED3 (4 bytes held as table data); fixed |
| N of M fetched in recorded runs | coverage.json did not exist | Real coverage collected; the text now uses it |
| Table counts in banks.py | check_tables.py | Sprite palette count 500 corrected to 26; the rest end exactly at the next structure |
| Record residues | parsed each format | Split out; list below |
| Confidence 1.0 everywhere | graded | 1.0 fully fetched code, header and CHR; 0.97 other traced code; 0.95 referenced data; 0.85 uncalled code; 0.8 residues |
| Labels | code and consumers read | Descriptive labels for most data, handlers and API vectors; 235 routines keep address labels |

Wrong draft labels corrected: the 1 KiB image at A:A02E is the title screen, not the world map; B:A0A6
indexes sprite graphics by metasprite id, not text panels; A:B721 holds map route deltas.

### Independent support for data extents

- Metatile tile blocks are exactly 16 bytes per attribute byte in all populated sets; screen blocks are multiples of 64.
- Background, sprite and screen palettes have the record size their reader copies (12, 4, 12).
- All screen layouts parse exactly to their zero terminator.
- The CHR byte sum 4E37 equals the checksum stored at F:FFF2, and bytes FFF2-FFF9 sum to zero,
  so FFE0-FFF9 is the Nintendo cartridge header. The stored PRG checksum 43E7 does not match the plain sum 98C3 (cause unknown).

### Generic data without a located selector

2:8412, 2:85E2 (8-byte frame lists), 2:8B0A (6-byte definition), 3:844E (fifth demo recording),
6:95B0, 6:9FFE, 7:8918 ("ROLL"), 8:8188, 8:9CA4 (spawn triples), D:B0C2 (delta curve), D:B600, F:E4BF.
They are clearly not code. Use is unresolved.

### Uncalled routines

Labelled Uncalled... or Spare... in banks A-F, for example the score divide E:D1CE, the sound pause toggle F:ED3A and
the angle helpers F:EF70 and F:F065. Structure is complete; reachability is unresolved.

### Open questions at the end of pass 001

All four were answered or closed later, see the r1-semantics and r3-acceptance sections.

1. The natural route, if any, to the debug menu (main state 0C) and SCENE SELECT MODE.
2. Tile blocks 06-09 share one pointer with a zero count (256 literal bytes); which layouts use them, and whether they are placeholders.
3. Operand layout of object scripts (bank 7), title scripts (bank A) and the 128 opcodes of bank C.
4. Boss 8 second object: defeat not observed.

## Redirect r1-semantics (round 1)

Full notes: redirect/r1-semantics/notes.md. The map is complete, so only meanings and names were studied.

| Question | Result |
|---|---|
| 1. Route to the debug menu | None in the code. Complete writer list; DebugReturn is set only by the stage select itself |
| 2, 3. Tile blocks 06-09, script operands | Already answered by the commentary phase |
| 4. Boss 8 second object | Answered: 64 hit points, beaten by axe hits, then princess scene and ending |
| PRG checksum 43E7 | 240 variants fail; stopped |
| Object identities | 168 ids named with pictures (133 high, 26 medium, 9 low) |
| Title cast, third death pose, island 8 sprite | Viewed; several commentary names were wrong |
| Commentary spot check | 42 random routines without error; targeted checks gave the list in corrections.json |
| Map spot check | No contradiction found in code ends, branch targets, uncalled routines or tables without reader |

## Pass 002 (disassembly, round 2)

| Question | Check | Result |
|---|---|---|
| Object table (L6) | Definitions, script sharing and spawn counts read again from ROM; sheets a, b, d, e, h and the boss and title pictures viewed | 168 of 168 agree. 161 definitions, 117 scripts and 18 defeat scripts belong to one id |
| Corrections (L7) | Code at each map location read; pictures viewed for the visual ones | None rejected |
| Sounds (L8) | Sound opcodes in object scripts and byte 17 of every stage record | Places of use agree. 41 is also the music of stage ids 5F, 6E, 6F and 43 of 5D |
| Reads of 8000-9FFF | Bank set before each direct read in code | E:DB3F/DB44 and C:A501/A506 read bank 2 |
| Boss 8 | Definitions 90 and 91 hold 32 and 64 hit points in ROM; run log and picture | Evidence added to definitions, scripts and stage handler |

Wrong pass-001 labels found in addition to the list: B:A964 holds object ids, not metasprites; D:BB20 and D:BB7D had the attacks of the blue and
the red dinosaur exchanged; D:A934 and D:A93D had left and right exchanged; D:B80E and D:B899 are attack poses, not ducking; D:ACA8 is the caught player;
D:B4FC belongs to springs, not water; F:F848 is mounting, not dismounting. The stage records have no FF terminator.

### Second check for code in data and data in code

- Any instruction run of one or more instructions that falls from the last 24 bytes of a data gap into code (34 cases): all are table, text, palette or fill bytes
  with a known reader or extent. D:AED3 remains the only real case.
- No unofficial opcode in 16912 instructions. Only F:EDA3 and F:EDE2 take data from after a call, and both are handled by the tracer.
- Accesses outside the usual address ranges: F:FE34/FE39 store to 7000 (demo recorder) and F:EDF7 uses FFFF,Y to reach zero page. Both are valid code.
- Spawn lists 0B and 4B have a count one higher than their stored entries.

Remaining weak spots: none that concern code or data. Use of the records without a located reader is still unresolved.

## Redirect r2-review (round 2)

Full notes: redirect/r2-review/notes.md.

| Question | Result |
|---|---|
| Second read of the commentary | 72 routines, 163 object descriptions and 30 tables: 6 material errors, 12 small items; corrections.json |
| Claims measured in the emulator | 17 runs; timings, scores and energy agree; motion of the bubble and of objects 1F, 20, 21, 24, 2C and 50 was described wrongly |
| Weak classifications | None refuted. D:B0D1-B110 is a copy of MotionPath0 |
| Land form of 55 | Seen in boss stages 50 and 54 |
| Object flag $20 | No located store sets it |
| Ids 28, 2E, 38 | Seen in motion; identity stays open |

## Pass 003 (disassembly, round 3)

| Question | Check | Result |
|---|---|---|
| Motion words in labels (L14) | Script bytes of 1F, 20, 21, 24, 2C and 50, paths 1 to 3, and both bubble tables read from ROM | All ten labels were wrong and are renamed; 20 and 50 keep their names |
| Evidence against D01-D18 | Every evidence text searched for the names and statements concerned | Corrected for D01-D06 and D14-D16; the others touch no evidence text |
| D:B0C2 | Bytes compared with C:BE07 | Last 64 bytes equal; evidence corrected, still no located reader |

Naming table: handoff-r3-disassembly.md. scripts/review2.py asserts these ROM facts when the map is built.

## Redirect r3-acceptance (round 3)

Full notes: redirect/r3-acceptance/notes.md.

| Question | Result |
|---|---|
| Third read of the commentary | 60 fresh routines: no material error, 3 minor; one wrong fact found outside the sample (E01-E04) |
| PRG checksum 43E7 | Plain sum is 98C3. The CHR checksum and header check byte are right, so the convention is known. Byte swaps in the padding and bank subsets do not explain it; stopped |
| Debug menu route, tables without reader, uncalled routines, object flag $20 | Checked again independently: nothing located |
| Weak classifications | 39 regions below 0.95 and 14 padding regions viewed; none refuted |
| Connected transitions | Hidden eggs, bonus areas, item room, warp room, egg pick and CONTINUE ran from patched starts |

## Final commentary pass

E01-E04 agree with the code and are applied. Also checked in the ROM: warp room eggs occur only in stages 21, 22 and 37, which are on islands 3, 5 and 1.
Still open, with no useful next step in this ROM: cause of the PRG checksum, identity of ids 28, 2E and 38, use of the unread tables.

# Investigation ledger

## Current state (round 4)
No structural question is open and every byte is classified (map pass-003). All leads are closed. What stays uncertain is
meaning or original intent, listed in [commentary/uncertainties.md](../commentary/uncertainties.md). The decisions INV-01 to
INV-08 below still hold; INV-01, the bank tails, is an inference. The sections below are history, oldest first.

## Round 1 - disassembly
CPU addresses below are bank-relative; "bank" means a 16 KiB PRG bank (0-7), i.e. two physical 8 KiB banks.

### How the code was resolved
- Bank 7 is fixed at $C000. `$FE3C` selects the low bank and mirrors it in $62.
- Cross-bank calls use `$C016`/$FDC5 with address in $E5/$E6 and bank in $E7. Constant operands at the call
  sites give exact bank context, which resolved all calls into banks 4, 5 and 6.
- Indirect jumps go through $4B/$4C or $08/$09. Each pointer table was tied to its reader. Tables end at the
  next decoded routine, the next referenced table, or a fixed record count (11 tile classes, 59 object types).
- No instruction overlaps remain in the resulting trace.

### How the data was resolved
- Banks 0-4 share one format. `$F4F1` reads a 23-byte room header with pointers for every other structure;
  those pointers partition the banks without gaps. Object lists and exit lists end exactly at the next structure.
- Metasprites ($8010) and hitbox sizes ($8012) parse fully in banks 0-4.
- Bank 4 text records parse to their terminators; bank 5 tables are bounded by the driver's own table bases.
- CHR ROM is graphics by hardware role (not CPU addressable).

### Decisions with less than direct evidence
| ID | Range | Decision | Basis and limit |
|---|---|---|---|
| INV-01 | bank tails up to $BE00: 0 $BA79, 1 $B676, 2 $B8E9, 3 $BB32, 4 $BA79, 5 $A004, 6 $B215 | data (unused fill), 16,484 bytes | no references; bank pairs 0/4, 1/5, 2/6 share 92 / 99.9 / 95 % of bits over $BB40-$BDFF while their live contents differ; 28-40 % unofficial opcodes on linear decode. Bank 3 rests on statistics and lack of references only. |
| INV-02 | 7:$FDF8-$FDFF | data (alignment fill), 8 bytes | after JMP, unreferenced, precedes the aligned MMC1 writer |
| INV-03 | 4:$805D-$814F | code, stale | duplicate of bank 6 title code at the same addresses; no caller found |
| INV-04 | 4:$B8DA-$BA78 | data, stale | identical to bank 0 and to live data at 4:$A395 |
| INV-05 | 6:$B0AC-$B0CF, $B0D0-$B12D, $B12F-$B214 | code, no caller | hitbox-marker drawing; writes coordinates into ROM addresses, so it cannot work from ROM |
| INV-06 | 7:$C08E, $CA94, $CAA7, $CAAE, $D7E9, $E1A1, $E681, $E754, $EF3B, $F0EF, $F39F, $F6B2, $F836; 6:$86D0, $9076, $909D, $9871; 5:$9E1B; 4:$817D | code, no caller | short complete sequences beside live routines |
| INV-07 | 6:$93AB (2), 5:$99A6 (9) | data | no reader found; bounded on both sides |
| INV-08 | $BE00-$BEB4 in banks 0-6 | code | identical to the executed $FE00 startup; needed if MMC1 powers on with that bank at $C000. Not executed here. |

### Open questions (no classification impact)
As of round 1. The first two were closed by the round 1 redirect below; the third by naming the tables in commentary, with the
remaining unknown meanings in uncertainties.md.
- Route into bank 1 room 6 (pipe room): no decoded exit record or room write names it (LEAD-001).
- Whether INV-05 and INV-06 routines are ever reached.
- Meaning of several small tables in banks 6 and 7: role is proven by their readers, the game meaning is not.

### Corrections from round 1 commentary
- INV-04: 4:$B8DA-$BA78 copies the last 227 metasprite bytes and the whole 188-byte hitbox table at 4:$A395-$A533.
- 0:$ABF1-$ABFB, now inside the room 9 attribute region, is an unused copy of the tile class table (LEAD-004).
- INV-01, checked again against the bytes of the whole ROM. No operand or decoded pointer enters a tail.
  - 4:$BA79-$BDFF equals CHR offset $1FA79 exactly (ChrBank31, same offset within 16 KiB). 0:$BA79 is the same
    data with 8.3 % of the bits changed.
  - 5:$A004-$BDFF is an image of bank 1 at the same addresses: 93 % of bits over bank 1's live data, 99.7 % over
    its tail. This is the strongest sign that tails are old programmer memory, not data of their own bank.
  - Banks 2 and 6 share 95.0 % of bits from $B8E9. 6:$B215-$B8E8 resembles nothing else (75 % for the whole tail
    comes from the shared part).
  - 3:$BB32 has no similar copy (best aligned match 63 % of bits). It starts right after the last hitbox and has the
    same bit bias as banks 1, 2 and 6. The decision stays an inference.
  - The earlier range of unofficial opcodes (28-40 %) is 29-48 % in this recount.
- INV-07 unchanged.

## Round 1 - redirect (attempt r1-a1)
Input: maps/pass-001.json (4529a2f2...), 0 unknown bytes. Files: analysis/redirect/r1-a1/. Run its Python scripts from the workspace
root; the emulator scripts also need `RR_SCRATCH` set to a disposable directory. All emulator states below are
artificial edits from the natural level 1 start, except the title picture. Map and source were not changed.

### Classification checks
- **INV-01 holds for all seven tails.** New evidence: in page $BB of banks 1, 2, 3, 5 and 6, every tail byte has bits 7
  and 3 set (256 of 256; 206 of 206 in bank 3). The page before and after has 14-20 % such bytes. No other PRG page
  does this except the $FF-filled vector pages. Five banks with different content share it, so it comes from the
  memory the banks were built in. Bank 3's tail is therefore the same residue as the others.
  Its pair would be bank 7, whose live code fills those addresses, which explains the missing copy.
- Copies, rechecked: 4:$BA79-$BDFF equals CHR +$1FA79 byte for byte; bank 0's tail agrees with it in 90-93 % of bits;
  bank 5 agrees with bank 1 in 91-95 % of bits over live data and 98-100 % over the tail.
- Code test on every tail: 87-97 % of start offsets hit an unofficial opcode, against 33-39 % in live code. Bank 3 has no
  legal path of six instructions that ends in RTS, RTI or a valid JMP; live code has about 1,600 per 4 KiB. The longest
  in bank 6 (16 instructions at $B43D) is noise such as TAX, TAY, BRK, PHP. No operand enters a tail.
- INV-02, INV-07: data stays. No operand falls in or within 16 bytes below these bytes, and the code before each ends in
  RTS or JMP, or a data table precedes it. INV-04 and INV-08: byte equality rechecked.
- INV-03, 05, 06: code stays, with no caller. See LEAD-002.

### Leads
- LEAD-001 resolved: bank 1 room 6 is cut content. The room graph reaches the other 32 play rooms. Runtime check: all 103 live
  exits fire; 102 match exactly and one is pre-empted by an overlapping earlier record.
- LEAD-002 and LEAD-006 resolved: no path exists in this ROM.
- LEAD-005 resolved: both rooms read past their attribute bytes into the next structure, in blank cells only.
- LEAD-004 (applied in round 2 disassembly): PROP-R1-01 in proposal.json. 23 regions become 50 parts (1,040 bytes, all stay Data).
- LEAD-007 (resolved in round 2 commentary): nine comment corrections, same file.

### Original bugs
| Place | Result |
|---|---|
| 7:$D965, $D96C thrown plate | Confirmed at runtime. Damage $20 but no knockback state; stray write to ObjParam of slot 2X. The first part is new. |
| 6:$A926 biker punch | Confirmed at runtime. The punch is ignored while slot 0 state is nonzero. |
| 6:$93B1 spearman | New, static. CMP #$12 tests A, always $1F, so the faster rate for one arena never applies. The source comment says the opposite. |
| 6:$A0BE parachute bomb | Static. The handler runs only with state 0, so the copied speed is always 0. |
| 6:$874A, $AAD3 dead stores | Static only; not rerun. |

### Rejection review (for use when PROP-R1-01 and LEAD-007 are done)
| Candidate claim | Decisive evidence | What it rules out | Strongest rival reading | Decision |
|---|---|---|---|---|
| Tails hold code (banks 3, 6) | fingerprint.txt, tails.txt | Any routine called by decoded code; code-like content | Encrypted or unused data with a purpose | Data either way. A purpose would need a reader, and none exists. |
| Bank 1 room 6 is reachable | reach.txt, writers.txt, exit-sweep.txt | Every request from decoded code | Memory corruption | Closed. Only an unintended overflow could remain. |
| LEAD-006 items are reachable | reach.txt, writers.txt | Every stored value | As above | Closed. |
| Uncalled routines are data | uncalled.txt, complete sequences beside live code | Callers, not the code role | Leftover data that happens to decode | Code stays: they use live variables and call live routines. |
| 6:$93AB, 5:$99A6, 7:$FDF8 have a role | no operand near them | A direct reader | Padding or removed tables | Generic data; meaning not recoverable from the ROM. |
| Sound streams need separate regions (SFX, slides, arpeggios, patterns) | pointer tables and end marks; source labels each one | Nothing is wrong in the map | Finer regions would read better | Not proposed. The region role is right and the gain is only granularity. |

No further unresolved structural question has a credible test. A natural walkthrough (SCN-13) would add route order only.

## Round 2 - disassembly (LEAD-004, PROP-R1-01)
Input: maps/pass-001.json. Output: maps/pass-002.json (afad1671...). Each part was checked against the ROM bytes, every decoded operand that can
address the region, the index range of each reader, and spawn records where they supply the index. No new emulator run was needed.
All changed ranges: [changed-ranges.json](disassembly/r2/changed-ranges.json).

### Splits
All 23 regions were split. 46 of the 50 proposed parts were applied as proposed. Three proposals were changed:

| Place | Proposal | Applied | Reason |
|---|---|---|---|
| 6:$AE25-$AE28 | 3-byte table plus one byte with no reader | one 4-byte table | Rejected: $ADE4 and $AE03 index it with two button bits. Only 0 is skipped for Right/Left, and opposite buttons are not filtered, so index 3 reads $AE28. |
| 6:$9FA5 (2) | label UnusedKnockbackBytes | no label | The boundary holds. No reader supports the name. |
| 7:$DE52 (16) | one table, label CameraBeamOriginLo | $DE52 low bytes (8), $DE5A high bytes (8) | Separate readers at $DDCC and $DDD3 fix both starts. |

Boundaries confirmed by more than operands:
- 6:$8523 holds twelve packed paths. Their starts equal the twelve type $20 spawn parameters, and the last one ends at the region end.
- 6:$89ED: type $0B parameters 0 to 36 in steps of 4 use exactly 40 bytes.
- 6:$AA3F: $AAD1 sets Y to $10 and re-enters the copy loop at $AAA4.
- 6:$910E: only four of the eight entries can be selected. The other four continue the sequence; the end is fixed by the table at $9116.
- 6:$9AE0: no path found in decoded code reads the four bytes. With sprite bank $1E the reader adds 8, but the second frame set looks
  nine entries away. This is a possible original bug, read statically only (LEAD-008).

### Evidence text
53 regions keep their structure and have new evidence text only.
- 7 bank tails: the round 1 residue findings, rechecked (page $BB bits; 4:$BA79 equals CHR +$1FA79; bank 0 agrees in 92 % of bits).
- 16 bank 7 routines wrongly carried the description of the bank 6 marker routines and said "no caller". Each has callers in decoded
  code, now listed. Twelve of the sixteen had been seen executing.
- 19 routines of INV-06 wrongly said "reached by static control flow". They now say "no path found in decoded code".
- 11 regions of INV-03 and INV-05: the same wording for reachability.
- The code role of all these regions is unchanged.
- Region 923 (7:$C013) has no operand reference, but it is the IRQ vector target. Its text stays as it was.

## Round 2 - redirect (attempt r2-a1)
Input: maps/pass-002.json and the round 2 commentary. Map, source and state unchanged. Files: [redirect/r2-a1](redirect/r2-a1/).

### Second reading of comments
Code was read without its comments first, then compared. Labels stayed visible, so the reading was not fully blind.

| Sample | Drawn from | Routines | Wrong | Imprecise |
|---|---|---|---|---|
| 1, sample.txt (bank 4: 18, bank 5: 20, bank 6: 28, bank 7: 30) | routines of 7 or more instructions, no far-call stubs | 96 | 0 | 1 |
| 2, sample2.txt (bank 6: 22, bank 7: 22) | the rest of banks 6-7, only comments that state a condition, count or limit | 44 | 0 | 5 |

- "Wrong" means the code contradicts the comment. "Imprecise" means true but missing a condition that matters, or unclear.
- Sample 1 holds every eligible bank 4 routine, so the three long stale ones and the bank 4 startup and MMC1 copies are included.
- Neighbors of the imprecise comments were read too. Three comments there are wrong: ReadSpawnHorizontal, ReadSpawnVertical and
  ParachutistWait. The first two share one cause with SpawnRoomObjects: objects with flag bit 3 are created at any distance.
- The startup and MMC1 copies were compared with bank 7 by script: [copies.txt](redirect/r2-a1/copies.txt).
- The parachutist entry, crate jump and distant spawning were also observed in the emulator (bug-checks.txt, parts C to E).
- All corrections are in LEAD-009, resolved in round 3 commentary. No reversed condition was found in the samples.

### Suspected original bugs
Script and output: [bug_checks.py](redirect/r2-a1/bug_checks.py), [bug-checks.txt](redirect/r2-a1/bug-checks.txt). Objects were injected by RAM edits.

| Place | Result |
|---|---|
| MoveWithGravity, falling limit | Confirmed. An object falling from rest passed 8 and reached 16 pixels per frame. The rising limit works. |
| HoverSoldierFallFrames, second set | Confirmed that frames $3f, $3c, $41, $42 are shown and $43 is not. The intended start at entry 9 stays an inference. |

### Not pursued
- The other code-only bugs in uncertainties.md: a run would repeat what the instructions already show.
- A full second reading: the samples give no sign of widespread errors. Round 3 correction: it was done after all and found
  23 wrong and 16 imprecise comments in banks 4 to 7, so the samples were too optimistic.
- The round 1 rejection review stands; none of its premises changed.

## Round 3 - commentary
Map, state and classification unchanged. LEAD-009 is resolved; each item was confirmed against the code before it was applied.
- The round 2 remark that the samples give no sign of widespread errors needs a limit: reading the neighboring object
  routines found six more comment errors outside the sample. They are listed in [commentary/progress.md](../commentary/progress.md).
- New static readings, not run in the emulator: the knockback tables' second bytes act as y speeds, and ReadSpawnVertical would
  unbalance the stack for a distant record with a negative x and no flag bit 3. No vertical room has such a record.
- A full second reading of banks 4 to 7 followed. Its results are in [commentary/progress.md](../commentary/progress.md).
- No structural question was raised.

## Round 4 - disassembly (LEAD-010, labels only)
Input: maps/pass-002.json and the reviewed source. Output: maps/pass-003.json. Files: [disassembly/r4](disassembly/r4/).

### How labels were matched
- [sync_labels.py](disassembly/r4/sync_labels.py) assembles commentary/source with debug output and checks that the result equals the ROM.
- Each global label gets its file offset twice: from its symbol value and bank, and from the first bytes emitted after its definition.
  Both agree for all 1,556 labels, and no two share an address. 1,236 stand at a region start; 320 lie inside regions.
- For eight data blocks the source label names only the first part, such as SfxTrack0 for 35 tracks. Six evidence texts say so
  directly; those of PitchSlide0 and Arpeggio0 describe the whole block.

### Evidence texts corrected
| Regions | Old claim | Correction and basis |
|---|---|---|
| 34 room exit lists | byte 9 belongs to a start position | it is the direction code read by IsWrongExitDirection; arrivals use the record's own area |
| 5 hitbox tables | width | half-width: overlap tests compare the center distance with the sum of both values |
| 7 shared room structures | room list cut off at six entries | completed from the room headers in the ROM |
| NotePeriods | big-endian, high byte first | little-endian: the first reader fills PeriodLow |
| Pitch slides, envelope stages, arpeggios | envelopes, modulation, pitch sequences | roles from the reviewed driver commands |
| Tile, ball and object handler tables | generic or shared reader text | own reader address and condition for each table |
| Others | references to PauseMenuText; flash palettes unnamed | current label; palette addresses from QueueFlashColors |

No structural question was raised.

## Round 4 - commentary
Map, state and classification unchanged. The 72 new evidence texts were compared with the source comments: one comment was
corrected (the empty list shared by bank 4 rooms 8 to 15). The other texts agree with the comments. No structural question was raised.

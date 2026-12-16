# Investigation ledger

Final state (2026-12-15): every byte is classified at checkpoint round3-disasm and no lead is open.
The sections below are historical; status words in them describe their own round.

## Round 1 disassembly (2026-12-15) — checkpoint `round1-disasm-final`

Game: Frankenstein: The Monster Returns (NES, MMC1, 128 KiB PRG / 128 KiB CHR); see
analysis/gameplay.md. Leads: analysis/leads.json (R1-L01..R1-L13, all open).

### Architecture facts established (static, cross-checked by traces)

- MMC1 control is written as $1C/$1D (PRG mode 3): $C000-$FFFF fixed = 8 KiB PRG banks 14/15;
  $8000-$BFFF = 16 KiB bank n (8 KiB banks 2n, 2n+1). Current 16 KiB bank number kept in $65;
  `WritePrgBankReg` $D2C0 shifts $65 into $FFFF. $D286/$D29B/$D2B0 write control ($5B) and CHR
  registers ($60/$63) the same way.
- Vectors (identical in all eight 16 KiB banks): NMI $C001 (JMP $DA23), RESET $FFD8, IRQ $C004
  (JMP $DA92 = RTI path). Every 16 KiB bank begins with its bank-number byte followed by a JMP
  table (banks 4 and 5: a word list first, JMP run at $8023/$8039). Each bank ends with an MMC1
  reset stub at $xFD8 (INC of its own $80 byte at $xFF7, control $1C, JMP $C100).
- Far call: `JSR $D2F2` (or `JSR $C007` -> JMP $D2F2) followed by an inline `.word target`; A
  = 16 KiB bank. The routine pops the return address, reads the word, saves/restores $65,
  switches bank and `JMP ($00F4)`; it returns past the inline word. 142 sites, all with an
  immediately preceding `LDA #bank`.
- Dispatch: `JSR $D2D0` (or `JSR $C01F`) followed by an inline word table indexed by A*2; it pops
  the return address and `JMP ($005E)`; no return to the call site. 179 table sites found.
- NMI dispatches on $28 through the 17-entry table at $DA4C; the main loop at $C1B2 dispatches on
  $29 through the 12-entry table at $C1D0 and idles at $C1EE until bit 0 of $74 is set.
- Joypad: `ReadJoypads` $D10E reads $4016/$4017 into $38/$39, new presses in $3C/$3D.

### Static method (toolkit discovery not usable — TK-002)

Local bank-aware recursive traversal (analysis/round1-tools/sa.py, run_sa.py) from the three
vectors, every JMP entry of the bank JMP tables, far-call targets (bank from LDA #imm) and
dispatch-table entries, with: conditional-branch pruning only where flags are statically
constant (LDA/LDX/LDY #imm followed by BNE/BEQ/BPL/BMI with no intervening flag change,
CLC/SEC + BCC/BCS, complementary branch pairs); stop at RTS/RTI/JMP (ind), BRK, unofficial
opcodes and overlaps. Dispatch-table extent: consecutive in-bank words whose targets start
with an official non-BRK opcode, ending at the lowest handler address located after the table
(116 tables), at code (the iterative fix-up truncates tables that collide with code found
elsewhere), or at an implausible word; a single null/invalid word is kept as a weak entry only if
the following word is a strong pointer. Results: 60,166 code bytes, 0 conflicts except the
documented $AA8A case (R1-L13); no instruction in the result references implausible absolute
addresses ($0800-$1FFF, $2008-$3FFF, $4018-$7FFF) or uses SED/CLI/CLV/BRK.
Validation: all 7,108 observed instruction starts from the round-1 traces lie on statically
found instruction boundaries; none fall in classified data; adding them as roots found nothing
new. Every code region decodes under toolkit map.annotate/map.validate with explicit views
(context [2n,2n+1,14,15] for switchable code, [null,null,14,15] for fixed code).

Rejected/adjusted during the pass (recorded so they are not retried unchanged):
- Branch fall-through into data after `LDY #imm; BNE` ($D483, bank0 $B2F8): fixed by constant-flag pruning.
- Bank 1 JMP-table entry $803A (JMP $B146) is invalid in bank 1 (copy of bank 0 tail): root excluded, bytes left unknown (R1-L09).
- Fall-through after BPL/BMI pair at bank3 $BE0A reached `JMP $BDEE` into the middle of an instruction: complementary-pair rule added; $BE0E+ left unknown (R1-L04).

### Data classification

- iNES header (16 B), CHR ROM 16 x 8 KiB as Image (PPU pattern data, not CPU-visible).
- Inline far-call words (142 x 2 B), dispatch tables (179), bank-number bytes, $80/$FF/$FF reset
  bytes and vector copies in all banks; reset stubs in banks 0-6 classified as code (static).
- Generic data for every remaining gap that (a) is bounded by classified regions, (b) contains
  no plausible code-like run (>= 3 official non-system instructions with RAM/IO/ROM operands,
  no (zp,X), not three identical opcodes in a row, ending in RTS or JMP abs), (c) has at least
  15% invalid/BRK units in linear decode or is uniform, and (d) contains no observed fetch or
  traced control-flow target. Three large gaps with a single semantically void fragment were
  reviewed individually (bank 8 $8BC2 `ROR $76,X; ROR $5F,X; RTS`; bank 9 $B328 compare-only;
  bank 15 $F0C2 `CPY #$B0; ORA $03; RTS`) and classified as data. Long $FF/$00 runs inside
  otherwise unresolved gaps are classified separately. Roles of these blocks are not determined
  (R1-L12).

### Gameplay evidence

See analysis/scenarios.json (S01-S12). Natural routes: boot, title, menu, name entry, story,
stage 1 play; passwords (CONTINUE) reached stages 2, 3, 4 and the "last stage" password.
RAM shortcut (artificial): $29=k with $74=1 from the gameplay main loop exercised main-loop modes
1-5, 9, 10, including the staff-credits screen (k=10). Observed coverage: 7,108 unique PRG
instruction starts.

### Unknown residuals (9,633 bytes; per-range leads)

| File range | CPU / bank | Bytes | Lead |
|---|---|---|---|
| 0x0b181-0x0bf5d | $B171-$BF4D, 16K bank 2 | 3549 | R1-L01 |
| 0x1b745-0x1bf5d | $B735-$BF4D, 16K bank 6 | 2073 | R1-L02 |
| 0x17b16-0x17f5d, 0x13b18-0x13f5d | $BB06/$BB08-$BF4D, 16K banks 5/4 | 1096+1094 | R1-L03 |
| 0x0fe1e-0x0ff5d | $BE0E-$BF4D, 16K bank 3 | 320 | R1-L04 |
| 0x0270c-0x02785, 0x02798-0x02957 | $A6FC-$A775, $A788-$A947, 16K bank 0 | 122+448 | R1-L05 |
| fixed bank pieces | $D226-$D285, $F57A-$F615, $F67A-$F6CD, $F2F3-$F313, $E24D-$E266, $E731-$E747, $DFAA, $CF0E, $D148, $C8E8 | ~470 | R1-L06 |
| switchable small pieces | bank2 $9BAD-$9BFE, $8914, $9E56; bank3 $AC90-$ACC6, $A028, $A14E, $A2B8, $BA3D; bank4 $8D1E-$8D40, $8E08, $8141, $8403, $83EC, $9C84; bank5 $AB92, $AF07, $B059, $A446; bank13 $A1B8-$A1F0, $A2A8-$A2BE; bank6 $87E6, $83DC, $8A59, $9165, $9285; bank7 $A162, $B85B, $B232, $B99F, $AADB, $AB2A; bank12 $8723, $84C8, $886A, $8EFD; bank1 $AEEE-$AF04, $BBB9 | ~600 | R1-L07 |
| 0x0404a-0x0404f | bank1 $803A-$803F | 6 | R1-L09 |
| 0x0ea9a-0x0ea9b | bank3 $AA8A-$AA8B | 2 | R1-L13 |

Exact list: compute unknown ranges from analysis/state.json (map.unknown / gaps).

## Round 2 disassembly (2026-12-15) — checkpoint `round2-disasm`

Input: round1-disasm-final + redirect r1-a1 (analysis/handoffs/round-1-redirect.md, ledger
analysis/redirect/r1-a1/ledger.json, which tiles all 9,633 unknown bytes exactly; rechecked by
analysis/round2-tools/unk.py). Each ready lead was re-verified independently against primary ROM bytes and the
classified code before annotation (scripts in analysis/round2-tools/). Result: 0 unknown bytes.

| Lead | Bytes | Outcome | Independent check / narrowing |
|---|---|---|---|
| RD1-L01 | 570 (+18 merged) | verified, Data | consumer index domains tile $A6FC-$A947 exactly; envelope rows all high-nibble; volume table = $30\|round(l*v/15) in 256/256 cells; bounded by RTS $A6FB and SndStopAll $A948 |
| RD1-L02 | 3,470 | verified, Data | own parse: 16 -> 88 -> 74 frames, frames adjacent, tiling $B241-$BEFE with 0 gaps; $80 terminator confirmed in DrawMetasprite_Loop; per-type list lengths not claimed |
| RD1-L03 | 4,610 | verified, generic Data | byte-identical to source bank at same CPU addresses; match does not start earlier (bank 4 $BB41 assigned to the password table); no host/fixed-bank refs or roots inside. Stale-fill role is interpretation only |
| RD1-L04 | 58 | verified, Data | LDA $BB08,Y after CMP #$1D; LDA $BB25,Y in validation; 29-entry domain |
| RD1-L05 | 137 (+14 relabelled) | verified | tables end at lowest handler and match companion tables (9 / 6); $9BAD Observed (S13 natural); $AC90 Static (S14 artificial only) |
| RD1-L06 | 215 | verified, narrowed | each consumer re-read; DemoInputScript end not claimed (index < $F0 reaches into the following $00 run); $A162 generic data (no consumer, non-code bytes) |
| RD1-L07 | 573 | verified, Code/Static | decode/fill/target checks reproduced; reachability unresolved and not called dead, except the two structurally exhaustive cases |

Correction found during verification (affects RD1-L07 wording and round-1 method):
- Bank 2 $8D1E-$8D40 is **statically reachable**: `BNE $8D1C` at $8D15 reaches `BEQ $8D58` at $8D1C
  with Z clear, so control falls into $8D1E. Round-1 sa.py pruned the BEQ fall-through on the
  `LDA #0; STA $0609; BEQ` path and memoised the instruction (first-visit `off in s.ins` return), so the
  second path was never evaluated. prune_check.py checked every classified conditional branch with an
  unclassified/data successor (9) for alternate entries into its flag-setting window: $8D1C is the only
  case. The other 8 pruned edges ($AEEC, $B2FC b0, $85C9 b1, $B057 b2, $B859 b3, $BE0C b3, $D483, and
  $AA88 which is the table quirk) have no alternate entry. No classified data region is contradicted.
- This is a local-script flaw, not a toolkit issue.

Gameplay: no new runs. S13-S16 (analysis/scenarios.json) already cover story, cutscene part 5,
the boss tour and the ending/credits. No unknown bytes remain that need runtime evidence.

Remaining (not classification): commentary for the 66 new regions and RD1-L08 corrections;
R1-L11 (stage/room RAM layout) and R1-L12 (semantics of large generic-data blocks) stay open as
semantics questions; final editorial audit and byte-identical verification precede any completion claim.

## Round 2 redirect r2-a1 (2026-12-15)

Input: round2-disasm, 0 unknown bytes, unchanged by this pass. Scripts, logs and montages: analysis/redirect/r2-a1/.
All runs start from round-1 snapshots with RAM patches, so they show what the code does, not natural reachability.

- Cutscene part 5: confirmed. After Medusa's defeat (HP patch) only A was pressed. CutS1_P4_Done set SceneStep 5 and
  ModeDone, main mode 4 ran again, and $AC90 executed once (0 hits before). Then score screen, stage card, room $10.
- Main mode 9: arg 0 = CONTINUE xN / END, arg 1 = score, arg 2 = Frankenstein's taunt before the giant fight (not an ending).
  With Lives = 3, arg 0 hangs: the table only has strings for 0-2. In normal play a life is taken off first.
- NmiMode 1, 2, 3, 4 and 16 do what their names say. Mode 4 is the locked door of room $12 and the last door in room $20.
- Room $12: the source docs swap the floors. The locked doors are on the upper floor (Y $30-$3C), the open ones on the ground floor.
- Identities and places: r2-a1/identities.json. Text messages were decoded with r2-a1/text.py; the speaker names in them
  identify the bosses.
- Data in CHR ROM: 8K banks 14 and 15 are Image in the map but hold 61 screen lists and 96 text messages (r2-a1/chrdata.py).
  Earlier passes took all CHR as graphics by default. Lead RD2-L02.
- Coverage against the map: 7,896 executed PRG instruction starts, all on Code instruction boundaries, none in data.
- Experiment mistake, do not repeat: writing EntranceIndex $35 while PlayerX is $20 triggers the exit rule at once and lands in
  room $1E. Move PlayerX first.

## Round 3 disassembly (2026-12-15): checkpoint `round3-disasm`

Lead RD2-L02 verified: CHR 8K banks 14 and 15 are Data.

| Physical range | Regions | Content |
|---|---|---|
| 0x3C010-0x3C883, 0x3D010-0x3DB57, 0x3E010-0x3E757 | 61 `ChrScreen_XX` (XX = ChrScreenTable offset) | PPU write lists; each region includes its padding, the exact list end is in the evidence text |
| 0x3C2B2-0x3C2BF | `StoryScene1PpuTemplate` | 12-byte record for QueuePpuStrings and 2 $FF |
| 0x3EA10-0x3EF36, 0x3F010-0x3FFDA | `MessageText_Bank1E`, `MessageText_Bank1F` | 96 messages, 95 distinct texts, each ending with $FF |
| 0x3C884, 0x3DB58, 0x3E758, 0x3EF37, 0x3FFDB | 5 unlabelled | $FF fill: 1,932, 1,208, 696, 217 and 53 bytes |

Checks:
- v_chr.py runs all 63 table records as WritePpuStringsDirect would. 61 are used, 2 are empty. Lists do not overlap, are at most
  244 of the 255 bytes read, and write only to $2000-$2FFF. The text of each bank is contiguous from first message to last terminator.
- Besides LoadChrScreen and the text printer, two routines read CHR directly. CutS1_InitPart5 reads `ChrScreen_60` and patches it.
  StoryInit_Scene1 reads $8F bytes from $1C:$220.
- Correction to r2-a1: the 26 bytes at 0x3C2A6 are not leftover. StoryState_Scene1 patches and queues the record at
  ChrReadBuffer+$82, which is 0x3C2B2. Only the two $00 bytes at 0x3C2B0 have no known consumer.
- Not pattern graphics: every constant, room-header and dialogue-table value for CHR banks is at most $1B. Only ReadVramToBuffer
  selects $1C-$1F, and the next NMI mode handler or screen set-up restores the bank.
- Story run S25: 220 of 220 sampled text bytes match ROM. In 12 traced frames of text, banks $1C-$1F had 12 PPU reads, while
  bank $1A had 196,656. The 12 frames that include the scene 3 set-up had 1,032 reads, which is four list loads plus text.
- CHR 4K banks $00-$1B: the contact sheet (sheet.py) shows tiles in all of them, and none is read as data by known code. They stay Image.

Limits: the trace covers story scenes only. For other screens the no-graphics claim rests on the static check of bank values.

## Round 3 redirect r3-a1 (2026-12-15)

Input: round3-disasm, 0 unknown bytes, unchanged by this pass. Scripts and evidence: analysis/redirect/r3-a1/. Corrections: lead RD3-L01.

- Table check: all 476 PRG Data regions were covered. 304 hold only inline words (178 dispatch tables, 126 far-call words); every word is a
  Code label except the five tables with documented null or unused entries. The other 172 (about 50 sub-labels) were compared
  with bytes and consumer by script or by reading: element size, count, index range, pointer targets, list ends.
- No region boundary or kind is wrong. Twelve table docs need a change: seven are wrong, five are incomplete.
- Method that found most errors: compare the copy length in the consumer with the spacing of the pointers. Background sets are 12 bytes
  (13 copied) and boss palette blocks 9 bytes (12 copied).
- Room $0F has no usable map: its screen-list pointer leads to the first screen record, so all its screens read as $0000.
- DlgFinish_Scene12: observed. The bomb dialogue sets KeyItemFlag; the control with scene $11 does not. The bomb comes from the Vampire,
  after the dungeon, so nothing later reads the flag in normal order.
- ChrScreen_5C and ChrScreen_7C are empty window frames without a caller. ChrScreen_60 is read by CutS1_InitPart2 ($1:AC4A);
  the round 3 disassembly handoff was wrong about CutS1_InitPart5, which loads records $64, $74 and $78.
- Enemy types: $09/$0A fish in the sewer (under water until it jumps, which is why r2-a1 did not see it), $12 hand in the swamp,
  $0C same frames as $0B/$0D. $0C, $2B and $2C are in no spawn list. ObjType 3 is a bat-winged creature (static rendering only).
- Useful method: render.py draws metasprites from ROM data alone, with the CHR bank and palettes from the room header.

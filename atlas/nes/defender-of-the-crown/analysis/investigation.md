# Investigation ledger

## Round 1 disassembly (checkpoint pass-001)

Game: Defender of the Crown (NES, Ultra/Konami 1989). MMC1, 16 x 16K PRG, CHR-RAM.

### Platform and banking facts (static, verified)
- Vectors (file $3FFFA-$3FFFF, fixed bank 15): NMI $C0C9, RESET $C000, IRQ/BRK $C0DF (RTI).
- RESET writes INC $FFFF (MMC1 reset => control mode 3) and `lda #$0F; jsr $C0A1` (control
  register serial write) => $C000-$FFFF fixed to 16K bank 15 (8K banks 30/31); $8000 window
  switches 16K banks. All 81 PRG-bank selects are in the fixed bank via `jsr $C08F`
  (SelectPrgBank16K, A = 16K bank, current bank in $00; $C09E returns it).
- Far-call stubs $F558-$F7E9 (25 of the exact pattern `sta $01; jsr $C09E; pha; lda #n;
  jsr $C08F; lda $01; jsr target; pla; jsr $C08F; rts`) give static bank context for callees in
  16K banks 10-14.
- Toolkit static discovery stops at every JSR and every store >= $8000 on MMC1, so round 1 used
  its own bounded traversal (analysis/scripts/round1/trav.py) and re-validated every annotated
  code region through map.annotate/map.validate (toolkit decoder). Observed contexts from
  traces were added as roots.

### Structures identified
- Inline text: `jsr $D654` (PrintInlineText) is followed by an encoded string ending in 0; the
  interpreter pops the return address into $9E/$9F and resumes with JMP ($009E). Control codes
  1-15 take 0-3 argument bytes (handlers via $D61D/$D62D). 59 inline strings (8888 bytes)
  classified as Text; no observed fetch falls inside any parsed string, and all observed
  continuations agree with the parse.
- Text tables $D815-$DC6B (char map, dictionary pointers, ASCII dictionary/names).
- Picture system: LoadPicture $D426/$D4DE with 8 parallel 20-entry tables $D57C-$D61B.
  Pictures 0-18: CHR source = 8192 bytes from (bank $D5E0, address $D5B8/$D5CC) copied by
  $D558; screen record = 32-byte palette + 960 nametable + 64 attribute (+2-byte pointer when
  $D5F4 != 0). This covers file $00010-$2600F (16K banks 0-8 and half of 9) as CHR data and
  19 screen records in banks 9, 10 and 3. Confirmed for pictures 5 and 11 by a ROM data-read
  stream (exact 8192- and 1058-byte runs; traces/round1/rom-data-reads-tournament-runs.json).
  Picture 6's CHR copy range overlaps three screen records (14, 7, 8); the remainder of that
  copy range is still data read by the CHR copy.
- Jump tables: $EC10 (9 words, ends at first target $EC22), $EF0A (6 words, ends at first target
  $EF16, entries are far-call stubs => mini-game entry points), object-script opcode tables
  $D234/$D260 (44 entries, opcodes $50-$7B, $62 special-cased).
- Fixed-bank data tables with direct indexed consumers: palettes $C2F0/$C310 (+ a 35-byte
  palette queue record $C2CD), attribute helpers $C5A4-$C627, decimal place values $C67A,
  sprite-set tables $CAE6-$CB67, $D364-$D383, map-window text records/tables $DE25-$E272
  (record chain ends exactly at $E1CF), $E606, $E6C9-$E730, $EBF8, game data tables
  $EF1A-$F392, sound tables $FCAC-$FCDD, $FF26, 96-byte zero run $FB3B.
- Unreferenced but structurally coherent routines $C4A4, $C4C7, $C508, $C51D, $C532 classified
  Static with confidence 0.7 (lead L-007).

### Per-bank result (8K banks; code / data+text / unknown)
See analysis/progress.md (round 1 table) and traces/round1/classification-stats.txt.
Fixed bank 15: 53 + 393 bytes unknown. Banks 0-18 fully data. Remaining unknown is concentrated
in 16K banks 10-14 (music, sprite/metasprite, script data and some mini-game code).

### What was checked and remains unresolved
- Banks 10-14: start with word tables into $80xx; the sound engine reads $8004-$8009 of the
  music bank ($5A). Music stream format not yet decoded (L-001). Sprite/metasprite system via
  $CA88 not decoded (L-002). Object script data pointers not located (L-003).
- Slack between picture screen records contains stale code-like bytes without references;
  left unknown (L-004). Picture descriptor entry 19 points CHR at bank 13 $AD70 (would cross
  into $C000) and is not claimed.
- Fixed-bank residue listed in L-005; $CE94 (4 bytes) has a consumer found after checkpoint.

### Gameplay obstacles
- Buy Army / Transfer Forces counts did not respond to tried inputs; siege, field battle and
  ending not reached. Month index patch does not trigger an ending. See L-006 and
  analysis/scenarios.json (S-005, S-006, S-008, S-009).

### Rejections / no-claims (round 1)
- Gaps between screen records: not classified (code-like stale bytes; no consumer).
- $FFF6-$FFF9 and other short residues: no consumer found; unknown.

## Round 2 disassembly (checkpoint pass-003; intermediate pass-002)

Result: 99.86% (261799 / 262160 classified; 361 unknown). Scripts: analysis/scripts/round2/ (verify_leads.py,
build_r2.py, build_r2b.py, apply_r2.py, refscan.py, stats.py).

### Lead verification (independent of redirect conclusions)
- **Reproducibility.** The r1-a1 tools were copied to scratch/r2tools with redirected outputs. They regenerated
  proposals-banks10-14.json identically. The saved unknown-ledger differs from a re-run only by the manual L-014
  reclassification of the bank-9 slack, which the saved ledger kept as retained unknown.
- **Shape sets (L-009).** The hard-coded set headers and gfx bases equal the fixed tables ShapeSetHeaderLo/Hi $CB44/$CB56
  and ShapeSetGfxLo/Hi $CAF8/$CAE6. I re-parsed the records with the consumer format (SplitShapeSize: hi nibble =
  height, lo nibble = width; attribute bytes = ceil((h/2)(w/2)/4) from WriteShapeNametable): sets 1-17 are contiguous.
  Set 0 has a 1-byte gap at $CB72, inside the L-011 ShapeSet0 block, which is claimed only as a bounded data block.
- **Music (L-008).** The header contract was re-read in SndInitSong: words at $8004/$8006/$8008/$800A are per-channel
  sequence tables indexed by 2*(song+1).
- **Title picture (L-012).** Picture descriptor 19 was re-read: screen $A940 in bank 13, CHR $AD70 in bank 13, flag 0,
  PPUCTRL bits $08. The palette is valid (max $30) and the nametable uses tiles 0-127. $B7D0-$B93F is uniform zero.
- **All candidates.**
  - 0 overlaps with pass-001. The only internal overlap is L-012 CHR with set-14 gfx (2624 B), annotated once
    with both roles.
  - 0 observed opcode fetches inside the new Data (round-1 contexts + 7 r1-a1 captures).
  - 0 JSR/JMP from classified code into the new Data.
  - Code natives decode with no invalid opcode. 54 B were observed fetched (siege capture, artificial state)
    and marked Observed. The rest is Static at 0.85.
- **Consumers.** L-013 rows carry the list of consumer instructions found by a bank-aware scan of classified code.

### L-014 review (narrowed; evidence-policy "narrower claim / corrected premise")
- **Bank 13 $BC1F-$BC3E (32 B), reclassified as Data `SwordRandomThresholds`.** The ledger premise "no reference" was
  wrong: the native $BBFE executes `cmp $BC1F,y` at $BC16 with y = $0685*8 + ($04A5,x & 7), comparing against
  NextRandom & $7F. The table ends at observed code $BC3F (4 rows of 8).
- **Fixed $F880-$F8EF (112 B), reclassified as Data.** It is $FF fill/bitmap with only 8 non-$FF bytes, so it is not
  instruction content. The neighbours $F870-$F87F and $F8F0-$F918 stay unknown.
- **Bank 9 picture slack (6 runs, 86 B), reclassified as Data.**
  - 16K bank 9 is mapped only by ShowPicture/LoadPictureChr through PicScreenBank/PicChrBank. The constant selects
    are #0, #3 and #10-#14, and PortraitBank holds 12/14.
  - While bank 9 is mapped, only fixed-bank routines run.
  - The NMI selects MusicBank before it touches any banked code.
  - So no instruction fetch can occur in bank 9, and the stale code-like bytes are stored data.
- **Retained unknown (361 B).** refscan.py checked every classified code instruction (absolute, indexed and indirect
  operands, branches) with bank context. None references the remaining unknown bytes. The r1-a1 word, JSR and JMP
  search was also negative.
  - Most fragments are coherent but unreferenced routines.
  - The strongest competing interpretation is dead code: still code, but with no supported entry.
  - Left for a coordinator decision on L-007-style reduced-confidence Static code. $FFF6-$FFF9 (80 81 82 01)
    stays unknown because it is too short and ambiguous.

### Gameplay
No new runs (S-014 rescue deferred; R2-NOTE in scenarios.json). The remaining bytes have no reference, so play is
not expected to fetch them. All major milestones were visited in round 1 and r1-a1.

## Round 2 redirect (attempt r2-a1, 2026-12-03)
Input pass-003 (361 B unknown, all L-014). Every range re-evaluated against primary bytes, not inherited
(evidence: analysis/redirect/r2-a1/; per-range table proposals.json; tools/*.py read-only).
- L-015 (ready, 209 B): coherent routines with valid current-build contracts: $C78C, $D06A-$D07D (ObjOp no-op
  epilogues), $F8F0 (SndPlayEffect), $F985 (old square case, sibling of $F9B4/$F9CC/$F9E4), $F9FC (delay + APU enable),
  bank 12 $96F4-$9722 (picture-10 stub + "PRESS BUTTON TO RESTART" text routine; 28 B text), bank 14 $9C87-$9CA6
  (bypassed block inside GatherBattleArmies).
- L-016 (ready/optional, 77 B): stale aligned copies (bank 11 $B4A2, bank 13 $A2D0-$A2F6, $F79A, $F875); two contain
  call targets that are mid-instruction in this build ($D3A7, $CDF6).
- L-017 (ready, 12 B): lone RTS / clc-rts bytes matching the ROM-wide accepted epilogue/stub idiom (rtsidiom.txt).
- L-018 (ready, 45 B): data $D61C (Q-8), $FFF6-$FFF9 (= banks 10/12/14 same offset), bank 13 $A2F8-$A31F.
- Retained 18 B: $00 separators ($B49F, $A2CF, $A2F2, $A2F7), operand byte $F799, truncated stubs $F7ED-$F7EF,
  $F87B-$F87F, misaligned tail $F870-$F874.
- Q-5: only JoustCheckHit reads $B03F-$B057; box 5 is catch-all except value $FF; $B058 box (x0=x1=$FF) never
  matches; no other operand/pointer into $B058-$B07F (q5.txt). Bytes stay generic data.
- Q-6: q6frames.py gives per-frame-table static max frames (lower bound; bank-14 $9598 reads exceed it). Exact for
  bank 11 $AEB8/$B2C7/$B3D2 and bank 13 $9F3E (L-019, labels only).
- Q-8: all ShowPicture/LoadPictureChr selectors are immediates 0..$13 or EventPicture/SiegeCastlePicture values <= 9.

## Round 3 disassembly (checkpoint pass-004)
Input pass-003 (361 B unknown). Each r2-a1 proposal was independently re-checked against primary bytes
(analysis/scripts/round3/view.py, build_r3.py, tkdecode.py) before map.annotate.
- **L-015 verified (209 B).** $C78C, $D06A-$D07D, $F8F0-$F918, $F985-$F9B3, $F9FC-$FA0C, bank 12 $96F4-$9722
  (code + 28 B inline Text "PRESS BUTTON TO RESTART": $B2 dictionary ref, AT 06 00, 23 chars, 0), bank 14 $9C87-$9CA6.
  Static Code/Text, reachability unclaimed.
- **L-016 verified (77 B, conf 0.5).** Stale older-build code copies: bank 11 $B4A2-$B4AE, bank 13 $A2D0-$A2F1/$A2F3-$A2F6,
  fixed $F79A-$F7AD/$F875-$F87A. Aligned complete sequences ending in rts; evidence states that the $D3A7/$CDF6 targets are
  mid-instruction in this build.
- **L-017 verified (12 B).** rts / clc-rts gaps inside contiguous code streams (position + classified idiom + no data consumer).
- **L-018 verified (45 B).** Generic data $D61C, $FFF6-$FFF9, bank 13 $A2F8-$A31F.
- **L-019 deferred (0 B).** Labels/extents only. A merge would alter L-010 scene-package extents, so it is left to commentary.
- **L-020 (new, verified, 18 B): review of the r2-a1 retained bytes.**
  - $00 separators at bank 11 $B49F and bank 13 $A2CF/$A2F2/$A2F7 are generic data (0.5). As code each would be BRK,
    but IRQ/BRK $C0DF is a bare RTI and there are 0 BRK among the 7870 classified instruction starts. No reference reaches
    them, and each follows an rts.
  - Stale fragments are generic data (0.4-0.45). $F799 is an orphan operand byte. $F7ED-$F7EF (jsr $C08F) and
    $F87B-$F87F (lda #2 / jsr $A265) are truncated: their fall-through would enter InstrumentTable or the $FF fill.
    $F870-$F874 is a misaligned tail.
  - Competing reading recorded in the evidence: truncated stale code. It is not claimed because a Code region would
    assert invalid boundaries or fall-through into data.
- Remaining unknown: none. Open items are editorial only: commentary for the 35 new regions, and L-019 labels.

### Round 3 coordinator-review correction (pass-005)
- L-020 was revised for consistency with L-016. The aligned stale instruction fragments $F7ED-$F7EF, $F871-$F874 and
  $F87B-$F87F are now Static Code (conf 0.4). The structural claim is that they are instruction encodings left by an
  older build; they are not functional. The toolkit accepts a code region without a terminal instruction.
  The orphan operand bytes $F799 and $F870 stay generic Data.
- L-017 per-byte structural reasons (round 3, coordinator review). Each byte lies between classified instruction starts in a contiguous code stream, so there is no room for a multi-byte data object, and no data consumer reads it.
  - $C4EC, $C4ED: dead duplicate rts x2 directly after WaitFrame's rts $C4EB; the next byte, $C4EE, is classified code. This is the duplicate-epilogue idiom of the classified rts-rts pairs $F9CA/$F9CB, $F9E2/$F9E3 and $F9FA/$F9FB.
  - $CE2F: the third of a run of 1-byte rts routines. $CE2D (ObjOp62_Halt) is table-referenced and $CE2E (ObjStepHook) was observed; $CE2F has the same 1-byte form and is followed by code at $CE30.
  - $D1C4: dead rts after the tail jump `jmp AdvanceScript` ($D1C1) that ends handler $D1BA. It has the same form as the classified rts-after-jmp at $E59D, $85D8 and $9F34.
  - $D390-$D391: a complete 2-instruction `clc / rts` return-false stub after SampleObjInput's rts $D38F, before code $D392 (same idiom as $D299).
  - $E3C6: dead duplicate rts after rts $E3C5, before code $E3C7 (duplicate-epilogue idiom as above).
  - $E599: dead duplicate rts after the observed 1-byte routine $E598, before code $E59A.
  - $E59E: second dead rts after `jmp $C6F4` ($E59A) / rts ($E59D), before code $E59F (rts-after-tail-jmp idiom).
  - $E7C0: dead duplicate rts after rts $E7BF, before code $E7C1.
  - Bank 11 $B4A0-$B4A1: a complete `clc / rts` return-false stub between code $B49E and the stale code $B4A2 (same idiom as $D299 and $A2CD).
  None was dropped. Every byte has a positional constraint (classified code on both sides) and a matching classified idiom, not just the bare return opcode. The weakest are the rts-after-rts bytes ($C4EC-$C4ED, $E3C6, $E599, $E7C0); their precedent is the classified pairs in SndPlayNote.

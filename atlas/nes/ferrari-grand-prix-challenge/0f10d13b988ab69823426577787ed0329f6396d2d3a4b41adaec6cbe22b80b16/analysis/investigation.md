# Investigation ledger

Follow workflow.md's completion and investigation contract.

## Round 1

Checkpoint: pass-001c (maps/pass-001c.json, analysis/pass-001c-verification.json). Earlier
same-pass checkpoints pass-001 and pass-001b are superseded intermediate states (kept).

### Platform/bank facts established
- MMC1 control written $1E by InitMapper ($C035 -> SetMapperControl $C06E): PRG mode 3 (16 KiB at
  $8000 switchable, last 16 KiB fixed at $C000 = 8 KiB banks 14/15), CHR 4 KiB mode.
- SetPrgBank $C081 writes A (5 serial bits) to $E000-$FFFF; effective 8 KiB banks = 2*(A&$0F),
  2*(A&$0F)+1 (e.g. A=$16 selects banks 12/13 with bit 4 set).
- Reset: $C000 stub with INC $C024 (opcode byte $EE >= $80) mapper reset; each 16 KiB bank starts
  with an identical 0x95-byte stub and ends with the same vectors (NMI $0104, RESET $C000, IRQ $0314).
- RAM trampolines installed at $F040: $0104 = JMP $C19D (NMI), $0314 = JMP $C4C7 (IRQ: single RTI).
- Main loop $C0A5-$C162: per-screen dispatch through GameStateHandlerTable $C163 (25 words + 4 zero
  words) with PRG 16K bank 2 (states 1-7, 9-13) or 3 (8, >=14); state 0 = race path ($C0F5).
- Banks 8/9 are a near-copy of fixed banks 14/15 shifted by one byte (L-001).

### Method
1. Traced gameplay (scenarios R1-T1, R1-T2 in analysis/scenarios.json): 5440 frames, 6931 distinct
   ROM opcode addresses, 12027 contextual roots, 56 RAM opcode addresses ($80-$E8, $0104).
2. The toolkit's static discovery stops at every JSR on MMC1 (TK-003), so a local conservative
   recursive-descent tracer was used (analysis/tools/round1/tracer.py, build_code.py): roots =
   all observed (offset, CPU address, effective prg_banks) + reset + RAM-vector targets + the 24
   state-table handlers with the bank chosen by the dispatcher. Follows branches/JMP/JSR; PRG
   context from immediate SetPrgBank values and a callee exit-bank analysis; stops at indirect
   jumps, BRK/invalid/unofficial opcodes, instruction overlaps, mapper writes from the switchable
   window, bank switches inside the switchable window, and callees beginning with stack
   manipulation. Result: 11,606 instructions, 0 conflicts, all observed roots accepted.
3. Regions: contiguous runs split by bank, context and observed/static status (444 code regions).
   Fixed-bank views use prg_banks [0,1,14,15] unless the run calls into $8000-$BFFF.
4. Data with structural evidence: iNES header; CHR ROM as 32 x 4 KiB Image regions (PPU-only);
   8 vector tables; GameStateHandlerTable; 55 counted-loop tables (consumer loop bounds the exact
   byte count; tools/round1/tables.py, evidence/r1-counted-tables.json); 94 uniform runs >= 32
   bytes (6,680 bytes) as generic data.
5. Reset-stub copies (7 x 0x95 bytes) classified Code (Static, confidence 0.85) under a power-on
   view with that 16 KiB bank at $C000; reachability only under unknown power-on mapper state.

### Corrections within the round
- ZeroPageInitTable ($F7A6-$F810) was annotated Data (copy loop at $C112), then removed before
  pass-001c: the observed RAM fetches at $80-$E8 and `jsr $0080` show it is a code image executed
  in zero page. Left unknown (L-009, TK-005).

### Reachability vs structure
- Observed regions: 16,013 bytes of code with actual opcode fetches (R1-T2c/d/f include RAM edits:
  round index $0358 and $0370; execution there is artificial-scenario evidence, not natural
  reachability).
- Static code: 11,597 bytes (incl. stub copies), structurally supported, not observed executing.

### Lead outcomes
No leads existed at the start of round 1. Produced L-001..L-009 (analysis/leads.json).

### Remaining unknown (95,720 bytes, all PRG)
Per bank see analysis/progress.md. Largest: banks 8/9 (16,229; L-001), bank 11 (7,980) and 10
(7,762) (L-006), bank 0 (7,710), bank 13 (7,033), banks 2/3/6/7 screen data (L-005).
Unresolved indirect jumps: L-004.

## Round 2 disassembly (2026-12-14)

Input pass-001c (63.49%). Output **pass-002** (100.00%: 262,157 / 262,160 classified; 3 bytes unknown).
Intermediate checkpoint pass-002a (97.01%) after batch 1. Both are verified byte-identical.
Tools: analysis/tools/round2/. They are independent of the r1-a redirect tools, except that they reuse its
m6502 opcode table. lib.py reads maps, kinds, references and observed starts. check_data.py does the
conflict review of the proposals. apply_batch1.py and apply_batch2.py hold the annotations with their exact
evidence text. residual.py and consumers.py do the residual survey. l008_review.py is the L-008 check.

### Batch 1: the redirect r1-a proposals, reviewed independently
- **Generic-data groups (L-001, L-011, L-013, L-014, L-015).** For every range, check_data.py recomputed from
  pass-001c that:
  - all bytes were still unknown;
  - no byte was an observed opcode start in either the round-1 or the r1-a roots;
  - no branch/JSR/JMP from classified code targets the range;
  - the preceding region is data or ends in RTS/JMP;
  - no byte overlaps the r1a-extend code.

  The only flagged items were:
  - the JMP $C096 control-flow references from the power-on reset-stub copy views in banks 8 and 10. These
    are a view artifact, because the stub resets the mapper so $C000 maps the fixed bank before the jump.
  - the bank-5 tail start. The 18-byte "PRACTICE LAP TIMES" text before it was confirmed by the
    GameState13 copy loop (CPX #$12).
- **L-001 re-derivation.** Bank 8 equals bank 14 shifted +1 for 7,721 bytes. For 90 of 106 classified
  bank-14 JSR/JMP abs instructions, the copy carries operand +1. The only MMC1 control value written is
  $1E. SetPrgBank immediates are 0, 1, 2, 3, $15 and $16, plus the $C50B table (values 2/3). Neither trace
  has a context with banks 8 or 9.
- **L-010.** 1,239 r1a-extend instructions decode identically, with no overlap and the correct
  cpu-to-file mapping in the given context; 1,128 starts were observed. Spot-reading the static-only part
  showed coherent code (sprite/PPU writers, state-exit tails). Annotated by runs: Observed if every start
  was fetched, otherwise Static. The NmiMenuHandlerTable targets are labelled NmiMenuStateNN.
- **L-004.** The consumers were verified from the ROM bytes: NMI dispatch $C20C; $C4D6 with the $C50B
  bank byte; $810A; $AD80; $AB53. All BgPatch and SteerSign targets are classified code.
- **L-012.** Decoded $FCC0-$FE2C. Observed: $FD7E-$FDBC, $FDEE-$FDF3, $FE0E-$FE2C. The jump-table
  targets are the 8 APU writer routines. $FDD9 and $FDF4 are byte-identical to the observed trampoline
  $FE18, and $FE09 mirrors $FE0E. These are accepted as Static code. No caller of $FCC0, $FDBD, $FDD9 or
  $FDF4 is known, so their reachability is unresolved.

### Batch 2: the residual (7,832 bytes after batch 1)
- **L-010 handler data.** 16 gaps between classified regions, read by the newly classified handler code
  (abs,X/Y reads into the gap start) or containing A=1 text ("CONSTRUCTORS CHAMPIONSHIP", "THEN PRESS
  START", "RACE TERMINATED").
- **L-005 residual.** 33 ranges classified as generic data from their visible content: tile runs, text,
  attribute rows and $00 fill. The pointer setups $9BE5 -> $9CBF and $A071 -> $A10C were confirmed.
  Exact screen layouts are not established.
- **Non-code fragments.** $A262 run, $A08F, $A7FA, $AB8F, $A05F ($FF would overlap the code at $A060),
  $F0A3 ($04 run), $F7A0-$F7A5, and bank 12 $8096-$80FF (a 4-symbol bit-pattern table).
- **L-009 (reopened with a narrowed claim).** $F7A6-$F810 is now Data ZeroPageCodeImage.
  - The ROM copy is only read, by the copy loop at $C112, and is never fetched at its ROM address. The RAM
    copy executes.
  - Re-tested in round 2: map.annotate still rejects uploaded views (TK-005).
  - The round-1 objection was to denying that this is code. The evidence text says explicitly that the RAM
    copy executes.
- **Static code fragments with no caller.** Each decodes contiguously and ends on an observed or
  classified instruction boundary, with branch targets on instruction starts and known RAM/hardware
  idioms. Reachability is unresolved (L-017):
  - $AB56-$AB60, $9147-$914B, bank 12 $9FB4-$9FB8;
  - $C3E4-$C41E, a joypad cursor skipped by JMP $C424; its BNE targets $C41F;
  - $E920-$E93B PrintHexByte, plus its 16-entry HexDigitTiles table at $E93C;
  - $F243-$F27D, $F2D0-$F2D9, and the JMP entries $F4F6 and $F9BB.
- **Left unknown (L-016).** Three lone opcodes with no structure: bank 12 $8095 ($60), bank 12 $86DC ($60
  after JMP), and $C095 ($EA before ColdStart).

### L-008 check
12,283 bytes of Static code contain no BRK or invalid opcode, and no classified load/compare reads any of
them as data. The JMP run at $ABEC-$ABF2 is reached by branches.

### Rejection review
Nothing was rejected. The 3 remaining bytes are not a terminal rejection: each is one opcode byte with no
reference, fetch or pattern context. Code would rest on legal decoding alone. Data/padding would need a
fill or alignment argument, which L-016 proposes to test against the stub tails, including the older
image's "$60 $60 $EA".

## Round 2 redirect (2026-12-14, attempt r2-a)
- **L-016 split.**
  - $8095 (bank 12) and $C095: ready Code/Static proposals, based on cross-bank stub-tail evidence.
  - $86DC: unknown, with a rejection review in analysis/handoffs/round-002-redirect.md.
- **L-003 verified.** Restart codes work with ordinary input.
- **L-017 closed.** No fetches were observed.
- **L-018 (new).** Provenance upgrades for 16 Static regions that were fetched in r2-a.
- Details: analysis/redirect/r2-a/README.md.

## Round 3 disassembly (2026-12-14)
- **L-016, reviewed independently with analysis/tools/round3/review_apply.py.** The review re-checked:
  - stub identity in all 8 even banks;
  - the bank-8 one-byte shift against bank 14 (7,720/8,042 bytes);
  - the bit-5 test on the bank-12 fill (0/106 bytes);
  - references and fetches (round-1, r1-a and r2-a).
- **L-016 outcomes:**
  - $8095 in bank 12 was accepted as Code/Static: the vestigial RTS of the older stub include.
  - $C095 was accepted as Code/Static: a NOP that was the old JMP $C096 target.
  - $86DC was kept unknown and split out as **L-019 (blocked)**. Nothing in PRG references $86DB/$86DC and no fetch exists. The r2-a rejection review is upheld.
- **L-018.** 7 regions in which every instruction start was fetched were raised to Observed. 9 partly fetched regions stay Static, with fetch counts noted in their evidence.
- **Result:** checkpoint pass-003, verified byte-identical, at 100.00% (262159/262160; 1 byte unknown).

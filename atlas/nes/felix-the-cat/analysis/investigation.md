# Investigation ledger

## Round 1 disassembly (pass-001, 2026-12-09)

Checkpoint: pass-001 (maps/pass-001.json, analysis/pass-001-verification.json,
byte_identical true). Classification at checkpoint: 74.58% (195530 / 262160).

### Methods and evidence
- Bank model: MMC3 PRG mode 0 in every observed context ($C000 = bank 14,
  $E000 = bank 15). $2B = current switchable pair; $C90C maps R6=$2B, R7=$2B+1.
  Code executes at $8000 from banks 0, 2, 4, 8, 10, 12 and at $A000 from bank 13.
- Code: observed opcode fetches (traces/round-01/cov_a..cov_f.json) as roots plus a
  bank-aware static traversal (traces/round-01/tools/trav.py, full.py): branches,
  JMP/JSR targets resolvable in fixed windows or the same switchable bank, call
  fallthrough; stops at RTS/RTI/JMP, BRK, unofficial opcodes and unresolved windows.
  Extra static roots: reset/NMI/IRQ vectors, game-mode table $C26E (8 entries), and
  object state-handler lists from ObjTypeTable $A82C (bank 13; consumer $E156-$E17C,
  JMP ($0002); bank 12 context implied by reading the table from bank 13 at $A000).
  No decode conflicts. Every code region was validated by map.annotate decoding with
  explicit prg_banks views. Code: 19219 bytes Observed, 8813 bytes Static.
  Dispatcher check: JSR targets were scanned for PLA/TSX stack-tricks; none found
  (only $E918, balanced push/pull).
- Data: observed CPU Read events in ROM (range-filtered trace streams), minus
  bytes of discovered instructions, minus isolated bytes explained as 6502 dummy
  reads (byte after an implied/RTS opcode; page-cross reads 0x100 below a read
  address). Runs merged across gaps <= 4 bytes with no code evidence -> 34205 bytes
  Observed generic data. Static data: header, CHR-ROM (Image), vectors, title text,
  game-mode table, ObjTypeTable + handler lists, zero bank tails, and fixed-bank
  gaps inspected one by one (traces/round-01/tools/annotate4.py lists the referencing
  instruction or the visible non-instruction pattern for each).
- Toolkit static discovery was not usable for MMC3 (TK-003) and its documented
  parameters differ (TK-002); candidate generation was done locally and validated by
  the toolkit map decoder.

### Lead outcomes
- L001 attract demo: verified (observed, cov_f). Other leads L002-L009 produced; see
  analysis/leads.json.

### Remaining unknowns (66630 bytes)
- Level/data banks 1-11: ~57 KiB unknown interleaved with read data. Consumers are
  round-init and scrolling code; formats not decoded. Code-vs-data is not in doubt
  for most of it (no code executes from banks 1,3,5,6,7,9,11), but no bank-wide
  non-code argument was attempted this pass (lack of execution alone is not proof).
- Bank 0: 3340 bytes (sound engine data; JMP ($00F0)/($00F6) tables).
- Bank 13: 5528 bytes; bank 12: 416; bank 14: 19; bank 15: 4.
- Fixed-bank residues with code-like content but no known caller (L004): $C9A4-$C9B1,
  $C9C0, $C9D6-$C9DC, $CE01-$CE0B, $E849, $FA61-$FA62, $FEF5. Left unknown.

### Not established
- Natural reachability of Static code (object handlers for enemies/bosses not met).
- Exact table extents for Observed data runs (only read bytes plus <=4-byte gaps).

## Redirect round 1 (attempt r01-a, input pass-001)
- Static consumer-following parsers (analysis/redirect/r01-a/tools): levels.py (level
  headers -> column tables/defs/run tables/overlays/spawns), music.py (song table $A016,
  stream grammar), statcode.py (bank-aware traversal from dispatch-table targets: SFX
  records $92EF, special cmds $8CA5, stream cmds $8E93, env cmd $890A, boss lists
  $A116/$A12C), palettes.py (bank 8), anim.py (bank 2/3, partial).
- Result: proposals for 53682 unknown bytes (L010-L017) + L018 partial; see
  analysis/handoffs/round-01-redirect.md. Two phase-1 Observed-data islands
  ($9801-$9802, $9014-$9015 in bank 0) contradict static code decode.
- Negative: writing GameMode ($28) during play does nothing (mode-5 loop).

## Disassembly round 2 (pass-002, input pass-001 + redirect r01-a batch)
- Method: re-ran the redirect r01-a generators without touching the redirect records
  (traces/round-02/tools/reproduce.py): proposals.json and proposals_cont.json reproduced
  identically against pass-001 state. Spot-checked consumers against the ROM (absolute
  indexed readers of each table base in classified code: $802D, $80F7, $8645, $92C7,
  $8C8C, $88CE, $8E83, $83A1, $8A3E, $931E, $9FDB, $DF86, $8365 ...). Code proposals
  were checked with the toolkit decoder (each region starts/ends on instruction
  boundaries, last instruction RTS/JMP, no unofficial opcodes) and accepted by
  map.annotate with explicit prg_banks.
- Conflict fixed: removed Observed-data regions $9014-$9015 and $9801-$9802 (bank 0,
  ids 2142/2160); they are opcode/operand bytes of STA $0444 / LDX #$04 inside L012
  handlers (isolated dummy/interrupt reads), now Static code.
- Annotation: traces/round-02/tools/annotate_leads.py (log traces/round-02/annotate_leads_log.json),
  66565 bytes: L010 40538, L011 638, L012 1272 code + 166 data, L013 8060,
  L014 1739 code + 114 data, L015 229 data + 207 code ($977A), L016 514, L017 209,
  L018 9441, L019 2432, L020 754, L021 252. Data runs grouped by parser role; evidence
  text names consumer, context pair and extent argument.
- Residual 69 bytes (traces/round-02/tools/annotate_residual.py): 58 code (JMP block
  $8568, SFX triples $9652/$97F8, lone RTS bytes $9334/$A4FD/$A530/$A5E3/$C9C0/$E849/$FEF5
  at conf 0.6, routine head $A66B, select stub $C9D6, entries $CE01/$FA61), 11 data
  (SndDutyTable $885B read ORA $885B,Y at $87D1; $8D03/$8D1F-$8D20 table bytes of
  ADC/SBC $8D03,Y; $80 lead-in bytes bank 4 $8231, bank 6 $8000, bank 13 $A8EC;
  bank 1 $BFA7 $FF after the last stream).
- Result: 0 unknown bytes. Static code 12089 bytes (reachability not claimed for any
  Static region), Observed code 19219. Checkpoint pass-002 byte_identical true.
- Gameplay: S005 boss retry with lives/time refills (boss2.py) failed in sky stage 1-3
  (repeated deaths, no progress); bosses remain unvisited. Ending visited earlier (S006).

### Remaining uncertainty (not unknown bytes)
- Lone-RTS and unreferenced entry decisions are structural with confidence 0.6-0.8;
  no caller known. $80 lead-in bytes are generic data without a known consumer.
- L015 $80E9 table reader was not re-found by the simple absolute-index search
  (kept on redirect evidence; possibly pointer-based access).
- Natural reachability of $977A, boss handlers, $BA5F stream, placeholder anim slots.
- Field semantics (L009 header bytes, ObjTypeTable bytes 0-1, $B568-$B77F format).

## Disassembly round 3 (pass-003, input pass-002 + redirect r02-a leads L022-L029)
- Method: independent read-only ROM checks (traces/round-03/tools/verify_leads.py ->
  traces/round-03/verify_leads.json), then map.annotate edits through the JSON-RPC server
  (traces/round-03/tools/annotate_r3.py; before/after region dumps in traces/round-03/scratch,
  changed records in traces/round-03/annotate_r3_changed_regions.json). Validate, save,
  export and checkpoint pass-003: byte_identical true.
- L022: bank 8 $86B0-$86CF -> StatusBarTemplate, the boss-arena tally/sprite template
  copied to $6F00 by the RoundStartMode copy loop ($F563-$F570, LDY #$1F). The wrong
  palette claim was removed. Conf 0.9.
- L023: bank 3 $BA5F stream is the RLE source of template $E8CC (StoryScene $E742), not
  unreferenced. Added a $B780-$B781 shared-bytes note to region 0x7792. Boundaries kept.
- L024: bank 1 $A000 is the terminator of drum pattern 9 ($9FD4, which crosses banks 0/1).
  $A001-$A015 is NoiseDrumPattern12, split out. Bank 0 $9F96-$9FFF evidence now names
  patterns 5-11.
- L025: bank 3 $B1F7-$B225 split into TextFadeStepTable (32) and TextFadeColour1/2/3
  (5 each). Index domains come from TextSequencerStep_Load.
- L026: the $80 lead-ins at bank 4 $8231, bank 6 $8000 and bank 13 $A8EC are now
  unreferenced blank level column definitions (conf 0.85, still Data).
- L027: the 7 lone RTS bytes stay Code/Static 0.6. Their evidence now lists the checked
  constraints and states the residual doubt. The pattern argument is withdrawn.
- L029: 11 Static code regions got an evidence note for the 323 instruction starts fetched
  in the artificial boss-arena run (all inside those regions, checked). Provenance stays
  Static, with no natural-reachability claim.
- L028: commentary only, deferred to the commentary refresh.

### Remaining uncertainty (not unknown bytes)
- Natural reachability of Static code (12089 bytes) is unproven, including the boss
  handlers, which were reached only artificially.
- The lone RTS decisions still carry low confidence (0.6). $FEF5 is the weakest case.
- Boss defeat and the tally were not observed. SFX roles for $02/$04/$07/$08/$0B/$0E/$0F
  have no runtime confirmation.
- L009 field semantics are still open, along with $B568-$B77F format details.

## Disassembly round 4 (pass-004, input pass-003 + redirect r03-a leads L030-L031)
- Method: ROM byte checks asserted in traces/round-04/tools/annotate_r4.py (results in
  traces/round-04/verify_leads.json), then map.annotate evidence/confidence edits through the
  JSON-RPC server; before/after dumps in traces/round-04/scratch. Saved r03-a runtime evidence
  reused; no new emulator runs. Checkpoint pass-004 byte_identical true.
- L030 (verified): bank 8 $86B0-$86CF (phys 0x106C0-0x106DF) is the boss bonus display
  template, one complete RAM animation after the $F563 copy to $6F00: count $07 + seven
  [X, Y, tile, attr] records (+$00-$1C; tiles $D5/$D7 = "P"/"ts", $C1 digits) and a one-frame
  frame list 00 E3 80 (+$1D-$1F; $6F1D-$100+$E3 = $6F00). AnimTablePtrs[$27] -> $83D2, whose
  first word is $6F1D, so boss animation 1 is drawn by the generic DrawObjectMetasprite path.
  Structural: exact copy-loop extent + ROM bytes; runtime readers only from the artificial
  $0620=2 defeat run. Conf 0.9 -> 0.95; label StatusBarTemplate kept (misnomer noted in evidence).
- L031 (verified): generic defeat setter $E0DB (A9 02 9D 16 06) noted on region 0x1E07E.
  27 Static code regions carry "observed in artificial scenarios only" notes (768 distinct
  instruction starts, r03-a bd_02/bv_05/bv_08/bv_22, 0 data conflicts). World 2/3/9 boss
  states 4/5/11 are artificial-run provenance, not natural reachability.

### Remaining uncertainty (not unknown bytes)
- Natural reachability of Static code (boss handlers, defeat/tally sequence) is unproven;
  all boss evidence comes from RAM-shortcut scenarios. Worlds 4-8 bosses unvisited.
- Lone RTS bytes stay Code 0.6 (L027); SFX $02/$04/$07/$08/$0B/$0E/$0F roles unconfirmed at
  runtime; L009 semantics open.
- Commentary prose for StatusBarTemplate/RamVramCmd/type-$27 list/BossDefeated_* still to refresh.

## Disassembly round 5 (pass-005, input pass-004 + redirect r04-a lead L033; final acceptance)
- Method: ROM byte check (template bytes) and region/offset assertions in
  traces/round-05/tools/annotate_r5.py (results traces/round-05/verify_leads.json), then 12
  map.annotate edits via JSON-RPC (log traces/round-05/annotate_r5_log.json; changed records
  traces/round-05/annotate_r5_changed_regions.json). Before/after dumps assert identical region
  ids, offsets, lengths, kinds, provenance, confidence, views and comments (1401 regions).
  Saved r04-a evidence reused; no emulator runs. Checkpoint pass-005 byte_identical true.
- L033 (verified): region 0x106C0 (bank 8 $86B0-$86CF, 32 bytes, Data, conf 0.95) label
  StatusBarTemplate -> BossBonusDisplayTemplate, matching the restored source; evidence now
  lists world digit tiles $C3..$CF/$D3 for worlds 1-7/9. 11 Static code regions received
  "artificial scenario S011 only" notes: 233 instruction starts first fetched in r04-a arena runs
  bv_11/14/16/18 (worlds 4-7, boss states 6-9; 0 Data fetches). Regions: 0x18A5+68 (Sfx18),
  0x19374+238 (Obj08_Spin), 0x1A0E9+3, 0x1A256+695, 0x1A541+178, 0x1A5F4+135,
  0x1A683+405 (BossWalk*/HitWall*/state-7 walk), 0x1D7DD+5, 0x1DF06+48 (LaunchDebris),
  0x1DF3E+126, 0x1DFC3+32. bv_19 (plain 8-1 play) not used. Provenance kept Static; no natural
  reachability claimed. World 8 boss (state 10) not reached (S012).
- L032 (commentary-only, left ready for the final-acceptance commentary phase): RoundInfoTable
  bit 7 = 250 time limit (sole reader $F3E3); fix flagged-round list 6-3 -> 7-1. No map edit.
- Follow-up (coordinator): region 0x43D4 evidence prose StatusBarTemplate -> BossBonusDisplayTemplate
  (single evidence edit, no other field changed); checkpoint pass-006 byte_identical true.

### Remaining uncertainty (not unknown bytes)
- Natural reachability of boss/Static code remains unproven (artificial scenarios only); world 8
  boss unvisited. Lone RTS bytes (L027), uncalled SFX, L009 semantics unchanged.

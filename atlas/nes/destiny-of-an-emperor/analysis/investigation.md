# Investigation ledger

## Round 1 disassembly (2026-12-03), checkpoint pass-001

Game: Destiny of an Emperor (Capcom, NES US, 1989); MMC1 PRG mode 3 throughout (16K bank at $8000,
fixed 8K banks 30/31 at $C000-$FFFF; all observed contexts are [2k,2k+1,30,31]).

### Method
- Observed code: opcode fetches from analysis.contexts across scenarios S1-S12 (analysis/scenarios.json),
  merged in analysis/scratch-tools/coverage.json (13241 contexts).
- Static code: local closure (analysis/scratch-tools/closure.py) from observed instructions in the same
  effective bank context: branches, JMP abs, JSR targets and returns; static targets in $8000-$BFFF from
  fixed-bank code are not followed (bank unknown). Paths with illegal/BRK opcodes or overlaps are rejected
  (no rejections in final run). Branch-always idioms (clc/bcc, sec/bcs, ld# + beq/bne/bpl/bmi) suppress fallthrough.
- Inline-argument contracts (verified on observed code):
  - $C25A: TSX; reads word at caller-of-caller return ($0103/$0104), advances it by 2 -> any routine whose
    first call is JSR $C25A takes 2 inline bytes after its JSR (165 sites; classified as Data words).
    Observed: JSR $C33A at 0x3cf05 continues at 0x3cf0a; JSR $DD64 at 0x34842 continues at 0x34847.
  - $C10C: ASL/TAY/INY/PLA/PLA/LDA (ptr),Y... inline jump table dispatcher; never returns to the site.
    6 tables classified (extent = up to the lowest same-window handler or an observed instruction).
  - $C4E4: copies 255 inline bytes to $0600 and JMPs $0601 (RAM-executed code) -> left unknown (lead L001).
- Data:
  - Banks 0-9: 2bpp tile graphics (tile-sheet renders; >=35% illegal-opcode density in every 256-byte chunk;
    no fetches; observed 384/576/2032-byte uploads from banks 0,1,3,4,9). Generic data, Static (+Observed reads).
  - Observed ROM data reads (reads.json: battle start, battle portrait, castle->town) not overlapping code.
  - Per-16K-bank reset stubs at $FFD8 (code view with bank in $C000 at power-on), trailer bytes $FFDF-$FFF9,
    vectors $FFFA-$FFFF (EE79/FFD8/EE79).
  - Gap tables referenced by known code via abs,X/abs,Y loads (gaprefs.py; criteria: illegal density >=0.5,
    or >=0.4 and referenced at the gap start, or <=64 bytes with >=2 references starting at the gap start).
    Excluded 0x3e9a4 (starts with trampoline code). Palette data at 0x3c5ff ($C5EF), note-period table 0x20a09.
  - Uniform $00/$FF runs >=32 bytes; text-like runs in the menu charset (11 runs incl. credits in banks 14/15).

### Results
ROM classification: 48.07% (126008 / 262160 bytes classified; 136152 bytes unknown).
Code 26084 (Observed 18478, Static 7606); Data 99924 (Static 93817, Observed 6107). See progress.md for per-bank counts.

### Unresolved / not classified
- Banks 10-15, 17-25, 27: data-looking, no fetches, consumers unknown (lead L004/L005/L006). Code vs data
  not decided because illegal-opcode density (0.32-0.47) alone is ambiguous.
- Code-like gaps in banks 26-31 without known callers (L002), RAM-copied routines (L001), switchable-target
  dispatch tables (L008).

### Lead outcomes this pass
None consumed (fresh workspace). Produced L001-L009 (analysis/leads.json).

## Round 1 redirect (2026-12-03), attempt r001-a, input checkpoint pass-001

Research dir: analysis/redirect/r001-a/ (scripts + JSON evidence; maps/state/source untouched, hashes verified).

### Method
- Unknown complement: unknown_ledger_raw.json (349 gaps, 136152 bytes) -> unknown_ledger.json with dispositions.
- labels.py: commentary label -> physical/CPU table (labels.json) by walking commentary/source/game.asm.
- explore.py: static recursive descent with this ROM's contracts: FetchInlineWord ($C25A) users skip 2 inline
  bytes; JumpTableDispatch ($C10C) inline tables; RunInlineRamCode ($C4E4) copies site+3.. to $0601 and the
  RAM routine is decoded in RAM space; FarCallReturn ($C4FB) .word W resumes ROM at W+1 in SavedBank (verified
  on the observed title-screen block, resume $8832 after word $8831); bank tracking from `lda #n; jsr SetBank/
  SetHomeBank` and SetHomeBank12/13/14 in fixed and RAM code; rejects paths with illegal opcodes or overlap with
  classified data. Seeds: all classified code (pass-through), message $F8/$F9 call targets, NPC setup pointers,
  far-call targets.
- Text: PrintMessage/Text_BuildLine control codes modelled in msgparse.py ($F8 lo hi call, $F9 lo hi at line
  start = continue in bank 13 (hi<$80) / 14, $80-$E9 dictionary codes with 1 argument for handler index 0-4,
  $EA-$EC specials, $EC/$FE/$FF end, $FB-$FD line ends). 866/872 nonempty messages end exactly at the next pointer.
- Tables: wordtab.py / npc.py / inline checks: lo/hi pointer tables bounded by the first record address,
  monotone pointers, terminator at each record end, final record ending at classified fill.

### Results (proposals: analysis/redirect/r001-a/proposals.json)
- L010 code 8480 + inline words 502 + jump table 8 bytes (+7-byte correction of region 451, 0x35742 code):
  bank 13 event scripts $9000-$B4B9, bank 14 battle/event pieces, bank 7 prologue/attract code $9140.., fixed
  bank gaps ($C06E, $C08F, $C4CB, $CE2D, $CFA1, $D5B6, $E3EE.., $E908, $E921, $E994, $F0BF, $F0D0, $F11E).
- L011 RAM-executed inline routines: 1447 bytes in 34 blocks.
- L012 candidate unreached fragments: 232 bytes (no caller found).
- L013 message text banks 10/11: 28736 bytes.  L014 tables in banks 11/12/13: 15567 bytes.
- L015 residual data tables in explored gaps (~5.4 KiB, consumers listed) not packaged; L016 generic data 1037 bytes.
- Runtime: title idle timeout naturally runs bank 7 (prologue "This is the true story"); 20 fetches on unknown
  bytes all match the static decode; none inside proposed data (obs_title_timeout.json).
- TK-005 confirmed (Read events include instruction bytes); no read-derived Data region overlaps plausible code.
- L007: progression RAM contract identified statically (CurrentMap $47, $6014/$6016-$6019 saved map/pos,
  EventFlags $6550, TriggerDoneFlags $6500, GeneralFlags $6300, PartyMembers $60A8); not runtime-tested.

### Negative results / limits
- No caller or split lo/hi pointer table found for $9CCE/$A8FD/$A9D7/$ADFA (searched abs operands and
  lo/hi tables at every stride 1-256).
- Bank 12 $8000-$8316 and bank 13 $BDE5-$BED2: no consumer found (generic data proposal only).
- Not investigated this pass: sound sequence data (8K banks 16/17, L006), map data 16K bank 9 (8K 18/19) and
  16K banks 5-7 data (8K 10-15 except bank 7 code), bank 14 remaining unknown, fixed-bank $C217/$D0BC/$D72A/
  $FAE0/$FE0D gaps.

## Round 1 redirect continuation r001-b (2026-12-04) - READY-FOR-DISASSEMBLY
Input checkpoint pass-001 (maps/current.json, analysis/state.json, ROM sha256 unchanged before/after runtime:
analysis/redirect/r001-b/sha_before.txt, sha_after.txt). Research dir analysis/redirect/r001-b/ (build.py
reproduces proposals.json from the map + r001-a proposals; explore.py/rdis.py copied from r001-a).

### Methods and results
- L015 residuals packaged (6368 B) with consumer per entry. Re-check found code inside: window descriptor
  table walk ($EDA8/$EDD8, 48 slots, descriptors $E9A2-$EDA7) gives $F8 callback targets run in the caller
  home bank (Window_PrintText: RestoreHomeBank, push $CBD7, JMP (Ptr)) -> bank14 $8DB8/$8F69/$92F9/$967F..$96AB,
  bank13 $90CC (L017).
- L017: four JSR $C4E4 sites inside classified code start RAM blocks that fill gaps exactly (13:$881A,$94C5,
  14:$84B3,$8637); bank14 $A49D is fall-through after returning helper $E3C0 (explorer heuristic had treated
  its pha/pla as a stack-manipulating callee). Fixed $D5E0 reached from $8F82.
- L006 sound: header table $8A50 = 51 ids; SFX headers $8AB6-$903E, music $9061-$BE85; all pointers within
  $8AB6..$BEEC; $854E inline jump tables at $85BD (7) and $87BB (10) with targets $8638/$890F as code.
- L018 map: MapGetMetatile block table bank9 $A700 (64x32 x (index, bank)); 72-byte blocks at $8000+i*72;
  max index per bank (5:226, 6:226, 7:121..226, 12/13:0..10) bounds blocks exactly to the reset stub $BFD8.
  Bank 7 $8000-$9140 = two warp pointer tables (240 and 176 entries) + 9-byte records consumed by bank-14 RAM
  routines $BC67/$BD65. Bank 9: tilesets (base table $D9B6=$80/$8D/$9A), world block table, field CHR $BA00
  (ChrUploadInline mode 1, $80 tiles x 8 B), tile graphics. No code bytes in any claimed range.
- L019 candidate code without caller: $C12C, $C217 (VRAM list writer), $D72A, bank14 $AE23/$B429.
- L007 runtime: $60-$63 patched in battle + RETREAT relocates the field; reached a later-region scripted boss
  battle (Cao Pi). Direct PC edits fail (cooperative task scheduler $C000). SRAM not writable (TK-006).

### Negative results / limits
- Remaining 21 unknown bytes are ambiguous fillers (ledger analysis/redirect/r001-b/unknown_ledger.json).
- Sound sequences not parsed per channel (header-bounded generic sequence data); bank-9 tileset internal
  sub-layout not bounded (data role from consumer, bank is data-only).
- Ending/credits not reached (needs SRAM event flags or natural play).

## Round 2 disassembly (2026-12-04), input pass-001 -> output pass-002

### Method
- Restored analysis/state.json (map.load). Independent validator analysis/scratch-tools/r002/validate.py + inl.py over
  the combined redirect batch (r001-a 601 entries, r001-b 351 entries): overlap, bank-context resolution, re-decode,
  control-flow target alignment (with SetHomeBank tracking for RAM blocks), inline-word JSR contracts, FarCallReturn
  resume alignment, data-vs-code-target conflicts. Only flags: reset-stub `jmp $EFC9` views (post-MMC1-reset bank, expected),
  RAM-block JSRs before bank tracking (resolved with tracking), the known region-451 overlap (corrected).
- Spot checks: world block table bank 9 $A700 indices per bank (5/6: 0..226, 7: 121..226, 12: 0..10) => 72-byte block
  ranges end at $BFD8; fixed-bank generic data $FAE6/$FE0D/$EE08 visibly 1/2bpp graphics; candidate fragments listed by hand.
- Applied with map.annotate (build_entries.py -> entries.json -> apply.py): all Static; RAM-executed blocks as Data.

### Results
ROM classification: 99.99% (262144 / 262160 bytes classified; 16 bytes unknown).
Accepted: L010 8480 code + 510 inline/table + 7 correction; L011 1447 RAM-block data; L012 203 code + 29 data;
L013 28736; L014 15567; L015 6368; L016 1567; L017 331 code + 337 data; L018 59968; L006 52 code + 12372 data;
L019 162 code + 2 inline. Rejected: none. Residual data 5 bytes (0x3632D+3, 0x3E9B0+2).

### Remaining unknown (16 bytes, lead L020)
0x1D2D3 (60, bank7 $92C3), 0x38A88 (EA, bank14 $8A78), 0x3C1BE-0x3C1C2 (EA x5, $C1AE), 0x3E9AF (40, $E99F),
0x3FAF0-0x3FAF5 (C1 A0 03 4C 1A C5, $FAE0 duplicate tail), 0x3FE1A-0x3FE1B (60 60, $FE0A). Each is a lone
rts/rti/nop or NOP run / stale tail copy with no reference or fetch: code vs padding materially ambiguous.

### Runtime (artificial, $60-$63 edit)
Cao Pi boss battle -> defeat -> home-castle revival sequence traced: 6686 ROM contexts; 52 fetches on round-2 Static code
(consistent with static decode), 0 on data/unknown (analysis/scratch-tools/r002/coverage_r002.json).

## Round 2 redirect r002-a (2026-12-04), checkpoint pass-002 (map sha256 6644df9b...dd1a, unchanged)

### L020 residual re-investigation (reopened: new evidence, not a replay)
Prior barrier (round-2 disassembly): "code vs padding materially ambiguous; needs a reference/fetch". Changed facts:
exhaustive reference search, stale-copy proof, consistency with accepted neighbours, precedent scan, broader watches.
Artifacts: analysis/redirect/r002-a/ (xref_resid.py, splitxref.py, deadscan.py, callers.py, watch.py/watch_log.jsonl,
ending*.py/json/png, proposals.json via build_proposals.py).

Methods (all bank-aware; fixed bank = PRG bank 15 at $C000):
- Decoded all 16554 classified-code instructions: no abs/indexed/indirect operand or branch targets any residual address
  (or address-1) in a compatible bank.
- Raw word search (address and address-1 for RTS dispatch) over the whole ROM: hits only in graphics (banks 0-8),
  text bytes, world block table, NPC lo-table, window-descriptor fill (`0A FE` control text) - none in a pointer context.
- Message/window call codes: PrintMessage/Text_BuildLine `$F9 lo hi` uses hi|$80 for bank 13 (bit7 clear), so the
  masked encodings were searched too: none after $F8/$F9. Immediate lo/hi pairs (LDA/LDX/LDY within 12 bytes): one
  coincidence (bank13 $ACFC `lda #$FE / sta $6E / ldx #$09`).
- Split lo/hi tables: every pair of indexed table loads within 24 bytes of code (303 loads) - all apparent matches are
  compare/value tables ($8C00/$8C58 coordinate compares, $A600/$A700 name tables, $D7DA/$D7F3) or indices beyond the
  table extents; no dispatch semantics.
- 7 JMP (ind) sites: SndVector/JumpPtr (inline word tables after JSR - covered by word search), TaskEntryPtr (immediate
  pairs - covered), Window/Message/NPC Ptr (descriptor/text/NPC-record words - covered). Vectors: NMI=IRQ=$EE79, RESET=$FFD8.
- Precedent (deadscan.py): every lone RTS/NOP after an unconditional transfer that is classified Code is named by a
  dispatch table (bank14 $8AF6/$8BF4/$8C53/$8C6E/$8D47 from the $898C table; $EF38 NOP = `bmi` target). Classified
  code contains no other unreferenced post-JMP/RTS byte; the only NOP in classified code is that branch target.
- Runtime (bounded, aggregates only, server on a store copy): field_start 312+1512 frames, battle1, Cao Pi boss, overworld,
  after_battle1, defeat-home, town house 308 frames each with seeded random inputs; artificial ending 1800 frames.
  0 fetches on any residual byte (watch_log.jsonl, ending_watch*.json). Prior coverage files also 0.

Per residual (proposal ids in analysis/redirect/r002-a/proposals.json; all Data, Static):
- 0x1D2D3 bank7 $92C3 `60`: follows `ldx #$2E / txs / jmp Prologue_End` (unconditional), precedes PrologueTextPtrs
  ($92C4 base, even index). No reference. -> P3-data-1D2D3 (0.8).
- 0x38A88 bank14 $8A78 `EA`: follows `pla / pla / jmp Battle_EnemyFreeRound`; next byte $8A79 is the `bcc` target from
  $8A63. -> P3-data-38A88 (0.75).
- 0x3C1BE-C2 $C1AE `EA x5`: uniform NOP run after Multiply24's RTS, before referenced Divide16by8 ($C1B3: jsr at 0x3E5F2).
  -> P3-data-3C1BE (0.8).
- 0x3E9AF $E99F `40` (RTI): follows `jmp $B3DA`; precedes accepted data BF 6B and window descriptors; no vector/frame
  return can land here. -> P3-data-3E9AF (0.8).
- 0x3FAF0-F5 $FAE0 `C1 A0 03 4C 1A C5`: byte-identical copy of the preceding live bytes 0x3FAEA-0x3FAEF (hi byte of
  `jsr $C13F`, `ldy #3`, `jmp PaletteFadeOut`) - a stale shifted tail. A start at $FAE0 decodes cmp ($A0,x) / illegal
  SLO / illegal NOP / cmp $F8 overlapping accepted data 0x3FAF6, so the first byte is provably not code; $FAE1/$FAE3
  sub-starts are unreferenced copies. -> P3-data-3FAF0 (0.85).
- 0x3FE1A-B $FE0A `60 60`: inside an RTS run $FE09 (NextRandom end, Observed) .. $FE0C (NullRoutine, Observed jsr target)
  .. $FE0D (already accepted Data, same byte/status). -> P3-data-3FE1A (0.8).

### Rejection review of the competing "unreached code" interpretation (per evidence-policy.md)
Claim needed: each byte is non-code (generic data), not a specific structure. Decisive evidence: unconditional predecessor
ending exactly at the range start + exhaustive absence of references + no fetch + pattern (stale copy / uniform run / RTS run).
Rules out: fall-through execution, every static reference form used by this game (abs/branch, inline JSR word tables,
RTS-dispatch words, $F8/$F9 encodings, lo/hi tables, immediate pairs, vectors). Does not rule out: a computed address
from arithmetic on RAM state (no such mechanism exists in decoded code), or removed-code origin (irrelevant: as built, the
bytes are not executed). Strongest competitor: "dead code" (habitual RTS after JMP, NOPed-out instruction). Even then the
bytes are not part of any executed or referenced routine, the prior rounds already accepted the identical case 0x3FE1D,
and the policy allows clearly non-executed filler bounded by unconditional flow as generic data. If disassembly
rejects this standard, the only remaining test is a fetch during unvisited states (shop interior, tactics, level-up),
which is blocked mainly by TK-006 (SRAM) and is a slim prospect given zero references.

### Secondary
- L012/L019 callers: callers.py (raw, RTS-1, masked $F8/$F9) - only coincidental hits; reachability still UNRESOLVED.
- Ending/credits visited ARTIFICIALLY (PC=$E994 StartEndingBank7 from field_start at WaitFrame): field epilogue scenes
  alternating with staff credits (GAME DESIGN / CHARACTER DESIGN); scenario M-ending-r002a.
- Prologue Start-abort run not completed (execution timeout while two servers shared the CPU); static flow suffices.
- Not pursued: text character-map screen check (needs a message containing the unconfirmed glyphs - commentary-only
  value), shop/inn interior, tactics, level-up (SRAM state, TK-006; no internal-RAM route identified).

## Round 3 disassembly (2026-12-04), input pass-002 -> output pass-003 (map sha256 3c0aebbe...711d)

### Independent review of redirect r002-a proposals (lead L020, 16 B)
Claim reviewed: each range is non-code as built (generic Data), not a specific structure or fill role.
Checks performed (artifacts analysis/scratch-tools/r003/):
- Preceding flow (ctx.py): re-decoded each predecessor Code region from its start; the last instruction is an unconditional
  transfer ending exactly at the range start: `jmp $926A` (bank7), `jmp $9FCC` (bank14), `rts` $C1AD, `jmp $B3DA` $E99C,
  `jmp $C51A` $FADD, `rts` $FE09. No fall-through.
- References: re-ran r002-a xref_resid.py / splitxref.py / deadscan.py on the pass-002 map (0 operand/branch hits over 16554
  instructions). Added an independent scan (viewscan.py) that decodes every Code region at its own recorded view address
  with its own prg_banks context (not the linear 16 KiB assumption): 0 hits incl. branch targets. Because the ROM is
  otherwise fully classified, the searched code set is complete.
- Non-hits examined: imm pair at bank13 $ACFC `lda #$FE / sta $6E / ldx #$09 / ... txa` is a value setup, not a pointer;
  split-table candidates $D7DA/$D7F3 are flag tables tested with `beq` before fixed JSRs, $A600/$A700 are name tables;
  raw/RTS-1 word hits fall in graphics/text data only. Vectors NMI=IRQ=$EE79, RESET=$FFD8.
- Execution: 0 fetches of any residual byte in coverage.json (13241 roots) and coverage_r002.json (6686) - consistent with
  the r002-a watches. Neighbour $FE0C (Observed RTS) is fetched; $FE0A/$FE0B are not.
- Pattern evidence: $FAE0 six bytes duplicate 0x3FAEA-0x3FAEF (stale tail; first byte cannot begin code without running
  into established data); $C1AE uniform 5x NOP between RTS and referenced $C1B3; $FE0A-B part of an RTS run whose
  successor byte 0x3FE1D is accepted Data; $92C3/$8A78/$E99F lone opcodes after JMP.
Decision: ACCEPT all six as generic Data, Static, no label (regions 2235-2240; comment cites proposal id). Rejected: none.
Reopening note for 0x3E9AF (left unknown in round 2 as "lone opcode, ambiguous"): the round-2 decision lacked the
complete bank-aware reference search; with the full code set known and no reference/fetch, the only competitor
("unreached code") has no entry path, so code-vs-data is no longer materially ambiguous. The evidence-policy caveat that
"an unreferenced return opcode lacks sufficient structure on its own" applies to claiming code; here the lone opcode is
not the sole evidence. Meaning/origin (patched-out bytes, leftovers) unresolved; reachability: none found.

### Global sanity
map.validate ok; romatlas map validate maps/current.json ok; Code/Data overlap 0; 2240 regions (1034 Code, 1206 Data);
unknown ranges: none. Checkpoint pass-003 verify ok, byte_identical. No gameplay run (no unknown bytes left to evidence).

# Investigation ledger

## Round 1 disassembly (2026-12-18)

Pre-existing scripts in analysis/tools (tracer.py, m6502.py, roots.py, gaps.py, levels.py, lvl2.py,
vm.py, dl.py; dated 2026-12-17, no recorded results, empty state.json) were reused after review.
Round-1 additions: drv.py, play2.py (traced scenarios), gapscore.py (code-plausibility screen),
classify.py (region plan), covcheck.py (runtime-vs-plan cross-check), apply.py (RPC annotate),
stats.py (per-bank counts).

### Bank model (confirmed)
- MMC3 PRG mode 0: $C000 = bank 14, $E000 = bank 15 in every observed context.
- $A000 (R7) observed only with banks 10..13; $8000 (R6) observed only with banks 0..9.
- No instruction fetch observed in $8000-$9FFF, i.e. banks 0-9 are never executed in round-1 traces;
  no static control transfer targets them either. Bank selection helper: $FF6F -> $E2D8
  (`stx $8000; sta $8001; rts`).
- Every PRG bank starts with $FF $FF <bank#> + "PB" signature (banks 0-5 add 11x $3D; bank 15 adds
  "-PB MAIN STEP"). Vectors: NMI $E0E3, RESET $FFAE (jmp $E010), IRQ $E17F.

### Code (banks 10-15)
- tracer.py static recursive descent: roots = vectors, fixed export jump tables $FF60-$FFDA (bank 15),
  $C006-$C089 (bank 14), $A006+ jmp lists in banks 10-13, reviewed indirect tables (roots.py) and
  inline `jsr $EF63`/`$FF84` dispatch tables (A-indexed; extent = up to the lowest forward handler; every
  table ends exactly at its first handler). Bank context per jsr $FF6F/$E2D8 with immediate A/X and
  reviewed bank-select helpers (R7CALL). Result: 32,815 code bytes, 19 tables, no unresolved indirect
  jumps, one expected barrier stop.
- Runtime cross-check (covcheck.py): every fetched ROM instruction offset in round-1 traces is a planned
  instruction start; zero conflicts.
- Orphan routines classified as Code with Static provenance, confidence 0.8 (structure only; no caller,
  reachability unresolved — lead L-001): 15:$E2F4-$E310, 15:$E80C-$E837, 15:$EF05-$EF41,
  15:$EF79-$EF80, 14:$DE79-$DE89. Each is a coherent routine (RAM/PPU operands, calls/jumps into traced
  code or sibling of a traced helper).

### Data
- Gaps in banks 10-15 not covered by code/tables were screened by gapscore.py (chains of >=4 plausible
  official instructions ending rts/jmp/rti with plausible operands). Gaps with zero score -> generic Data
  (most have direct indexed reads from traced code). Gaps with nonzero score were reviewed by hex dump:
  12:$B670-$BFFF (pointer pairs), 13:$BAEA-$BC57, 13:$BD1E-$BFFF (2-byte duration/button-like records,
  probably demo input), 14:$D41B-$D83E (nibble lookup table), 15:$F906-$F945 (word table) — all data.
  15:$E2F4 gap split into orphan code + data table $E311-$E390 (read by `lda $E311,x` at $E2E7).
- Banks 0-5: area layout data (lvl2.py structure: metatile sets, room grids, screen maps) consumed by the
  area loader 11:$A810 (`$D2` area index -> 96 x 19-byte records at 11:$A103..). Classified as generic Data
  body + header + $FF tail Padding (sub-structure boundaries not yet annotated separately: lead L-003).
- Banks 6-9: pointer list at $8006 + records, read via R6 selection from banks 10/14/15; format not
  decoded (bank 9 used at NMI time; likely music). Generic Data (lead L-004).
- CHR banks: Image (PPU-only pattern data). iNES header: Data.

### Remaining unknown (6 bytes)
- Single $60 bytes without references: 12:$A016, 14:$C08A, 14:$CBCE, 15:$F65E, and $60 $60 at
  15:$FFDB-$FFDC. Each is an isolated RTS opcode after a table/jump list; an unreferenced return opcode
  is insufficient structure on its own (evidence-policy.md). Lead L-002.

### Runtime evidence and exclusions (round 1)
- Valid fetch union (cov2/cov3/cov4 minus excluded contexts): 7947 ROM instruction starts, zero conflicts
  with the map (analysis/tools/covcheck.py). No RAM execution (unique_instructions == ROM starts).
- Excluded: area $5F artificial run mapped bank 14 at $8000 and executed $FF fill at 15:$FE1F-$FF5F
  (ISC abs,x runaway) — not code evidence; filter in classify.load_cov (contexts prg_banks[0]=14).
- 9,703 code bytes carry Observed provenance (every instruction start of the region fetched, mostly in
  artificial RAM-patched scenarios — observed execution, not natural reachability); 23,271 Static.

### Lead outcomes
- Produced: L-001..L-006 (analysis/leads.json). Consumed: none (leads.json was empty).

## Round 2 disassembly (pass-002)
- L-002 review (primary bytes re-read from input/game.nes):
  - L-002a ACCEPTED: banks 10/11/13 header export jmp blocks end with a 1-byte $60 that unused slots target (already Code);
    banks 12 ($A016, after $A006/$A009 jmps + $A00C-$A015 data words), 14 ($C08A, after 44 jmps) and 15 ($FFDB, after 41
    jmps) carry the same byte in the same template position. Independent constraints: template position + value identity
    with referenced stubs + padding value $FF elsewhere. Code/Static conf 0.85; reachability not claimed (no slot targets it).
  - L-002c ACCEPTED: 14:$CBCE follows AreaScrollHandlers (96 words ending exactly there); 3 other handler tables are
    followed by their lone-RTS no-op handler; index 96 is outside the AreaIndex domain, so no data consumer; $CBCF begins a
    table-referenced routine. Code/Static conf 0.75; unreferenced.
  - L-002b REJECTED for now (unknown kept): 15:$FFDC second $60; no other bank has a doubled stub, so the template gives no
    structural role for it; competing filler-data interpretation equally plausible.
  - L-002d REJECTED for now (unknown kept): 15:$F65E between RTS $F65D and $F65F routine; only read is RTS dummy read;
    evidence-policy: an unreferenced return opcode alone lacks sufficient structure; no table/convention constraint.
- Result: 262158/262160 classified; unknown 15:$F65E (128622) and 15:$FFDC (131052).

## Round 3 disassembly (pass-003)
- L-012 VERIFIED/APPLIED: 15:$E2C5 `a2 05 d0 02` = ldx #$05 / bne $E2CB (always taken). $E2CB is the `lda $07E0,x`
  instruction start inside Observed ApplyBankRegisters ($E2C9, id 835); preceding region ends with RTS at $E2C4; region
  end $E2C8 abuts $E2C9 exactly. No word/immediate-pair reference to $E2C4..$E2C8 in PRG (re-checked); no data consumer
  (r002-a idxscan). Map id 834 Data(fallback) -> Code/Static conf 0.85, label ApplyChrBankRegisters (CHR R5..R0 rewrite).
  Reachability: no caller, never fetched; not claimed.
- Sanity sweep (analysis/tools/sweep_r003.py -> analysis/disasm/r003/sweep.txt): all 10 fallback "no direct absolute
  reference" Data regions in banks 10-15 decoded for short clean official-opcode fragments that end on a boundary;
  only id 834 qualified. Others (ids 153, 288, 318, 581, 606, 705, 751, 755, 763) are visibly data (byte-pair tables,
  zero/uniform runs, tile patterns, kil/illegal opcodes) - consistent with r002-a screen.
- L-002b/L-002d: no new evidence; kept unknown (r002-a rejection review reused).
- Result: 262158/262160 classified (unchanged; 4 bytes Data->Code); unknown 15:$F65E (128622), 15:$FFDC (131052).

## Round 4 disassembly (pass-004)
- L-007 VERIFIED/APPLIED (analysis/tools/apply_r004.py, analysis/disasm/r004/verify.txt). Independently recomputed each bank's
  header list ($8006 up to the lowest target): bank 6 13 words ($8006-$801F) + lone $00 at $8020; bank 7 11 words; bank 8 10 words;
  bank 9 97 words. Every word in-bank, distinct heads match r003-a bankheads.txt, sub-regions contiguous from $8006 to the Padding start.
  Consumers re-read in generated/pass-003/game.asm with the bank-select call (X=6, A=bank via $E2D8/$FF6F) before each lda $80xx.
  Corrections: 10:$A1C1/$A304 map bank 8 (title intro/logo scripts), not bank 6; bank 8 $8F43/$9043 begin script-pointer word
  tables for object types <$80 / >=$80 (LoadObjectDefinition; the five-byte definitions come via $A010/$A012 in the $A000 window).
  Bank 9 split only list vs body (finer per-sound split not claimed). Start-point roles only; table ends/formats not claimed.
- L-015 VERIFIED/APPLIED: region 169 -> $B80B (5 records, loop X=4..8), $B81A (8 words, IslandIndex*2), $B82A/$B833/$B83C
  (3 records each, loop X=9..11); $B845 Code. Data/Static.
- Result: 262158/262160 classified (unchanged); unknown 15:$F65E (128622), 15:$FFDC (131052).

## Round 5 disassembly (pass-005)
- L-016 VERIFIED/APPLIED (analysis/tools/apply_r005.py, analysis/disasm/r005/verify.txt). Re-derived independently of r004-a:
  spawn-list chain (format from SetupSpawnListPointers 14:$D8DC: count N + 3 lists of N) ends $8F2E, only gap $8088 ($00);
  $8F2F = 00 01 2F 8F (ScriptYield; ScriptJump $8F2F), target of types $02/$03/$04/$A8/$C5/$C6. Type words $00-$D7 all in the
  script area, $D8 = $0107; lowest target $90F3 (types $05,$1E,$28,$65,$6E,$AC,$AD) bounds HighType table at 88 words. No target
  in $9D57-$9EA8 other than title heads. $9EA9-$9FBD heads = types $C8-$D7,$A7. Command lengths from handlers (12:$A017 table,
  ScriptAdvanceOne..Four; RestoreSaved/DeleteSelf/Jump terminal) decode $9FBE-$9FEA as the four hit-reaction scripts and
  $9FEB-$9FF1 as type $0A's script. Map: 1098 -> $801B-$8F2E, 1101 -> $9043-$90F2, 1103 -> $9E3F-$9EA8; new IdleObjectScript,
  ObjectScriptBodies ($90F3-$9D55), HighTypeObjectScripts, HitReactionScripts, Type0AObjectScript. All Data/Static (bytecode).
- L-003 VERIFIED/APPLIED: banks 0-5 split at header-referenced heads (79 sub-regions; per-bank contiguity asserted to the Padding
  start). Bank-11 words $A02F/$A037/$A03F/$A041 point to $8010/$8018/$8020/$8022 as LoadArea assumes. Screen-map (room) sizes
  stay selector-derived and are not claimed; bank 4 rooms 3/4 and the 12 unreferenced bytes stay inside Bank4ScreenMaps.
  Bank 4 $9D3D-$9F6B = ItemSelectRleNametableImage (DrawRleNametable 10:$B29D reads ($8022) entry 3).
- Result: 262158/262160 classified (unchanged); unknown 15:$F65E (128622), 15:$FFDC (131052). Regions 1108 -> 1192.

## Round 6 disassembly (pass-006): user-authorized residual fallback
- No new evidence and no new analysis. Before the change, analysis.unknown was exactly [[128622,1],[131052,1]] = 15:$F65E and 15:$FFDC.
- Prior ambiguity stands: each is a lone unreferenced $60 byte, and nothing discriminates a stray RTS from a data byte
  (L-002d/L-002b; analysis/handoffs/round-005-redirect.md). Structural proof was not obtained.
- The user explicitly authorized an exception for these two bytes only: generic Data, Manual provenance, confidence 0.1, no label,
  meaning unknown (regions 1193 and 1194). Do not cite these regions as evidence that the bytes are data.
- PRG 15: Data 960 -> 962, unknown 2 -> 0. All other banks and existing regions are unchanged.
- Result: evidence-backed 262158/262160, plus 2 bytes of user-authorized Manual fallback, 0 unknown. Checkpoint pass-006 is
  byte-identical; map sha256 9258a530d354bea6137656383a6f16ef52f54f736b11a70ab701208a202e66e4.
- Records: analysis/tools/apply_fallback_r006.py, analysis/disasm/r006/apply.txt and mapdiff.txt.

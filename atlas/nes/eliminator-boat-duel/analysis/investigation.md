# Investigation ledger

## Round 1 - disassembly pass (checkpoint pass-001)

### Method summary

1. Baseline created (`maps/baseline.json`, `generated/baseline`, verified byte-identical).
2. Hardware/bank model established statically and confirmed by observation:
   - MMC1 control written $1E at reset (`SetMmc1Control` $C1A9): PRG mode 3 (16K at $8000 switchable,
     last 16K bank 7 fixed at $C000), CHR 4K mode. All observed contexts are [2b,2b+1,14,15].
   - PRG bank switching only via `SetPrgBank` $C16B (writes $E000 five times, current bank in $0B) and the
     NMI ($C016-$C028 writes $11 to $E000). The sound driver (16K bank 4) is entered from the NMI.
   - NMI mode dispatcher: $0474 -> $07; `LoadModeHandler` $C06E reads word table $C07D, bank table $C09F;
     `NmiModeDispatch` $C064 does `jmp ($0008)`. Each switchable bank starts with a JMP entry table.
   - Every 16K PRG bank ends with the same 62-byte MMC1 reset stub at $xFBC (jmp $C000), an RTI at
     $xFF9 and vectors (banks 0-6 vectors -> $BFF9/$BFBC/$BFF9; fixed bank -> $C003/$FFBC/$C003).
3. Observed execution: traced (aggregate-only) gameplay segments; coverage contexts exported
   (14474 ROM opcode addresses with bank contexts, 14 RAM addresses $04A3-$04C1). Scenarios: analysis/scenarios.json.
4. Static code closure (local script, because toolkit discovery stops at every JSR on MMC1, see TI-002):
   recursive descent following branches, JMP abs and JSR (target + fall-through), resolving $8000-$BFFF
   only within the same switchable bank and never from fixed-bank code without observed context;
   stops at RTS/RTI/JMP indirect; any invalid opcode, BRK, PRG overrun or instruction-boundary overlap
   rejects the whole root. Roots: reset/NMI vectors, mode-handler table entries, per-bank $8000 JMP tables,
   bank reset stubs, all observed instructions. Result: no root rejected. Seven additional unreferenced
   routines vetted by hand (control flow self-consistent, end in RTS, hardware-register idioms):
   $C54E (nametable clear, PPU off), $C914 (palette upload entry -> $C930), $E96E (PPUMASK write),
   $ED2C (clear $0700-$077F), $C98B (jsr $C717 into observed $C98E), $C0B0 (mode-0 handler RTS),
   bank 6 $82D7 (sprite-0-hit split). Reachability of these remains unknown.
5. Data: every remaining PRG gap was inspected for (a) CPU data reads observed with Read traces in 13
   scenario runs (10018 PRG bytes read outside code), (b) absolute/indexed operand bases from classified
   code, (c) linear-decode invalid/BRK ratio (all multi-byte gaps >= 25%, most 40-98%), (d) uniform fills,
   and (e) code-like runs (decoder scan for legal runs ending RTS/RTI/JMP with valid in-bank targets).
   All flagged code-like runs inside data were examined and are tile-map/table artefacts ("bit $2C2C",
   "and $3D3D,x" from fill bytes) except $CE01 (RAM blit template, see L-007). 64-byte windows with low
   invalid ratios were all uniform tile-fill runs. Gaps were annotated as generic Data (Static provenance;
   evidence string lists observed-read counts, refs and decode statistics). CHR ROM annotated as 32 x 4 KiB
   Image regions (PPU pattern fetches observed from CHR offsets).

### Outcomes

- ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).
- Residual unknown: $94C3-$94C4 (bank 2, `clc; rts`), $9A97 (bank 2, `pla` skipped by `jmp $9A98`),
  $EC37 (fixed, `rts` skipped by `jmp $EC38`) - see L-001.
- Execution coverage is separate: ~15.0 KB of code bytes Observed, ~4.5 KB Static.

### Known limitations / uncertainty

- Generic data blocks are coarse (one region per gap); specific table extents, text and nametable
  boundaries are not claimed (L-002).
- Static-only code reachability is unconfirmed (L-006). Static closure assumes JSR returns normally;
  no PLA-at-entry inline-parameter routines were found among frequently called targets (bank 1 $8231
  starts with PLA but is a stack-discard exit, reached only via observed paths).
- Fixed-bank code views use context [null,null,14,15]; banked views use [2b,2b+1,14,15].

### Lead outcomes this pass

No pre-existing leads (fresh workspace). Produced L-001..L-007 (analysis/leads.json).

## Round 1 - redirect r001-a (input checkpoint pass-001-final, map unchanged)

Evidence dir: analysis/redirect/r001-a/ (tools/, static_audit.txt, script_extent.txt,
static_code_now_observed.txt, cov_s8_ending.json, frames/, snapshots/ending_cutscene.json, s6/s8/s9 logs).

- Missed-code audit (L-012, coordinator concern b): negative by 7 independent checks (control-flow targets,
  fall-through, indirect/jump tables, JSR/hardware-store signatures, RAM-variable island detector with
  positive control 117/0, word-table scan, per-window read/fill/decode survey). No proposal.
- Dummy-read finding (TI-007): Read traces include the 6502 dummy read of the byte after a 1-byte opcode.
  The Data classification of $C1C4-$C1C5 (58 40) and $E058 (60) rested only on such reads -> L-011.
- L-001 re-examined together with L-011 (5 fragments, 7 bytes): see rejection review in
  analysis/handoffs/round-001-redirect.md; candidate proposal P-3 for reviewer decision, not forced.
- L-009: ProgressionScript $CACD (237 B), OppScriptStart $CAC5 (8 B), CourseTimeTable $CA7D (72 B)
  extents proven (script_extent.txt) -> P-1 (byte-neutral split).
- Gameplay: cheat path verified naturally (L-008); two-player mode visited (L-005); ending cutscene $0F and
  championship dialogs reached via CourseNumber=$17 patch (L-003); 308 bytes of Static code regions fetched (L-006).
- L-004 SUPER SLO MO: no reader in any classified code (abs operands + immediate pairs) -> blocked.

## Round 2 - disassembly (input pass-001-final, output checkpoint pass-002)

Tools: scratch-only edit scripts (removed); edits via JSON-RPC map.remove/map.annotate, then map.validate,
map.save, map.export; checkpoint pass-002 verified byte-identical (analysis/pass-002-verification.json).

- L-009 / P-1 (verified, byte-neutral): $CA7D-$CBB9 split into CourseTimeTable $CA7D (72 B; `lda $CA7D,y`
  at $CA6A, `lda $CA7E,y` at $CA70; CourseNumber < $18 bound), OppScriptStart $CAC5 (8 B; `lda $CAC5,x` at
  $C822), ProgressionScript $CACD (237 B; `lda $CACD,x` $C9C3/$C9CE, `lda $CACE,x` $C9E0; parse ends at $CBBA).
  Reader operands re-checked against ROM bytes this pass.
- L-011 (verified, correctness): Data $C1C4-$C1C5 and $E058 removed; their only support was dummy reads (TI-007).
- L-001 / P-3 rejection review (reviewer decision: keep unknown, now blocked):
  - Claim: the 5 fragments (7 bytes) are code (dead instructions inside routine bodies).
  - Decisive evidence: no reference (re-checked: no little-endian pointer to any fragment or fragment-1 from
    classified code; vectors NMI/IRQ $C003, RESET $FFBC); each sits after JMP/RTS and before an observed
    instruction; decodes as clc;rts / pla / cli;rti / rts / rts.
  - What it rules out: a referenced table or a missed dispatch target.
  - Strongest competing interpretation: leftover/filler bytes in the source.
  - Why insufficient: every fragment is (or ends in) an unreferenced return/stack idiom, which evidence-policy
    names as insufficient structure alone; the population argument restates position; the clc;rts carry
    contract is unsupported. No positive discriminator for code or data -> materially ambiguous -> unknown.
  - Revised test that could reopen: a real reader/indexed consumer, a jump/dispatch reaching the bytes, or
    source-level evidence.
- L-006 / P-2 (verified, bookkeeping): from cov_s8_ending.json (S-R1-04, artificial route) 8 fully fetched
  Static regions (125 B) promoted to Observed; 6 partially fetched keep Static with fetch-count notes.
- No new gameplay this pass: the recorded routes (cheat L-008, two-player L-005, ending L-003) were already
  traced by redirect r001-a and no unresolved byte is reachable by execution evidence (absence of fetch proves
  nothing for the fragments), so replay would add no classification evidence.
- Unknown complement (7 bytes): phys 38099-38100 ($94C3-$94C4 bank 2), 39591 ($9A97 bank 2),
  115156-115157 ($C1C4-$C1C5 fixed), 122984 ($E058 fixed), 126023 ($EC37 fixed).

## Round 2 - redirect r002-a (input checkpoint pass-002, map unchanged)

Evidence dir: analysis/redirect/r002-a/ (fragment_review.txt, population.txt, tools/pop.py).

- L-001 reopened (coordinator critique of the round-2 rejection; evidence-policy "newly combined constraints"):
  per-fragment contract check + referenced in-ROM twin of each exact layout + base rates + explicit filler models.
  - Base rates: 581 jmp/rts/rti in code -> successor is a cf target 457x, table/vector/observed entry 36x, data 83x,
    fragments 5x. 50 small Data islands bracketed by code: 44 have absolute consumers, 6 are vector blocks; 0 consumer-less.
  - Filler models: PRG fills are $00 or tile-map values; no alignment at any fragment; no consumer -> none predicts the bytes.
  - CODE (proposal P-4): $9A97 pla (only 1-byte stack-balancing arm before @next; sibling arms start with pla),
    $94C3-$94C4 clc;rts (flag-return pair; referenced twin $DE1B/$DE1D), $EC37 rts (jmp over rts to next label;
    referenced twin 2:$9B6E/$9B71), $E058 rts (rts;rts; 5 referenced twins). Static, reachability unknown.
  - UNKNOWN: $C1C4-$C1C5 cli;rti fails the contract check (rti after JSR-called SetMmc1Control, no IRQ vector,
    cli never used, game IRQ stubs are bare rti, no twin) -> L-013 blocked.
- L-002/L-009 block extents ($D156/$EA1E/$F245/$F5B7), L-004, L-007, L-010 remainder: deferred (labels only; no
  independent extent anchor or consumer found in r001-a; no new fact). Gameplay: no unvisited distinct milestone (S-R2-01).

## Round 3 - disassembly (input pass-002 state, output checkpoint pass-003)

- L-001 / P-4 reviewed per fragment against evidence-policy.md. All 4 were accepted as Code (Static, reachability unknown,
  not Observed, not claimed dead). Region ids 1276-1279.
  - $9A97 pla: the stack-balancing arm; the sibling arms start with pla.
  - $94C3-$94C4 clc;rts: a flag-return pair after sec;rts; referenced twin $DE1B/$DE1D.
  - $EC37 rts: jmp over rts; referenced twin 2:$9B6E/$9B71.
  - $E058 rts: rts;rts with 5 referenced twins. This is the weakest. The BvGravity twin, which lacks the extra rts,
    was judged neutral.
  - The full reasons are in analysis/handoffs/round-003-disassembly.md.
- L-013 $C1C4-$C1C5: not reopened. There is no new vector, pointer, reader or build evidence, so it remains unknown.
- Unknown complement (2 bytes): phys 115156-115157 ($C1C4-$C1C5, fixed bank).

## Round 3 - redirect r003-a (input checkpoint pass-003, map unchanged)

Evidence: analysis/redirect/r003-a/ (review.txt, c1c4_checks.txt, nt_extent.txt, tools/). Static only.
- L-013 $C1C4-$C1C5 (58 40): coordinator's discriminating checks, all negative:
  (1) twins: only 4 MMC1 helpers in PRG (fixed bank, no copies in banks 0-6); reset-stub "MMC1 write -> jmp -> rti" is
      vector-placement-forced and bare rti; 58 40 also appears 3x in tile data.
  (2) readers: no abs,X/Y or (ind) base in $C0C5-$C1C5, no $C1xx pointer constants/words; nametable streams statically
      emulated, the farthest (bank-4 $BD5E raw) ends at $C15D.
  (3) base rate: 0/50 consumer-less in-code data islands; 5 consumer-less code bytes each had contract+twin support.
  -> stays unknown (materially ambiguous); terminal rejection review in analysis/handoffs/round-003-redirect.md.
- L-002/L-009 extents, L-004, L-007, L-010, RAM roles, gameplay (S-R3-01): deferred/exhausted with reasons in the handoff.
- Remaining unknown complement: phys 115156-115157 only. Recommendation: terminal incomplete.

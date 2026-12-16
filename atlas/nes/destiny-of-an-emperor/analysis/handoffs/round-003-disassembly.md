# Round 3 disassembly handoff

**Status: COMPLETE for this pass; ROM classification complete (0 unknown bytes).** Not interrupted.
Commentary/, input/game.nes and the toolkit untouched (commentary must carry its pass-002 baseline to pass-003; the
only map change is six new Data regions 2235-2240, 16 B, no labels).

- Scope: independent review of redirect r002-a proposals (lead L020), global map sanity check, easy-gain check (none left).
- Input checkpoint: pass-002 (map sha256 6644df9b...dd1a; map.load analysis/state.json).
- Output checkpoint: **pass-003** (maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json):
  ok=true, byte_identical=true, map_sha256 3c0aebbebe54743e273015494a7208c2ac00107740e64a5b6549c48f1de6711d.
  analysis/state.json saved = maps/current.json (same sha); map.validate ok; `romatlas map validate` ok. ROM sha256 unchanged.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  Code 35319 (Observed 18478, Static 16841); Data 226841 (Static 220734, Observed 6107); 2240 regions; overlaps 0.
  Per-bank table: analysis/progress.md "Round 3 disassembly".

## Accepted (lead L020; generic Data, Static, no label; comment names the proposal)
| proposal | phys | CPU | bytes | region | basis |
|---|---|---|---|---|---|
| P3-data-1D2D3 | 0x1D2D3 | bank7 $92C3 | 60 | 2235 | after `jmp $926A`; before word table $92C4 |
| P3-data-38A88 | 0x38A88 | bank14 $8A78 | EA | 2236 | after `jmp $9FCC`; $8A79 is the only branch target |
| P3-data-3C1BE | 0x3C1BE-C2 | $C1AE | EA x5 | 2237 | uniform run between RTS $C1AD and referenced $C1B3 |
| P3-data-3E9AF | 0x3E9AF | $E99F | 40 | 2238 | after `jmp $B3DA`; before accepted data $E9A0 |
| P3-data-3FAF0 | 0x3FAF0-F5 | $FAE0 | C1 A0 03 4C 1A C5 | 2239 | stale copy of 0x3FAEA-EF; cannot start code |
| P3-data-3FE1A | 0x3FE1A-B | $FE0A | 60 60 | 2240 | RTS run; successor 0x3FE1D accepted Data |
Verification (analysis/scratch-tools/r003/): ctx.py (each predecessor is unconditional and ends exactly at the range);
re-ran r002-a xref_resid.py/splitxref.py/deadscan.py (0 operand/branch hits; pair/split hits are value uses:
bank13 $ACFC `lda #$FE/sta $6E`, flag tables $D7DA/$D7F3, name tables $A600/$A700); viewscan.py (independent decode of all
16554 instructions at each region's recorded view + prg_banks: 0 hits incl. branches); 0 fetches in coverage.json and
coverage_r002.json. Apply script: apply_l020.py (applied_l020.json). Rejected: none.
Reopening justification for 0x3E9AF (round-2 "lone opcode, ambiguous"): complete bank-aware reference search over a fully
classified code set removes the only competitor's entry path. Meaning/origin unresolved; reachability: none found.

## Residual
None. Unresolved non-classification questions carried over: L012/L019 natural callers (reachability only), L009 labels,
shop/inn/tactics/level-up runtime (SRAM, TK-006). Gameplay not run this round (scenarios.json unchanged).

## Leads / toolkit
L020 ready -> verified (attempt appended). No leads produced. analysis/toolkit-issues.md: no new toolkit issues found
(TK-001..TK-008 unchanged).

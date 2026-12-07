# Round 2 redirect handoff (attempt r002-a)

**Status: READY-FOR-DISASSEMBLY.** Not interrupted. Redirect changed research/lead records only.

- Checkpoint: pass-002 (maps/current.json = analysis/state.json sha256 6644df9b...dd1a; ROM sha256 c341bfb5...937d);
  verified unchanged before/after (analysis/redirect/r002-a/sha_before.txt, sha_after.txt). Commentary/toolkit untouched.
- ROM classification at input: 262144/262160 (16 B unknown, lead L020). Proposed: 16 B Data. Accepted: 0 (pending review).

## Proposals (analysis/redirect/r002-a/proposals.json, lead L020, all Data / Static, no labels)
| id | phys | CPU | bytes | conf | rationale |
|---|---|---|---|---|---|
| P3-data-1D2D3 | 0x1D2D3 | bank7 $92C3 | 60 | 0.8 | after ldx/txs/jmp Prologue_End; before PrologueTextPtrs $92C4 |
| P3-data-38A88 | 0x38A88 | bank14 $8A78 | EA | 0.75 | after jmp Battle_EnemyFreeRound; $8A79 is the bcc target |
| P3-data-3C1BE | 0x3C1BE-0x3C1C2 | $C1AE-$C1B2 | EA x5 | 0.8 | uniform NOP run after Multiply24 RTS |
| P3-data-3E9AF | 0x3E9AF | $E99F | 40 | 0.8 | RTI after jmp $B3DA; no vector/frame can land |
| P3-data-3FAF0 | 0x3FAF0-0x3FAF5 | $FAE0-$FAE5 | C1 A0 03 4C 1A C5 | 0.85 | stale copy of live bytes 0x3FAEA-EF; first byte cannot start code |
| P3-data-3FE1A | 0x3FE1A-0x3FE1B | $FE0A-$FE0B | 60 60 | 0.8 | RTS run; neighbour 0x3FE1D (same byte) already accepted Data |

Shared evidence: unconditional predecessor ends exactly at each range start; no reference of any kind (decoded
operands/branches over 16554 instructions, raw + RTS-1 words, bit7-masked $F8/$F9 call codes, immediate pairs, split lo/hi
tables, vectors); 0 fetches in 10 bounded scenario watches (incl. boss and artificial ending) and all prior coverage; every
lone RTS/NOP that IS classified code is table-referenced or a branch target (deadscan.py). Compact rejection review of the
"unreached code" competitor: analysis/investigation.md, section "Round 2 redirect r002-a".
Recipe: re-run xref_resid.py, splitxref.py, deadscan.py (analysis/redirect/r002-a/, run from that directory) on the
current map; annotate the six ranges; reject any range for which a reference or fetch appears.

## Leads
Updated: L020 blocked -> ready (reopened with new evidence); L012/L019 attempt appended (caller search negative;
reachability UNRESOLVED, classification unaffected). Added: none. L009 unchanged.

## Gameplay (analysis/scenarios.json)
- M-ending-r002a VISITED (artificial PC edit to StartEndingBank7 $E994 from field_start at WaitFrame): epilogue field
  scenes + staff credits; snapshots analysis/redirect/r002-a/snap_ending_f900.json, snap_ending_f1800.json.
- M-prologue-abort-r002a attempted (execution timeout under CPU contention; static flow already decisive).

## Deferred avenues (reasons)
- Shop/inn interior, tactics, level-up: need SRAM progression/party state (TK-006) or door/warp coordinates not yet
  decoded; no internal-RAM route identified. Not needed for classification.
- Text character map screen check: commentary-only value; needs a message using the unconfirmed glyphs.
- L012/L019 natural callers: only remaining method is runtime during specific story events (SRAM state, TK-006).
- Bank-9 $B700-$B9D7 / bank-12 $8A00-$8B14 consumers: already classified data; meaning only (commentary).

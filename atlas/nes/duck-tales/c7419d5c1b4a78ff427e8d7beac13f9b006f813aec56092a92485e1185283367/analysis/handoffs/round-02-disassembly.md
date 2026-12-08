# Handoff: round 2 disassembly

- Status: **pass complete; ROM incomplete** (2 bytes unknown). Input: checkpoint round-01-disassembly + state
  analysis/state.json (restored, classifications preserved) + redirect r01-a leads. Commentary not edited
  (commentary/ must rebase onto the new map; ~74.7 KB of former .incbin gaps are now classified regions).
- Output checkpoint: **round-02-disassembly** (maps/round-02-disassembly.json, generated/round-02-disassembly,
  analysis/round-02-disassembly-verification.json: ok=true, byte_identical=true, map sha256 206d783e...d093).
  State analysis/state.json; export maps/current.json (map validate ok).

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Per bank: banks 0,1,2,4,5,6,7 fully classified; bank 3 16,382/16,384 (unknown $8512-$8513). Table in analysis/progress.md.

## Verification performed (tools analysis/round-02/tools)
- Whole-map decode of classified code (12,825 insns, 0 invalid) -> no control-flow target lands in any proposed data range; no overlaps.
- Independent extent checks: CHR record decode (0 unnamed pages), SoundHeaderTable min target = end, bank-4 layouts
  use screens 0..199 (+$FF), message ptr extent, bank-5 pointer-table chain, bank-6 SpawnPtrTable targets, consumer refs
  per bank-6/7 table, uniform fills.
- Code ranges: exact decode to the next classified instruction; callee-return contracts checked for L-R2-01.
- Runtime (artificial): 7 traced runs (5 boss rooms, ending) — zero instruction fetches outside Code regions.

## Leads
| Lead | Outcome |
| --- | --- |
| L-R1-01 | verified; 13,973 B data (bank 3) |
| L-R1-02 | verified; 37,646 B data (banks 0-2, 4) |
| L-R1-04 | verified; 2,437 B data + 571 B code + uncalled routines (conf 0.8; $E521 0.6 with new SlideDir coherence check) |
| L-R1-05 | verified, narrowed (template id max $77, last record same-shape; bank-5 $B519 zero run generic) |
| L-R1-06 | verified; $C2C8-$C2E5 Static code conf 0.8, reachability unknown |
| L-R2-01 | verified; 305 B code |
| L-R2-02 | verified; 760 B data |
| L-R1-03 | advanced: boss rooms of all 5 lands + ending scene via RAM shortcuts (scenarios S04/S05 visited) |
Produced: none (S08 boss defeat/credits deferred in scenarios.json).

## Unresolved
- Bank 3 $8512-$8513 (`a9 07` after `jmp $8228`, before branch target $8514; value overwritten immediately; no reference).
  Code vs data materially ambiguous; needs a new evidence source (e.g. an entry reference) to resolve. Rejection review:
  decoding legality alone does not prove code; uniform/data pattern absent; no consumer.
- Semantics only (not classification): sound stream format, bank-5 UI tables, map 6 → bank 0 LevelGfxBank oddity.

## Deferred
- S08 boss defeat and full credits (reachability only). Natural-route reachability of statically classified/uncalled code.

## Toolkit
No new toolkit issues found; TK-001/TK-002 unchanged (analysis/toolkit-issues.md). Note: running 4 emulator servers in
parallel caused `execution timeout` on 20-frame steps (host load), not a toolkit bug; use sequential runs/10-frame steps.

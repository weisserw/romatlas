# Round 1 - disassembly handoff

- Scope: fresh workspace; inspect + baseline (verified), serve JSON-RPC session,
  vector/fixed-bank analysis, traced gameplay (boot, intro, title, briefing, stage
  select, all 7 stages via $31 warp, death, pause menu, game-over menu), observed-code
  annotation, bounded static extension, jump-table roots, generic data classification.
- Checkpoint: `pass-001` (maps/pass-001.json, generated/pass-001).
- Verification: analysis/pass-001-verification.json - ok=true, byte_identical=true.
- Result: ROM classification: 96.95% (254160 / 262160 bytes classified; 8000 bytes unknown).
  Per-bank table in analysis/progress.md. Status incomplete.

## Findings

- Darkwing Duck (Capcom 1992), MMC1 with fixed last 16 KiB bank; PRG switch $FF55,
  CHR switch $FF21/$FF3B; NMI $C000, reset stub $FFE0 in every 16 KiB bank.
- RAM: $31 stage index (0-6 valid), $14/$15 new presses, $16/$17 held buttons, $F1 current
  16 KiB PRG bank, $FC/$FD camera X, object tables at $0480-$05xx ($04D0 state, $04E0 type).
- Object dispatchers: bank 12 $8000 (types < $47) and bank 2 $8814 (types $47-$7F),
  plus per-object state jump tables; 25 tables listed in analysis/evidence/round-01/dispatch-tables.json.
- Sound driver: 16 KiB bank 3 (8 KiB banks 6/7), entries $8000/$8003 called from NMI.
- Evidence and method: analysis/investigation.md; tools and raw evidence in
  analysis/evidence/round-01/ (observed-insn.json, code-runs.json, data-regions.json, tools/).
- Saved emulator state: traces/round-01-prompt.snap.json (stage YES/NO prompt; same build).

## Leads

- Produced: L-001 (bosses/clear/ending RAM contract), L-002 (fixed-bank code islands),
  L-003 (bank 4 code candidates), L-004 (bank 8 $9808 object loop), L-005 (sound
  inline dispatch tables), L-006 (bank 2 pre-dispatcher block), L-007 (residual unknown
  in data banks), L-008 (generic-data heuristic review), L-009 (stage tables labels),
  L-010 (static provenance review). Consumed: none (no prior leads).

## Unresolved questions

- Entry evidence for the unknown code islands (L-002..L-005); are they ending/cutscene code?
- Index domains/extents of sound-driver inline tables beyond the first.
- Whether generic-data sub-ranges adjacent to Static code hide short routines (L-008).

## Deferred work

- Boss fights, stage clear, final stage and ending (scenarios S11/S12): need a section/
  checkpoint or cleared-stage RAM contract (L-001).
- Natural game over (S10) and object types >= $47 in live play (bank 2/3 handlers are Static only).
- Labels/commentary for all regions (commentary phase).

## Toolkit

analysis/toolkit-issues.md: TK-001 (confirmed bug, NES emulator.input silently ignores
button/pressed), TK-002 (trace.configure kinds null rejected; suspected aggregate reset),
TK-003 (missing feature: discover stops at every JSR on MMC1; `budget` vs `max_instructions`).
No blocker. Serve process stopped; scratch removed. Disk free ~1.9 GB.

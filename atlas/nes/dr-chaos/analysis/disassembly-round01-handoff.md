# Round 1 disassembly handoff

Incomplete ROM; disassembly phase completed. ROM classification: 75.83% (99399 / 131088 bytes classified; 31689 bytes unknown).

- Verified checkpoint: `maps/round01-final.json`, `generated/round01-final/game.asm`, `analysis/round01-final-verification.json`; internal/current map `analysis/state.json`, `maps/current.json`. Entire ROM rebuild byte-identical; SHA unchanged.
- Exact accounting/per-bank table: `analysis/round01-counts.json`, `analysis/progress.md`; unknown complement `analysis/round01-unknown.json`. All 664 regions carry evidence. Execution: 7153 unique ROM starts / 14071 unique instruction bytes; distinct from classification and natural reachability.
- Structural batches: accepted fetched instructions, fixed-bank direct-flow closure; conservative switch-bank target/branch closure; inline C440=2 bytes and C584=3 bytes; C53A dispatch barrier; iNES header/hardware vectors; bank-ID handshake bytes; complete coherent tile blocks; generic sprite/layout data in physical banks0–3; bounded uniform data slices. Review artifacts: `round01-code-review.json`, `round01-banked-static-review.json`, `round01-data-review.json`, `round01-uniform-review.json`, `round01-classify-rpc.jsonl`.
- Natural milestones: title/menu, corridor combat/jump, first-person room and menu command, pause/password. Artificial: selectors0/3/6/10 distinct layouts and enemies, stage3 worm boss and selector10 final boss. Exact routes/scripts, screenshots, contexts and durable snapshots retained locally. See `analysis/scenarios.json` and `analysis/gameplay.md`.
- Failed/superseded shortcuts: room state alone did not leave menu; partial CE0E redraw omitted PPU disable (replaced by CE77); long boss experiment externally terminated143 (smaller replay completed); final one-hit/laser experiment did not produce lethal collision or ending. Do not retry unchanged.
- Redirect frontier: C53A inline table/selector domains, banked call-return preservation summaries, mixed data/animation/audio table bounds, natural room Go warp route and final hit/death/ending transition. Concrete leads in `analysis/leads.json`; no terminal exhaustion decision.
- Commentary must review all currently classified code/data, preserving inferred versus fetched provenance and effective physical banks. Full game compatibility and whole-ROM completion are not claimed.
- Toolkit: no toolkit issues found; `analysis/toolkit-issues.md`.

ROM classification: 75.83% (99399 / 131088 bytes classified; 31689 bytes unknown).

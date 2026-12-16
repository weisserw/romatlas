# Round 1 disassembly handoff — FINISHED (incomplete ROM)

Scope: fresh workspace; baseline, gameplay exploration, first classification pass.
Game: Dragon Spirit: The New Legend (US NES, MMC3, PRG mode 0, fixed banks 14/15).

## Checkpoint / verification
- Checkpoint `pass-002`: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json
  (ok=true, byte_identical=true). Internal store analysis/state.json; export maps/current.json (validated).
- ROM classification: 91.10% (238821 / 262160 bytes classified; 23339 bytes unknown).
- Per-bank table: analysis/progress.md (Round 1 section).

## Findings
- Architecture, bank-switch routines, dispatch tables: analysis/investigation.md.
- Data banks 0, 2-10, 12 classified whole-bank generic Data (no code evidence; data reads observed). CHR = Image.
- Code: 439 regions, Observed + Static closure (analysis/tools/closure.py, analysis/traces/closure.json).
- RAM: $47/$55 area index (warp works for all 9 areas), $54 blue/gold mode, $51 lives, $81:$80 scroll, $2A/$28 joypad.
- Gameplay notes and sources: analysis/gameplay.md; scenarios: analysis/scenarios.json (S01-S08).

## Unresolved / deferred (leads in analysis/leads.json)
- L001 bank 1 $A952-$BFFF: code + story/credits text and script interpreter data.
- L002 bank 15 gaps (5806 B), L003 bank 11 gaps (6468 B), L004 banks 13/14 gaps (5282 B).
- L006 prove callee return contracts for 59 JSR sites to extend static closure.
- L005 bosses/ending: need HP/invincibility contract; $36 forcing failed (S07); direct scroll patch corrupts map.
- L007 optional semantic refinement of data banks.

## Resume notes
- RPC helper: analysis/tools/rpc.py daemon (socket /tmp/romatlas_7cde.sock); helpers play.py (input uses `buttons` arrays).
- Snapshots (same-build only): analysis/snapshots/{stage1_start,area1_card,area0..area8,gameover,clr0_600}.json.
  Route scripts reference scratch/ paths for these; point them at analysis/snapshots/.
- Toolkit issues: analysis/toolkit-issues.md (TK-001..TK-005; none blocking).

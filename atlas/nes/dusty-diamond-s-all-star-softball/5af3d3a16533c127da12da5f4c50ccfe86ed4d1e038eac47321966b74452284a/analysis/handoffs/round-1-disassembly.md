# Round 1 disassembly handoff (pass-001)

- Scope: one disassembly pass on a fresh workspace; baseline created; pass ended
  normally (not interrupted). Status: incomplete.
- Checkpoint: `pass-001` - maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json: ok=true, byte_identical=true. map.validate ok.
- ROM classification: 98.57% (258411 / 262160 bytes classified; 3749 bytes unknown).

## Findings
- Game: Dusty Diamond's All-Star Softball (NA, Broderbund). MMC1 PRG mode 3: fixed
  PRG banks 14/15 at $C000; FarCall $E2E5 (Y=16K bank, X=2*index) is the only PRG
  switch and restores the caller bank. Every 16K bank: id byte, reset-stub copy,
  $804C dispatcher, $8059 jump table, vectors at its end. $FF00 = fixed jmp API table;
  $EEC5.. = far-call trampolines; $C0C0 = main-state handler table (index $28).
- Code 52,813 B (35,479 Observed, 17,334 Static via own traversal - toolkit MMC1 static
  discovery stops at every JSR, TI-003); 32 indirect-dispatch tables identified.
- Data: header, CHR 128 KiB as Image, bank ids/vectors/jump tables, internal title,
  ~68 KB generic data by an explicit non-code gap rule (see investigation.md).
- Gameplay: boot -> menus -> 5 parks -> draft/lineup -> batting/fielding -> mercy win
  -> score/password sign -> next game; password to Amazons final; Amazons win (patched)
  -> V-formation ending; hidden credits; 2P slow pitch. RAM contract: $AD half-inning,
  $B0 outs, $032F/$033F runs, $28 state, $BB lineup swap toggle, joypads $2E-$31.

## Unresolved questions / deferred work
- 3,749 unknown bytes in 80 ranges, mostly unreached code-like clusters: bank 13
  $B937-$BC65 and $B46C (L-001), bank 5 $BB97 (L-002), fixed $D6BA/$D86A/$DAD0/$D91B/$E957
  (L-003), small gaps (L-004).
- Semantic roles for generic data and static-only code reachability (L-005).
- Unvisited states: loss path, wrong/Amazons-team passwords, camera cheat, games 3-5,
  2P PROFESSIONAL park (L-006).

## Artifacts
- analysis/progress.md (pass record, per-bank table), analysis/investigation.md,
  analysis/leads.json, analysis/scenarios.json, analysis/gameplay.md,
  analysis/toolkit-issues.md (TI-001..TI-004; none blocking).
- Tools: analysis/pass-001-tools/ (bridge/rpc client, scenario drivers, trav.py,
  build.py, annot.py, apply.py). Evidence: traces/pass-001/ (obs_*.json.gz,
  code.json.gz, regions.json.gz, unknown_gaps.json, snapshots/*.snap.json.gz, frames/).
- To resume: python3 run.py serve (via analysis/pass-001-tools/bridge.py), map.load
  analysis/state.json, emulator.start, snapshot.import from traces/pass-001/snapshots
  (gunzip first; same-build snapshots).

# Handoff: round 1 disassembly

Phase complete. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint pass-002 verified byte-identical. State: analysis/state.json. Map: maps/current.json (same content as maps/pass-002.json).
- Game: Goal! Two, NES-GT-USA, Jaleco/Tose, sports (soccer), US release 1992. Sources in analysis/gameplay.md.
- Labels are mostly mechanical (sub_BB_CCCC, dat_BB_CCCC). Commentary should start from the RAM contract and state list in gameplay.md,
  the dispatch tables at 0C:8031, 0C:8108, 0C:81B4, 0A:8012 and 0A:8202, and the descriptor and sound tables in investigation.md.
- Ready leads: R1-L01 to R1-L05. None is needed for byte classification; they cover reachability, semantics and coverage.
- Gameplay: every menu state, match play, restarts, shoot-out, Super Cup group match, password restore, patched final and ending visited.
  Not done: two-player modes, boot-code input, knockout rounds before the final with real bracket data.
- Reusable tools: analysis/evidence-r1/tools (copy to generated/scratch; they expect snapshots and JSON beside them). Snapshots: analysis/evidence-r1/snapshots.
- Toolkit: TK-001 confirmed bug (NES input ignores button/pressed), TK-002 and TK-003 missing features. Use the `buttons` array.

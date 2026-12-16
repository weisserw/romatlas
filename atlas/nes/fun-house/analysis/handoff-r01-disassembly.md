# Round 1 disassembly handoff

ROM classification: 8.53% (11184 / 131088 bytes classified; 119904 bytes unknown).

Incomplete. Saved analysis/state.json and maps/current.json; validated and verified checkpoint r01-final (analysis/r01-final-verification.json), generated/r01-final/game.asm. Input unchanged; no toolkit edits, archive, publication, deletion or cleanup.

Scope: verified baseline once; vector/static connected discovery; startup/attract and corrected ordinary floor1/room1 movement/turn/shoot; uniform FF runs and readable text. Code 7479; data 2498; text 1207. Full per-bank counts and evidence in progress.md and r01/counts.json. Reachability separate: observed fetches marked Observed, static closure Static, no unsupported bytes inferred from missing execution.

Key artifacts: r01/gameplay.snapshot (local, ROM-bearing), room-turn.png, room-turn-ram.json; reproducible corrected.py and roomplay.py. NES inputs require buttons array. Earlier singular-key scripts prove startup/attract only. Snapshot import restores directly; names are not created by import. Gameplay and manual sources summarized in gameplay.md; checklist in scenarios.json.

Lead outcomes: R01-VECTOR verified; R01-L1 ready for redirect research on room-init RAM selector, later rooms and ending; R01-L2 ready for banked data consumers/stream bounds. No prior failed leads retried. Supported data generic where semantics unresolved. No stage patches because selector/init contract still missing; later milestones deferred with precise missing fact, not claimed exhausted. Commentary should label/explain full current source before redirect.

Toolkit report: one confirmed API/documentation validation mismatch NES-001, no blocker (toolkit-issues.md). All live sessions ended. Pass stopped after connected easy startup/gameplay gains; further selector/format research belongs to redirect. This is not a terminal exhaustion recommendation.

Final provenance audit matched contextual fetches independent of optional uploaded:false field; 5709 code bytes Observed, remaining code Static. Final checkpoint r01-final supersedes r01-disassembly with identical classification counts.

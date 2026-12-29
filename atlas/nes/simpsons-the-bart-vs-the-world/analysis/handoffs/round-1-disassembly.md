# Round 1 disassembly handoff

ROM classification: 100.00% (393225 / 393232 bytes classified; 7 bytes unknown).

Checkpoint `pass-004` verified byte identical. Execution coverage (separate from classification): 31320 of 73280 code bytes executed (42.7%); 8320 by controller input alone, the rest only after RAM patches.

Correction: the earlier figure (pass-003, 100.00%, 0 unknown) contained an error. 82 code bytes were filed as data and 7 ambiguous bytes as code; details in investigation.md. The new figure still rounds to 100.00% with 7 bytes unknown.

- Map: maps/current.json = analysis/state.json. Tables: analysis/progress.md. Method and findings: analysis/investigation.md.
- Reached: title, intro, all four world maps, every stage entry, all mini-games, all four boss arenas, both ending openings, game over, credits (analysis/scenarios.json).
- Not reached: boss defeat, natural stage exit, final ending pages, Bartman flight.
- Controller input for this adapter is `emulator.input {port:1,buttons:[...]}`; see toolkit-issues.md NES-001.
- Next: leads L001-L006, L008, L009.

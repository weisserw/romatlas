# Round 1 disassembly handoff

Scope: one disassembly pass from an empty map. Pass complete.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: `pass-001` (maps/pass-001.json, generated/pass-001), verified byte-identical: [report](../pass-001-verification.json)
- State: [state.json](../state.json), [current.json](../../maps/current.json)
- Records: [progress](../progress.md), [investigation](../investigation.md), [scenarios](../scenarios.json), [gameplay](../gameplay.md), [leads](../leads.json), [toolkit issues](../toolkit-issues.md)

## Findings
MMC3 game with E and F fixed, code in 9-D at $A000 and data in 0-8 at $C000. A bytecode interpreter runs 90 object types. Seventeen map sections form the levels. Eight pause-screen codes work from the controller.

## Gameplay
Visited: boot and attract, all six submarine levels and their final arenas, Sabotage, game over, ending and credits. Dock's final gate was destroyed and the level completed.
Not done: defeating the other five final encounters, defusing all bombs, seeing the level-select screen.
Everything past the Dock opening used RAM patches, except the codes.

## Unresolved
Callers of 25 unreferenced routines, the effect of $0565 bits 2 and 5, and the roles of a few generic byte runs (leads L1-L4).

## Deferred to commentary
Descriptive names for 78 `sub_` routines and for the object callbacks.

To rebuild the map: `python3 analysis/tools/build_map.py`, then `put_map.py`. This overwrites state.json and current.json, so do not run it after later hand edits. It needs analysis/scratch/ to exist.

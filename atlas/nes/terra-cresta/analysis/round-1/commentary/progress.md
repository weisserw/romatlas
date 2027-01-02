# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 in progress

Reviewed all instruction sequences against pass-001. Stage notes and routine names are staged in analysis/notes1 with parallel motion routines in analysis/annotate1.py. All 236 regions still need source integration, data and RAM symbols, review records and verification. No structural conflict identified.

## Round 1 · pass-001 readability handoff

The pending notes above describe earlier checkpoints. All 236 scaffold regions now have reviewed source locations and 701 unit records, including continuations across physical boundaries. The 11,814 instructions and all classified data, image and text ranges are covered. No ranges deferred or unknown. This is a source review, with final editorial acceptance pending.

The [buildable listing](source/game.asm) uses [RAM, scratch, register and constant definitions](source/symbols.inc), symbolic direct transfers, named phase words and bank-specific data operands. PRG page names describe 16 KiB latch values. The inventory records effective 8 KiB slots and preserves the original views. Large binary tables and graphics remain local references with layout notes. See [limitations](uncertainties.md) for unconfirmed entries and data meanings. No structural redirect request arose. The analysis scripts and stage notes are a pass-specific working record and should not overwrite later hand edits.

Representative checks in [reading-after.asm](reading-after.asm), with game.asm lines in parentheses

- 3682 (3073) follows TestEnemies through eligibility, positive edge differences, shot and particle paths and recovery-gated ship contact.
- 8367 (7758) and 8788 (8179) follow two multi-enemy formation scripts through spawning, curve pairs, phase commands and distinct FF handling.
- 10068 (9459) follows QueueActorTiles from the page four definition through redraw filtering, row and column conversion, nametable seams and attribute merges. 12255 (11646) shows the paired map row expansion.
- 12550 (11941) and 12840 (12231) distinguish timed area opcodes from nested enemy lists, including pointer advancement, slot wrap and rechecking the same timestamp.
- 14457 (13848), 15289 (14680) and 15475 (14866) connect saved coordinates, sign quadrants, fractional division, path selection, rewind and horizontal stop. 14774 (14165) and 14984 (14375) show the split counters and equipment handoff.
- 16398 (15789) follows both audio envelopes, effect reservations and packed note flags into repeat commands. 17046 (16437) and 17536 (16927) show guard launches, encounter timers and quadrant-dependent motion.

The first source rebuild passed. A later revision temporarily duplicated a pickup name. Renaming the frame handler and separating scratch roles resolved that defect. Corrected a misleading uniform-gap caption before the vectors, stride aliases, score indexing and review paths. [Fresh verification](verification.json) passed byte-identically against SHA-256 561c95700d57d0ca5d5e4fb6b12946d1cec08196d41144dd15c7b4b652442997. Refreshed and inspected the reading copy. No known current-source naming or commentary backlog. Editorial audit remains pending for the coordinator.

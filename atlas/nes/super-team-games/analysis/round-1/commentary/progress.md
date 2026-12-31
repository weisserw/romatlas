# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1. Added the first bank through the two skipped bytes at CPU $9FA1. Data labels need CPU .org when used as operands, confirmed after correcting a physical 117 mismatch. Verification succeeded with source a049d84b. Continuing from $9FA3 with event and partner logic. Review inventory materializes with final line numbers.

## Round 1 handoff • pass-001

Current-source commentary complete across 7,318 instructions, all mapped data and both unresolved intervals. [Review](review.json) retains the 146 physical records and documents 302 units with checked line references. All code uses fixed PRG banks [0,1,2,3]. Selection of CHR sets changes pattern interpretation only. No current-source ranges deferred. Editorial audit remains pending.

Intermediate game.asm hashes a049d84b and 70789e1c rebuilt identically through scroll/audio/racer and course batches. The whole listing passed again after the menu/system pass and after separating unindexed scratch names from indexed task fields. [Final verification](verification.json) confirmed byte identity for game.asm SHA-256 40c35d719bb3948764596ece8454f7420a4e7fb33b62feb197ad060d52946b6d and input 2e307c57beab3af575e9f94ff9cf047f63a796bbdf1f1bb7474717e79f8b10ba. [Reading copy](reading-after.asm) refreshed. Local helper files notes, index.py, parse.py, aliases.py and write.py are historical Round 1 authoring aids only. Preserve source/game.asm directly.

Reading checks in [game.asm](source/game.asm) included the audio event cursor through stacked command dispatch at lines 1287–1420, mat extraction at 1708 and the readiness gate at 7241, floor probe at 2558 and jump reversal and landing from 4545, course lists at 7944 and block lookup at 716 and 8192, bracket seeding and byes at 9396–9460, and run flags, stride and source advancement from 11029. Filled gaps in partner and recovery paths, clarified register aliases and split large data includes at established table starts. Static descriptions do not add execution coverage. See [uncertainties](uncertainties.md) before redirect.

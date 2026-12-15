# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current-source review finished

The frozen map and state both match the live phase-1 files byte for byte (SHA256 00ac3d2f5e595f4ef97f7c8f352c880cce5ebff708019c4c6a0355000c8a7434). Reviewed 1,026 records across [0, 262160), including 748 code fragments, 118 data regions, 92 text spans, 46 fill spans, 16 CHR banks and six unresolved gaps. The [inventory](review.json) has 1,370 unit records including continuations across evidence boundaries. Individual locations are relative to source/. Checked the partition, unit containment and line bounds. No classified ranges deferred. Editorial acceptance stays pending.

[Assembly](source/game.asm) and [reading copy](reading-after.asm) now distinguish the main, game-service and picture windows and give separate names to each upper engine and reset copy. The frame lock, menus, seat setup, fixed-point motion, board lookup, scoring, rankings, effect sequences, pattern transfers and sound interpreter have named fields, control paths and routine notes. Word dispatches now refer directly to their handlers. Examples include RollBackTurn at line 5329, ScoreHalfIt at 5594, ReadBoardCell at 8439, LoadInstrument at 17637 and WriteMmcSerial at 21614. Local preparation helpers and handwritten notes are specific to this baseline. Do not rerun write.py over a later revision.

[Verification](verification.json) rebuilt all 262,160 bytes exactly with ROM SHA256 2675fa20e79a6ab27fcce4bb50757a133af88563ac426f18b1089b63ba859631 and game.asm SHA256 0f5c9e87cc33e4affc733fd13cbc57be675e2e3e5c9b64ab113bbf1faf143cda. Refreshed the reading copy after verification. Input and maps unchanged. No new runtime experiments or reachability claims. No toolkit issues found, see [report](../analysis/toolkit-issues.md). Free space 24 GiB and analysis scratch 188 KiB at start and handoff.

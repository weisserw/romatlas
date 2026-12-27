# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001, current source reviewed

The frozen map and before/ source were prepared once. [Assembly](source/game.asm) and [symbols](source/symbols.inc) cover the header, all sixteen physical PRG banks and all four unexplained spans. The [inventory](review.json) has 1,441 reviewed regions and 1,647 unit records, split at scaffold boundaries. All 32,211 classified code bytes have unit coverage. Data includes 279 explicit inline words, decoded return tables, graphics sources, stream and layout fields, uniform runs and notes on uncertain payload boundaries.

The sound engine now distinguishes phrase and sequence cursors. The player and rainbow tasks describe the paired sprites, contact curve, collapse and jump timing. The encounter and actor banks explain directional error accumulation, shot ownership, collision markers and both forms of the last boss. Resident routines cover queue rollback, stack switching, score, title, transitions, map expansion and dialogue. The 809 named routines and major blocks have 1,369 additional branch targets. No unsymbolized direct instruction address operands remained in the checked listing. Numeric counts and uncertain immediate values remain where appropriate.

[Verification](verification.json) passed after the complete edit and again after the RAM and subtable refinements. Final result byte-identical, SHA-256 f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce. [Reading copy](reading-after.asm) refreshed. [Uncertainties and redirect questions](uncertainties.md) retain all 11 unknown bytes. No pending current-source ranges. Editorial audit remains pending for final acceptance. Local first-round editing aids in analysis/editor describe this baseline only. Future rounds must preserve and reconcile edits against their own baseline.

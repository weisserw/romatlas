# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary complete for pass-001

The frozen map and state both match 4371d76e20eed9a7e78d1ff8073f7419fb053f3566d6f4ebff3de75a751b7480. First review covered 933 code regions (8,432 instructions, 18,193 bytes), 52 classified data and image regions (159,285 bytes) and 235 unknown spans (84,682 bytes) in [source](source/game.asm). [Inventory](review.json) covers all 1,220 entries, with 576 named code units split into 1,101 physical records and 45 named data structures. Seven uniform runs have boundary comments only. The [local check](check.py) validated coverage and source links. No deferred readability ranges. Editorial audit remains pending.

The fixed pair documents strip buffering, sprite clipping, serial mapper writes, CHR uploads, actor dispatch and inventory. Switchable pages cover scene-specific handlers, player motion, effects and music. Names describe observed use or static interpretation. Distinct RAM aliases reflect shared scratch areas. Indexed bases show where code reads without claiming complete table extents. Exact scene meanings, some motion flags, packed bank layouts and mixed CHR payload boundaries remain uncertain. See [redirect questions](uncertainties.md), [map evidence](../analysis/investigation.md) and [residual ranges](../analysis/r1/unknown.txt).

[Fresh verification](verification.json) rebuilt the edited assembly and matched all 262,160 bytes. The [reading copy](reading-after.asm) was refreshed. The round-specific composition helpers and notes are historical records. Do not rerun them over edited source or a changed baseline.

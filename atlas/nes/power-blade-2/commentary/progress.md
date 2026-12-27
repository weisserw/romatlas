# Commentary progress

The verified pass-003 baseline replaces pass-002. Both earlier reviews are preserved under analysis.

## Pass-003 commentary handoff

Preserved the complete [prior commentary](../analysis/round-2/commentary/progress.md). Matched all 2,230 earlier map records including views and evidence, verified the prior edited source digest and compared both generated listings. Only the Manual Data headers and spacing changed. Both frozen inputs match current state and map. Carried forward the reviewed source and inventory by identical physical ranges.

[SpawnAboveByFacing](source/game.asm#L22639) explains the signed offsets and direction used by the spawn helper. Clarified the [player tail jump](source/game.asm#L34524). The two $60 bytes at physical 92894 and 126959 have individual review records and boundary comments. Both remain possible RTS or non-code under the user-authorized Manual Data exception. [Uncertainties](uncertainties.md) include tentative record widths and field meanings.

The [inventory check](../analysis/checkreview2.py) found 2,232 reviewed regions and 4,180 unit segments covering 262,160 bytes with in-range links. Coverage includes 23,333 instructions (51,724 bytes), 79,295 Data bytes, 53 Padding, 16 Text and 131,072 Image bytes. No classified source deferred. Fresh [verification](verification.json) passed byte-identically and [reading copy](reading-after.asm) was refreshed. Editorial audit remains pending. Disk free 21 GiB, scratch 196 KiB.

## Final acceptance

The [editorial review](editorial-audit.md) and [strict audit](audit.json) passed. The fresh rebuild matches the input byte for byte. No review entries remain pending.

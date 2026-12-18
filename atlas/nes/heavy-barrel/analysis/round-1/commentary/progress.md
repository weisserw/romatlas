# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 commentary complete

The [maintained source](source/game.asm), [symbol include](source/symbols.inc) and [reading copy](reading-after.asm) now cover all physical banks and the header. The [inventory](review.json) contains 1,081 reviewed regions, 783 distinct routine, service and data units represented by 1,418 intersections with the original physical scaffold. Each code intersection retains its execution view. All 18,832 decoded instructions and 39,117 code bytes are covered. No pending readability ranges.

Reviewed the mapper gateways, all 4,018 resolved direct control transfers, RAM and register references, action and spawn records, player and short-object layouts, sound stream commands, HUD updates, stage event and motion dispatch, scrolling and interrupt cooperation, and the CHR groups. The audit revision replaced ambiguous pointer-derived branch predicates and numeric variants with destinations and effects. The stack slots used for suspended object code now have separate aliases from their ordinary motion roles. Examples include [spawn groups](source/game.asm#L2584), [audio priority](source/game.asm#L5350), [the final encounter](source/game.asm#L9484), [scheduled object work](source/game.asm#L13519), [scanline dispatch](source/game.asm#L20612) and [frame timing](source/game.asm#L22390).

The [final editorial audit for this source](audit.json) passed and refreshed the reading copy. The [fresh verification](verification.json) reports a byte-identical rebuild, SHA-256 95fff1464595e45dd36db814ace2d1d79905749db7d653fbfc7d8fed0109f869. Frozen map and state both match 88e95bed8f87f8323ab03c13853df8c70b6be4768bf089c29bf0cddfacd21cc6. No toolkit issues found. See [toolkit report](../analysis/toolkit-issues.md).

[Uncertainties and structural handoff](uncertainties.md) identify one code-versus-data conflict, C1-motion-loop. This audit verifies the listing against pass-001 and does not settle that conflict. Preserve this commentary before preparing a changed baseline. The [local editorial materials](../analysis/editorial/) index explanations by bank and CPU address. They assume the pass-001 scaffold. In a correction confined to the motion loop, carry unaffected source and inventory by physical identity. Replace the word's Base constant with the corrected label, convert the nine-byte incbin to the three instructions, revise its summary, update affected line references and run a fresh audit. No other unresolved structural leads from commentary.

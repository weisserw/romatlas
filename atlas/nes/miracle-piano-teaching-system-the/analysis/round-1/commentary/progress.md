# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## C1 · current source reviewed

Prepared once from pass-001 and kept the frozen baseline. Reviewed all 594 entries, including 452 code regions, 140 data/text regions and both unknown bytes. [Inventory](review.json) has 992 unit slices, 700 distinct unit names. In unit metadata bank means the 16 KiB PRG selector. Code views retain the physical 8 KiB slots. No deferred classified ranges. Final editorial audit remains pending.

[Source](source/game.asm) names the interrupt and bank interfaces, RAM and record fields, message and score decoders, lesson flow, activities, evaluation and feedback. Examples include [DispatchRule](source/game.asm#L2614), [IndexScoreEvents](source/game.asm#L4038) and [CollectPlayedNotes](source/game.asm#L7840). An initial link failed on relocatable data references. Giving those labels their CPU origins resolved it. Fresh [verification](verification.json) matched all 327696 bytes, ROM ec8a0950, source 71de7b29. Refreshed [reading copy](reading-after.asm). See [limitations](uncertainties.md) and [redirect handoff](../analysis/c1/handoff.md).

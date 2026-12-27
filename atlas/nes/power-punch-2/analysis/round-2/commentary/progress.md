# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · Pass 001 readability complete

Reviewed all 258 physical entries including the two unknown intervals. [Inventory](review.json) records 623 units, including 494 named routine and shared control-flow units. All 10,634 instructions in 22,375 code bytes were checked across the campaign, training, arena, interrupt, replay, actor and sound paths. The data review covers 370,853 bytes including the header and 32 CHR pages. Source comments preserve the remaining uncertainty in mixed resource banks and both [unknown gaps](uncertainties.md). No classified range deferred.

[Buildable assembly](source/game.asm) uses [symbols](source/symbols.inc) for RAM aliases, hardware, ROM tables and constants. Examples include [saved-run validation](source/game.asm#L2335), [the nested grid IRQ](source/game.asm#L5597), [sound scheduling](source/game.asm#L4541), [transfer planning](source/game.asm#L9412) and [actor rules](source/game.asm#L13603). Banked calls resolve using the R7 selector, with R6 reads distinguished from mapper writes. Remaining literal immediates include coordinates, arithmetic values, timing and masks. Table labels within binary blocks describe mapped addresses without asserting every internal boundary.

The initial rebuild detected a script table bias error at file offset 127118. Corrected both operands to index from four bytes before the table because commands start at two. [Fresh verification](verification.json) passed byte-identically with the workspace SHA-256. The [reading copy](reading-after.asm) is current. The final editorial audit remains pending. Review applies to the frozen pass-001 baseline only. Preserve these records on map changes.

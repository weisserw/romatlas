# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 · pass-002 current source reviewed

The map and state changed from pass-001b. Preserved the [entire prior commentary](../analysis/round-1/commentary/) before fresh preparation. The [migration and checks](../analysis/commentary-2.py) compared both frozen inputs, checked the instruction delta and recovered reviewed units by physical address. The assembler listing checked every origin, binary inclusion and review location. The [inventory](review.json) covers [0,65552) with 387 reviewed regions, 680 units and 811 fragments. No deferred ranges. The [source](source/game.asm) has 1,469 labels and 472 definitions. Naming check clear.

- [MenuAttributeStrip](source/game.asm#L10699) follows the sprite palette. [StageErnieAttributes](source/game.asm#L15706) subtracts the first slot because the copy indexes both operands. [PoseLayouts](source/game.asm#L13438) now uses seven named records within the sixteen counted layouts.
- [BeginFigureUpload](source/game.asm#L11530) initializes the cell index once. [MeasureGroup](source/game.asm#L12512) retests the marker and draws modulo one. [SkippedTitleTest](source/game.asm#L16130) reads MainChoice but has no known entry.
- [Screen commands](source/game.asm#L13694) and [CHR lists and grids](source/game.asm#L16516) retain physical page context. [Uncertainties](uncertainties.md) distinguish selector limits from natural play.

Both integrated and final verification passed. [Final verify](verification.json) rebuilt byte-identically to 5d2c0a69e65f1e9c6984025407f5a7198cbf5e1774d2f3a87883327520a91793. Source SHA256 504c49796778319d379ea2a543f41e45ebf86717862be53cf56d051a4ea6e9e2. [Reading copy](reading-after.asm) refreshed. Classification remains 65,552 of 65,552. No new execution claims. Final editorial audit reserved for acceptance after redirect. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.

## Round 2 · pass-002 final editorial acceptance

[Audit](audit.json) passed. The [fresh rebuild](verification.json) matches the original byte for byte. Source SHA256 9fd317d864ba47a6e6a6ae59a057eeb747c1e174b3b38eadc5b927fdd3489716. The [reading copy](reading-after.asm) matches the assembly inside its generated markers. Map and state match the frozen baseline. Classification remains 65,552 bytes with zero unknown. No new execution evidence.

[Review](review.json) retained all 387 regions and 680 distinct units across 811 fragments. Rechecked every location and extent against the assembler listing. All 1,469 labels and 479 definitions checked for address suffixes. Numbers refer to poses or CHR pages. Named the lane and composite picker masks, bounds and vector offsets. Consolidated pattern format notes. The [redirect check](../analysis/redirect/r2-selector/check.txt) reproduced exactly. Updated [lane domains](source/game.asm#L4976), [signed prefix loop](source/game.asm#L11630), [selector aliases](source/game.asm#L10726) and [projected buffer wrap](source/game.asm#L11663). [Remaining questions](uncertainties.md) include natural reachability and the generator caller. No deferred ranges, structural leads or toolkit issues.

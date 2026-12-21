# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 · pass-002 complete

Both comparison files changed. Preserved the [entire prior pass](../analysis/round-1/commentary/) before preparation. [Carried forward](../analysis/c2/carry.py) sound review and prose by physical range, checking unchanged evidence and local payload equality. [Inventory checks](../analysis/c2/check.py) covered all 981 regions and 1,297 unit records including split routines and alternate loads. Source locations fall inside current region boundaries. No deferred readability ranges or direct numeric memory operands remain. Final editorial acceptance is pending.

[Stage grids](source/game.asm#L635) now distinguish 28 camera-bounded maps and three uncertain extensions. Six packed rectangles include the [low-window card source](source/game.asm#L6666). The [quarter-square multiply](source/game.asm#L19122) uses named plane addresses. Updated preset and clock counts, separated [four demo windows](source/game.asm#L20343) from uniform spans, and revised [burst accounting](source/game.asm#L12057), [left column return](source/game.asm#L17022) and [score suffix](source/game.asm#L20199) with the [new evidence](../analysis/d2/review.md). No new runtime observations.

[Verification](verification.json) passed after edits and at handoff, byte-identical ROM SHA-256 82a9aaa2d9b390bfb9961f5f97d4ff9c370a480f846b637d5412ed36bbac0631. Refreshed [reading copy](reading-after.asm). Classification remains 262155 of 262160 bytes. See [five unresolved bytes and redirect questions](uncertainties.md).

## Pass-002 final editorial acceptance

Reused the prior coverage review and checked all region and unit locations, direct memory operands and numeric names. Revisited the [redirect findings](uncertainties.md#final-disposition), new pass-002 structures and split audio summaries. Clarified the [two noise paths](source/game.asm#L3502), envelope controls, pitch timers and [portal reads into contact code](source/game.asm#L7720). Source line numbers remain stable. No editorial work deferred.

Final commentary.py audit passed for 981 regions and 1,297 units. The [fresh verification](verification.json) rebuilt byte-identically with the original hash above and refreshed the [reading copy](reading-after.asm). Source SHA-256 93327918afe5da3128a6486aac89bd7bb0a4e1a21f580379dd36400600a325ef. Classification remains incomplete with five unknown bytes.

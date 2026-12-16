# Final editorial review · round 1

The [source](source/game.asm) preserves pass-001 and uses the fixed upper NROM view with PRG slots 0, 1, 0, 1. The [review inventory](review.json) covers 58 physical regions and 348 units. I retained the prior review and checked the affected routines, related tables and unresolved data against the [redirect evidence](../analysis/redirect/r1-ladder/handoff.md).

- StepUp and ClimbDown now distinguish the confirmed destination read and store. CollectGold changes the terrain layer only. CheckContact explains the independent coordinate test.
- ReadDemoRun and DemoInputs distinguish remaining uses from the next pointer. The 46 pairs encode 1,073 action reads. The final ascent depends on uninterrupted movement. No end marker was added.
- BeginBoard and UseDifficulty distinguish the capped eight-bit schedule sum from the unchecked lap lookup. GuardMasks and RoundParameters describe both table bounds and the possible cross-table read.
- EditorRowPointers and BeginTransfer distinguish the 13 editable rows from the full 632-byte payload. The pulse loops now name the values driven on the port. Electrical polarity and hardware compatibility remain open.
- GuardDispatch preserves all five indexed RTS targets. The unused-looking brick helpers, NOP block and two spare data ranges retain their [documented limits](uncertainties.md). No new structural claim was needed.

I checked every unit's text against its recorded summary, refreshed all source locations, and verified contiguous coverage from header to CHR end. The [transfer check](../analysis/redirect/r1-ladder/audit.txt) resolves 1,300 direct edges to 658 destinations. The final operand scan found no raw numeric transfer or memory addresses. No pending naming, explanation or review gaps remain. The [audit result](audit.json) records the rebuild and [reading copy](reading-after.asm) refresh.

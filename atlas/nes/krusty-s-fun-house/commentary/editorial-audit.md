# Pass 004 editorial acceptance

Compared the assembly and review inventory with the [previous audit](../analysis/round-3/commentary/editorial-audit.md). All 1,518 unit records match, including 569 continuations. The only assembly changes are four adjacent comment pairs. No label, operand, instruction or data extent changed. Retained the prior review of routine purposes, mechanisms, fields and constants. A fresh suffix scan found that AdvanceColumnSource10 through AdvanceColumnSource14 identify successive unrolled transfers. No address-derived names found.

Checked the changed [source](source/game.asm) against the [branch comparisons](../analysis/redirect/r3/handoff.md) and the four changed region summaries. At line 6464 both patrol branches use the earlier return. At 10354 StopAtWall installs PollIdle and jumps to EnterIdle without a timer branch. At 14367 the mode branch reaches EnterDoor beyond the byte while ExitDoorScene jumps away. At 22472 ShowLeftBackground transfers to WaitFrame after updating maskShadow. None of these paths establishes a role for the intervening $60. Each note preserves both possibilities, a spare return or a separator.

All 1,377 regions reviewed. The [four Manual Data exceptions](uncertainties.md) remain at zero confidence. No pending readability work or new reachability claim.

The [strict audit](audit.json) passed. The fresh [rebuild](verification.json) matched all 393,232 bytes and the refreshed [reading copy](reading-after.asm) contains all four revised notes.

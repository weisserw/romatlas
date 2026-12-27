# Pass-003 final editorial acceptance

The [review](review.json) covers all 262,160 bytes. The union of the reviewed units in each region matches its exact physical extent. Compared with the [pass-002 review](../analysis/round-2/commentary/editorial-audit.md), 853 regions retain their 1,141 units unchanged. The nine new units cover the ten user-authorized Manual Data bytes. Both frozen references match the current map and state at 1700bb09.

The [listing](source/game.asm) differs from the accepted pass-002 source only in the nine boundary notes. Checked all 2,635 definitions for address-like names and suffixes. Digits occur only in sample bank names and SetMmc3Register. All 1,293 conditional branches resolve to 1,154 named destinations. Found no direct numeric memory or jump operands.

Checked the mechanism across LoadCastleBounds and FinishCastleBounds. The loader stacks width, height and horizontal inset, then selects the side for the vertical inset store. Under [14,13,7,15] the observed STA $05A4,X starts in PRG14 at $9FFF and reads its operands in PRG13 at $A000–$A001. The continuation at $A002 restores the three saved values in reverse order. Both notes preserve the instruction despite the [NES-1 limitation](../analysis/toolkit-issues.md).

Checked the seven other notes against their neighboring exits, transfers, damage table and counted sprite list. Each leaves open both a return and a separator. [Uncertainties](uncertainties.md) distinguish manual coverage from evidence of data use. No editorial gaps remain.

The [official audit](audit.json) passed for 862 reviewed regions and 1,150 reviewed units. The [fresh rebuild](verification.json) matches the input byte for byte. The [refreshed reading copy](reading-after.asm) adds only the standard wrapper to the listing.

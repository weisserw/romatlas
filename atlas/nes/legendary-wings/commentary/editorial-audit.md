# Pass-003 editorial acceptance

The [prior review](../analysis/round-2/commentary/editorial-audit.md) still applies to the 785 unchanged map regions. Compared both inventories and both assembly versions. The former gap now has its own Data review for region 787. All 749 distinct names in 1,120 unit records resolve to source labels. No new aliases, instructions or fields were introduced.

At [WaitChoice](source/game.asm#L5585), control returns to polling. The Start branch at [PollChoice](source/game.asm#L5553) reaches [ConfirmChoice](source/game.asm#L5596) past the intervening byte. The two changed comment lines identify the Manual exception and preserve both readings of $60. Neither a procedure label nor a specific data name is justified. The [uncertainties](uncertainties.md) record the limits of this interpretation. No outstanding editorial work remains.

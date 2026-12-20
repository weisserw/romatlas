# Pass-004 uncertainties

The [placement review](../analysis/redirect/r3-placement/report.md) and [entry comparison](../analysis/redirect/r2-returns/report.md) found no independent caller or recurring data field for the isolated $60 bytes at [$5D89](source/game.asm#L8667), [$1C1FD](source/game.asm#L10816), [$1FB9C](source/game.asm#L20456) and [$20008](source/game.asm#L21265). All four are user-authorized Manual Data fallbacks with confidence zero. Meaning and reachability remain unknown. Reopen if a distinct caller, exit contract or record layout emerges. The adjacent [$A8](source/game.asm#L21268) retains its separate static classification and unknown purpose.

[Prior limitations](../analysis/round-2/commentary/uncertainties.md) remain for artificial audio overrides, the two literal [turn switch calls](source/game.asm#L15870) into bank 2 operands and game-specific resource meanings.

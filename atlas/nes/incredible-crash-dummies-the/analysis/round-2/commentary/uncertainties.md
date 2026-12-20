# Round 2 uncertainties

[Round 1 redirect findings](../analysis/redirect/r1-inline/report.md) resolve the inline argument and the four audio prefixes. [Noise effect override](source/game.asm#L2938) reaches a mapper write and a call in an artificial run. No normal selection, valid target bank or return is established. [AlternateTurnSwitch](source/game.asm#L15870) has two numeric calls because both targets fall inside bank 2 operands and no alternative mapping establishes a matching pair.

For redirect, compare terminal placement at [$5D89](source/game.asm#L8667), [$1C1FD](source/game.asm#L10816), [$1FB9C](source/game.asm#L20456) and [$20008](source/game.asm#L21265) against independently identified epilogues with similar control flow. Does any matched structure distinguish a redundant return from leftover bytes? Check $20009 separately. The vector boundary alone cannot explain this byte. Existing direct and biased reference checks are in the linked report.

[Previous limitations](../analysis/round-1/commentary/uncertainties.md) on scene identities, actor effects, stage sublists, event lengths and individual CHR uses still apply. No new runtime claim.

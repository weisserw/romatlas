# Commentary uncertainties

The user authorized generic Manual Data at [0x1EFC6,0x1EFC7), fixed PRG 15 $EFB6. [ScrollWorld](source/game.asm#L11131) indexes two sixteen-byte schedules. [DrawEquation](source/game.asm#L7964) calls QueueMetatile six times at $EFB7. The [intervening byte](source/game.asm#L11304) could be a literal or a standalone RTS. The [previous review](../analysis/redirect/r1/review.md) covers alternate targets, stack paths and hook comparisons. No new evidence of use or entry.

* InterruptRequest has an alternate tail ChainRamInterrupt. Mirrored RAM reads and a RAM jump give no ROM origin for the destination. The observed input routes do not establish that entry.
* RunCommand admits an index with no independent complete dispatch word. Keep the eighteen-entry boundary. The exact speech scripts, asset identities, abbreviated audio controls, internal archive seams and uses of alternate helpers remain partly unknown. Object names describe mechanics, with presentation inferred from [local gameplay observations](../analysis/gameplay.md).

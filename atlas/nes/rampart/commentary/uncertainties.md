# Pass-003 uncertainties

The nine Manual Data ranges have zero confidence as data. This exception closes the inventory while leaving their interpretation unchanged. See the [physical complement](../analysis/pass3/results.txt) and [prior checks](../analysis/redirect/r2/ledger.md).

* C1-split. LoadCastleBounds ends with an observed STA CastleInsetY,X ($05A4,X) at $9FFF under [14,13,7,15]. PRG14 supplies the opcode and PRG13 the two operand bytes. [NES-1](../analysis/toolkit-issues.md) prevents representing these two file ranges as one instruction. Execution continues at FinishCastleBounds.
* C1-returns. Seven isolated $60 bytes could serve as return instructions or separators. Comparisons of neighboring exits, transfers and sprite list lengths left these roles unresolved. The [source](source/game.asm) explains each boundary.

The [earlier uncertainties](../analysis/round-1/commentary/uncertainties.md) about overlapping planes, extra territory index, pause counters, alternate paths and stream boundaries still apply. The [ending screens](../analysis/redirect/r1/ledger.md) were sampled via a simulated call. The sinking route to the second story remains a static interpretation. No new callers are established for skipped jumps or the queue return. A direct BRK return would skip the first pull, leaving interrupt behavior uncertain.

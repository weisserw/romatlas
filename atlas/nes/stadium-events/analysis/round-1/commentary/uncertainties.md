# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

Three raw spans remain as in [pass-001](../analysis/investigation.md).
File offsets include the header and the fixed CPU mapping uses PRG banks
[0, 1, 2, 3]. Suggested redirect checks follow.

* $14B9 at CPU $94A9, [venue exit](source/game.asm#L3298).
  Search biased or split addresses for an independent entry after the
  normal shared return. The known three branches land one byte earlier.
* $327D–327F at CPU $B26D, [first player update](source/game.asm#L7680).
  Compare the second helper's common carry-clear tail and the caller at
  $B9C4. The first helper needs carry set when wrapping the jump roster.
  A possible store before the carry-clear path needs its own entry contract.
* $3513–3516 at CPU $B503, [name publishing](source/game.asm#L8066).
  Treat the apparent first return separately from the following three
  bytes. Compare the saved-X stack shape and transfer-ready writes on
  the two adjacent name paths before inferring a second exit.

The alternate hurdle thresholds at [HurdleVariant](source/game.asm#L7293)
are a parallel sequence with no established consumer. Both searches select
the other list. Labels describe mat contact groups and measured changes,
without a confirmed physical mat layout. The score arithmetic and pitch
logic are static interpretations. Art identities, unused pose slots,
individual sound titles and the exact subdivision of every display script
remain open. An entry or continuation name alone does not assert live use.

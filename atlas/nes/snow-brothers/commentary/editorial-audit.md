# Final editorial review of pass-002

The [inventory](review.json) covers all 262,160 bytes in 751 regions and 1,497 fragments of 1,189 units. The checkpoint, current map, internal state and frozen commentary inputs agree. The [prior review](../analysis/round-1/commentary/editorial-audit.md) carries forward for the unchanged assembly. Only the two one-byte boundaries below changed in the listing.

- [ByteBeforeEntryFlags](source/game.asm#L9651) lies after the indirect jump in JumpByKind. SelectEnemyBehavior and CheckSnowState use the actor kind to index the two 43-byte rows that follow the byte. Neither dispatch table selects this byte.
- [ByteBeforePartnerPush](source/game.asm#L20343) is separate from both neighbors. CheckSideContact returns the comparison carry on either branch outcome. PushPartnerRight starts at the next byte and uses the sign of the saved horizontal difference to choose a direction.

Both names identify placement. The [Manual Data exception](uncertainties.md) resolves inventory coverage only. Either byte could still be an isolated return. Neither has an execution view.

Checked all 2,666 label and assignment names for address-derived text including suffixes. Numbers identify mirrors, pattern selectors, product bits or CHR banks. The [consistency check](../analysis/r2/check-commentary.py) verified physical ranges, source locations, instruction alignment and symbolic address operands. No outstanding editorial gaps or changes to prior names or mechanisms. See the [audit](audit.json), [verification](verification.json) and [reading copy](reading-after.asm).

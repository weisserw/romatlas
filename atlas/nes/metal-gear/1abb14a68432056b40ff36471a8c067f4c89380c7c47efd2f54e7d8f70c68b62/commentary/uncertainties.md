# Commentary uncertainties

## Two manual data entries

The [user-directed exception](../analysis/manual-fallback.md) covers only [$1C438 at $C428](source/game.asm#L11741) and [$1F5A1 at $F591](source/game.asm#L20093), in fixed PRG banks 14 and 15 respectively. The switchable banks are unspecified. Both bytes are $60. The jumps to ResumeRoomPlay and SelectRoomMusic skip them without pushing a continuation. The [prior review](../analysis/redirect/r01-fixed-tails/review.md) found independent targets for nine comparable returns, but no dispatch, stack producer, indexed reader or lower alias supporting either byte. Both map entries are generic Manual Data with zero confidence. Their use and reachability remain unknown. R1-C428 and R1-F591 remain blocked unless an independent entry, data span or layout contract distinguishes the alternatives.

## Other retained limitations

* The alternate entries [at $D97C](source/game.asm#L14629) and [at $DC54](source/game.asm#L15222) have mechanical stack and slot contracts. Ordinary invocation remains unconfirmed. The latter should be considered alongside the page-zero patrol paths, with X indexing an actor.
* The page-one room directory supplies page-six door pointers. The control fields and stride follow the facing and access tests. A full map of destinations and player-facing names has not been reconstructed. The room graphics directories, sprite groups, audio envelopes, and inventory bit fields are named by consumers. Some animation identities, resource assignments, unreferenced sprite pieces and cartridge trailer fields remain uncertain. Generic blocks retain byte boundaries established by the phase-one format and reference checks.

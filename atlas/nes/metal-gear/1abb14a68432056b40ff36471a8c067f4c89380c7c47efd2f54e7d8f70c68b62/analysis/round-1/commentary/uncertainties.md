# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · questions for redirect

* [Physical $1C438](source/game.asm#L11744) is a single $60 between the jump at fixed $C425 and the entry at $C429. [Physical $1F5A1](source/game.asm#L20096) is another between the jump at $F58E and the entry at $F592. Both use fixed physical banks 14 and 15. In each case the jump skips the byte, and the known entry list supplies no target there. Compare the two exits to other unconditional tails with independently referenced return sites. Check indirect dispatch words and return-address producers for an actual route to either byte, or data consumers with a bounded index reaching exactly it. If comparison only confirms the same neighboring opcodes, unused data, alignment and a redundant return remain viable. No change to classification is proposed from those bytes alone.
* The alternate entries [at $D97C](source/game.asm#L14629) and [at $DC54](source/game.asm#L15222) have mechanical stack and slot contracts. Ordinary invocation remains unconfirmed. The latter should be considered alongside the page-zero patrol paths, with X indexing an actor.
* The page-one room directory supplies page-six door pointers. The control fields and stride follow the facing and access tests. A full map of destinations and player-facing names has not been reconstructed. The room graphics directories, sprite groups, audio envelopes, and inventory bit fields are named by consumers. Some animation identities, resource assignments, unreferenced sprite pieces and cartridge trailer fields remain uncertain. Generic blocks retain byte boundaries established by the phase-one format and reference checks.

## Disposition after redirect

The [fixed-tail review](../analysis/redirect/r01-fixed-tails/review.md) completed the checks above. Neither residual has a known dispatch, stack producer, indexed reader or supporting lower alias. All nine comparable accepted post-jump returns have independent targets. R1-C428 and R1-F591 remain blocked pending new discriminating evidence. A patched room-$EF entry confirmed the upper-edge ending trigger independently of those two gaps.

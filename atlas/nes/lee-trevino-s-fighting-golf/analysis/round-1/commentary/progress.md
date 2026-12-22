# Round 1 commentary

Prepared from [pass 001](../analysis/r1/handoff.md) after a byte-identical phase-one verification. [Frozen inputs](manifest.json) match the original state and map. Source changes stay in [game.asm](source/game.asm).

The [review inventory](review.json) covers all 646 scaffold regions and 1,081 unit records including fragments spanning evidence boundaries. Every one of the 262,160 bytes has a review location. The 24,653 classified code bytes include 12,199 canonical instructions. All 106,432 data bytes including the header and 131,072 pattern bytes received review. Three unknown bytes have an explicit boundary note. No readability range remains deferred.

Added routine and control-flow names, context-dependent aliases for shared work RAM, hardware and game constants, and named structures. Examples include the audio voice interpreter, both course samplers, score matrix, four-plane tile expansion, projection, collision, trial shots and the interrupt queue. Handler words now show destinations directly. The original overlapping tens-digit entry still has both CPU interpretations. Local working notes and one-time transformation scripts are stored in [round work](../analysis/r1/commentary-work/). They refer to this baseline only and must not be replayed over later source.

The latest [fresh rebuild](verification.json) was byte-identical to input, SHA-256 99630018f90202ec26797b8fbab24eb17cb7951475e51a6f7faa7a539bbd1699. [Reading copy](reading-after.asm) refreshed. The 646 region identities, complete length sums and location bounds were checked. See [investigated limits](uncertainties.md) and R1-C1. Final editorial audit remains pending.

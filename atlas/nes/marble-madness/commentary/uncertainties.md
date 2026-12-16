# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

The page-zero state and object vectors establish handler contracts. Null slots, the restart through the reset vector and individual branch labels do not establish gameplay reachability. The six race names follow the order recorded in [gameplay](../analysis/gameplay.md). Hunter, marker, path and hazard names describe behavior. The exact screen identities of some sprites, the meaning of every surface, music cue and mask flag, and internal boundaries of some mixed graphics payloads remain uncertain. Zero-page work bytes, object links and direction arrays change role by state.

## Round 3 · pass-003

The type $01 handler has a plausible direct return at $C119, file $04129. The [exit comparison](../analysis/investigation.md) establishes the structural interpretation. No incoming edge is known.

The [two award samples](../analysis/r2/review.log) used artificial states. Ordinary play reaching both panels remains unconfirmed. The $A3D5 and $D0C7 pairs have bounded noncode roles but no established record format.

## Round 4 · pass-004

[PatchCarrySetReturn](source/game.asm#L2040) is a structural inference from the paired exits and balanced stack paths in the [comparison](../analysis/redirect/r3-exits/review.md). No path is known to take this exit. Carry set has no established game meaning.

## Round 5 · pass-005

[File $03A51](source/game.asm#L6391), physical bank 1 at page 0 $BA41 with slots [0,1,2,3], is Manual Data solely under the user's batch exception. Confidence is zero. The fixed effects tail-call QueueObjectFrame, which returns directly. Type $14 starts at $BA42 and the $15 vector is null. Neither an RTS nor a constant can be established for $60. The [transfer and reference review](../analysis/redirect/r4-queue/review.md) found no matching stub or specific reader. Reopen if a selector, parallel stub layout or data consumer emerges.

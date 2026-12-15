# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

The page-zero state and object vectors establish handler contracts. Null slots, the restart through the reset vector and individual branch labels do not establish gameplay reachability. The six race names follow the order recorded in [gameplay](../analysis/gameplay.md). Hunter, marker, path and hazard names describe behavior. The exact screen identities of some sprites, the meaning of every surface, music cue and mask flag, and internal boundaries of some mixed graphics payloads remain uncertain. Zero-page work bytes, object links and direction arrays change role by state.

## Round 2 · pass-002

The [remaining boundaries](source/game.asm) on page zero are at lines 2033, 6384 and 7337. The first pair could set carry and return, but no patch caller depends on that result. The single bytes after the two tail calls might be returns or constants. No parallel dispatcher fixes their role. See the [prior review](../analysis/redirect/r1-boundaries/review.md) for excluded consumers. A comparable routine with the same independently supported exit or a specific read would change the assessment.

C1-A is resolved structurally. The [two award samples](../analysis/r2/review.log) used artificial states. Ordinary play reaching both panels remains unconfirmed. The $A3D5 and $D0C7 pairs have bounded noncode roles but no established record format.

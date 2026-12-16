# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

The page-zero state and object vectors establish handler contracts. Null slots, the restart through the reset vector and individual branch labels do not establish gameplay reachability. The six race names follow the order recorded in [gameplay](../analysis/gameplay.md). Hunter, marker, path and hazard names describe behavior. The exact screen identities of some sprites, the meaning of every surface, music cue and mask flag, and internal boundaries of some mixed graphics payloads remain uncertain. Zero-page work bytes, object links and direction arrays change role by state.

## Round 3 · pass-003

The type $01 handler has a plausible direct return at $C119, file $04129. The [exit comparison](../analysis/investigation.md) establishes the structural interpretation. No incoming edge is known.

Page zero still has two undecided spans in [source](source/game.asm). At line 2033, file $00D75–76, a carry-set exit would skip the patch cursor store. At line 6384, file $03A51, neither fixed effect targets the possible return and the next animation starts beyond it. Neither span has an identified data consumer. See the [comparison](../analysis/redirect/r2-spans/review.md). Revisit if an independent entry, an analogous bounded exit group or a specific read appears.

The [two award samples](../analysis/r2/review.log) used artificial states. Ordinary play reaching both panels remains unconfirmed. The $A3D5 and $D0C7 pairs have bounded noncode roles but no established record format.

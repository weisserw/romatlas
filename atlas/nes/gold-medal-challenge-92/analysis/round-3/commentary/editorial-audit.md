# Final editorial review · pass-003

Reviewed the [maintained assembly](source/game.asm) against the current [inventory](review.json), reusing the earlier coverage review and checking the final redirect findings. The 3,420 scaffold ranges still partition 262,160 physical bytes. All 4,136 unit records (3,279 distinct names) point to their label definitions. Reviewed unit fragments cover every code range. The frozen map, prior evidence and phase-1 fields are unchanged.

## Findings and repairs

- Replaced 353 names across the listing and its review references. The cue previously named ScriptSound1244 is ScriptCueAwardExit. The operand remains $7C. Roster slots now name their candidate, repeated grid frames distinguish upper and lower groups, and the clock checks identify movement, braking and waiting paths. Checked definitions for address suffixes and kept meaningful quantities such as frame IDs.
- JumpUnlessButton indexes from heldOne. Offset four reaches pressedOne. Named both selectors and their button masks. Reviewed the sample loop and the path that bypasses the merge. The final decrement leaves Z set.
- Followed both pointer bytes and the consumer for the schedule rows in PRG 4/5. Explained the fixed addends, the record directory and the clock increments. Added eleven structure records within existing data boundaries. Two additional pointer pairs remain tentative.
- Distinguished subtraction from unconditional clearing. The first seven digits govern the clear path. Documented saved carry and borrow, the unusual leading overflow copy, score direction and ties, repeated results fields and the fall-through painters.

## Scope

Editorial review covers all currently classified source. No readability ranges deferred. [Uncertainties](uncertainties.md) retain one unresolved byte at file $1FC6F. The [structural disposition](../analysis/redirect/r3-fixed/findings.md) remains incomplete. No new discriminating lead or toolkit issue arose.

## Acceptance

The documented [audit](audit.json) passed all 3,420 regions and 4,136 review records. It refreshed [verification](verification.json) and the [reading copy](reading-after.asm). The rebuilt image matched the unchanged input byte for byte, SHA-256 fbc97509e900f52142360e421b0773bcab6eea423186e2528ac4540f97272acd. Assembly SHA-256 is 7c139d70bf936fda580909ca05d02f54b9109c5e4b6d3356a0ee9cdf06649e99.

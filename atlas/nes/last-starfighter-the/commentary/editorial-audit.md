# Editorial acceptance

Round 1, pass-001 and its [initial review](../analysis/c1/handoff.md). The [redirect findings](../analysis/redirect/r1-boundaries/investigation.md) guided the corrections. Earlier verified source and review records remain in [pre-acceptance](../analysis/c1/pre-acceptance/).

- Checked address-derived symbols, named operands and branch destinations in [game.asm](source/game.asm). Task state, motion fields, placement offsets, button masks and object states have distinct symbols. Shared zero-page storage retains aliases by scene. RunTasks explains continuation timing and the sleep flag. The landing path explains the marker, threshold and removal of the movement return address.
- Reviewed the contact and frame consumers against their index ranges. ShotSteps holds sixteen entries. ContactUpperAdjust and ContactLowerAdjust begin separately and use the first frame number as an index bias. AdvanceBurst walks forward to retirement. UnfoldPursuer walks backward to pursuit. The turn table explains its skipped first pointer.
- Checked the fifteen wave lists, forty movement scripts, extra zero, three note streams, thirty-one effect records, sixteen section and overlay pointer pairs, sprite groups, terrain descriptors, pattern pages and interrupt vectors. Six effect records now stand separately with playback unconfirmed. Earlier overlap and pose selection interpretations are superseded.
- Reconciled source locations and bank context with the original 689-region scaffold. The 773 unit spans include split routine continuations and individual data structures. Small inline arguments retain their own region summaries. No readability ranges remain pending. [Remaining uncertainties](uncertainties.md) distinguish inferred roles from observed behavior.

The [audit result](audit.json) records the automated inventory and symbol checks, fresh ROM comparison and refreshed [reading copy](reading-after.asm).

# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001

Reviewed all 630 regions, 423 distinct routine or data units, including 11,451 instructions (22,881 bytes) and 108,207 other bytes. No unknown or deferred ranges. The inventory splits units at physical region boundaries. The assembly defines names for every direct jump, branch and call, symbolic task, sound and inline dispatch tables, RAM fields and hardware registers. It retains ca65 width qualifiers, local binary ranges and bank origins.

The control path begins in [FrameInterrupt](source/game.asm#L10778) and [TaskHandlers](source/game.asm#L10876). [SampleActorBounds](source/game.asm#L1144) explains how collision planes feed movement. [QueueMapStrip](source/game.asm#L10899) separates dictionary expansion from overlays, tile commands and attribute updates. [UpdateAudio](source/game.asm#L14269) explains how eight virtual voices share the hardware. Directory and axis corrections, uncertain names and static-only entries are in [uncertainties](uncertainties.md).

Initial source edit and refined labels both rebuilt identically. [Fresh verification](../analysis/c1/verification.json) and the refreshed [reading copy](reading-after.asm) cover the final assembly. Confirmed continuous review lengths and source label locations. Final editorial audit remains pending with the coordinator. No lead IDs consumed or produced.

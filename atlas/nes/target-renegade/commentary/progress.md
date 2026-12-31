# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass 002 current-source handoff

Both the map and internal state changed. Preserved [round one](../analysis/round-1/commentary/progress.md) in full before preparation. The generated source diff contained only the two former gaps. [Carry checks](../analysis/commentary-2/carry.py) compared all prior region records, physical limits, phase evidence and local image before transferring the corresponding edits. The new scaffold retains its own identifiers and phase views. Unit CPU addresses now start at each unit within the parent region. All 1,716 unit execution views resolve to the recorded physical offsets.

The [inventory](review.json) covers 262,160 bytes, 26,072 code and 236,088 non-code. All 1,037 entries and 1,825 units reviewed. No unknown or deferred ranges. Rechecked the [reading copy](reading-after.asm) for unexplained stretches across all pages, including timing delays, split command words and packed wave records. No raw direct branch targets remain. The source keeps the alternate BIT entries described in [NES-001](../analysis/toolkit-issues.md). No new toolkit findings.

* [CloneActor](source/game.asm#L2983) gives the carry and slot contract for the unchecked burst allocation. [FastMotionTail](source/game.asm#L3366) preserves X and the return for [FastMotion](source/game.asm#L2882). [DoubleStep](source/game.asm#L3409) tests retirement before the second call. [The color suffix](source/game.asm#L7750) remains a discrete data interval before the matching patterns.
* [Wave records](source/game.asm#L1646) select handlers. The [spawn logic](source/game.asm#L2339) now shares actor type names with slot checks. [TestContact](source/game.asm#L6561) follows mirrored bounds through depth checks and the strict comparison on either side. [PrepareCell](source/game.asm#L7858) advances a wrapped cursor and stages the destination. [NextSceneStrip](source/game.asm#L8800) explains the final group and frame gate.
* [PulseOneTick](source/game.asm#L14412) separates stacked commands from notes. The [period calculation](source/game.asm#L14467) and three related paths explain incoming carry and optional duration. [InvokeService](source/game.asm#L17732) accounts for the inline selector and saved page before returning.

Both frozen files match the current map and state. Fresh [verification](verification.json) passed byte-identically with SHA-256 c65f415b9d47fe341b17f7046152c648d5f1bd91b46df4d9e091f532daf6f14c. Reading copy refreshed. [Remaining uncertainties](uncertainties.md) concern meaning and execution. No new structural leads. Editorial audit reserved for final acceptance.

## Pass 002 editorial repair after redirect

Applied the [static contact check](../analysis/redirect/r2-contact/handoff.md) without shifting source lines. [PlayerFree](source/game.asm#L6866) checks contact before animation. [PlayerContact](source/game.asm#L7455) hands the first target to [ActorContact](source/game.asm#L7126), whose type-ten word bypasses [StrikeWindow](source/game.asm#L3658). This explains how [ThrowerCounter](source/game.asm#L3697) can see other thrower poses on a fourth tick. The source documents tested pose masks and durations, [recoil limits](source/game.asm#L3798) and [stun expiry](source/game.asm#L3719). Natural contact and the full mask extent remain unconfirmed. Also narrowed the installation note on [DmaNmi](source/game.asm#L17919) to the known vector writers.

Updated matching summaries and checked the [refreshed reading copy](reading-after.asm#L4390). Inventory and map ranges unchanged. Fresh [verification](verification.json) passed byte-identically. Editorial acceptance remains with the coordinator.

## Final acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed on pass-002. All 1,037 regions and 1,825 units reviewed. Rebuild byte-identical and reading copy refreshed.

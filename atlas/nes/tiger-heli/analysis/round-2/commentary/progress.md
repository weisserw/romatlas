# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 · complete current-source review

Map and state changed from pass-001 to pass-002. The [prior tree](../analysis/round-1/commentary/progress.md) was moved intact before preparation. Compared the frozen listings, physical ranges, evidence, execution views and local image. Only the 111-byte AnimationFields annotation changed. The reviewed assembly already had the correct physical split. Reconciled both units with the new 40-byte and 71-byte records and checked their consumers against [pass 2](../analysis/investigation.md). Retained reviewed assembly for matching regions, refreshed locations and confirmed all 310 named units against their labels. No instruction or asset changes.

All 114 regions cover 65,552 bytes including 11,957 code, 53,594 data and one [unknown](source/game.asm#L5679). All current-source readability work is complete. No ranges deferred. The [reading copy](reading-after.asm) review covered long sequences including menu layout, terrain addressing, score staging, landing and damage. Representative paths include the following.

* [ResolveMapPage](source/game.asm#L2864) computes the 240-byte stride before forming the cell index from pixel coordinates. [OutsideView](source/game.asm#L2590) brackets the vertical page with two subtractions.
* [LastMovingPreset](source/game.asm#L7818) retains type $47 through setup. [ClassifyHit](source/game.asm#L8253) can lead to [AwardTypeScore](source/game.asm#L8468). The opcode after [TypeScoreIndices](source/game.asm#L8505) would select 150 points. [AddScore](source/game.asm#L1161) handles carry and demo suppression. [AwardLife](source/game.asm#L1323) can overwrite saved Y.
* [MatchRemovalType](source/game.asm#L8166) distinguishes immediate removal and two spent appearances. The last comparison reads an opcode outside the normal type domain.

[Uncertainties](uncertainties.md) retain the blocked PRG2 audio question, conditional score behavior and prior semantic limits. No new structural lead, replay or map change. [Toolkit report](../analysis/toolkit-issues.md) still has one confirmed controller schema issue with workaround and no blocker. Final editorial audit pending.

[Fresh verification](verification.json) passed byte-identically with ROM SHA-256 8daa50b1b717e5bee196c28f5f4c91962c5823c0239de3f32a1c92ec63090b5f and assembly SHA-256 8a681ab082f9bc5eef61d9a7edd17168fe46d16b5d72a131a1d85146e5cd1b66. Reading copy refreshed. Both frozen inputs match the current map and state.

## Final acceptance · pass-002

[Editorial review](editorial-audit.md) accepted. The [audit](audit.json) passed 114 regions and 310 units, refreshed the reading copy and verified the edited source byte for byte. The unknown audio byte remains unclassified.

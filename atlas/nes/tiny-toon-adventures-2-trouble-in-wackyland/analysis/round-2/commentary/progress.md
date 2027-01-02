# Round 2 commentary handoff

Current-source readability complete for [pass 002](../analysis/pass2/handoff.md). All 1,721 regions and 2,984 unit records reviewed, including four unknown boundary notes. 58,589 Code and 203,567 Data. No deferred source ranges. Whole-ROM classification remains incomplete. No extra execution or compatibility claim. Final editorial audit pending.

Preserved [round 1](../analysis/round-1/commentary/) before preparation. Both frozen inputs changed from d80ab40b to 42d12478. Compared generated baselines and matched all unchanged physical ranges, evidence, labels and views before carrying prior prose. Reviewed the six changed entries and their consumers. [Transfer checks](../analysis/editor/round2/refresh.py) and [location checks](../analysis/editor/round2/locations.py) confirmed every current region and unit location starts at its physical offset. Inspected extended stretches of the listing including repeated curve samplers, timer clears, car arcs, unrolled queue writes and packed tables. Prior shared explanations still apply. No raw direct jump or absolute/zero-page memory operand gap found.

[Reading copy](reading-after.asm) lines are two above source line numbers. MoveCastleUp at 3112 falls into CommitCastleY at 3118. EndLeftSlope 17434 mirrors the right exit. RedisplayDuelPose 27664 uses ShowDuelImage 27497 without the update. ReturnZeroResult 28474 preserves the latch. ReadNextStreamByte 30189 leaves Y on the argument, illustrated inline at 30246. AdvanceModeTail 37662 shares the increment and substate reset at 37862.

For C1-Step follow ApplyCastleFall 3406, AdjustCastleStep 3905, CastleTransitions 4328 and ReadCastleCell 33719. The page decrement always defeats equality. See [uncertainties](uncertainties.md) for the checked cell and limits. Other reading checks include ExpandSprite 10954 selecting ride-specific directories, QuantizeDirection 24099 shifting both magnitudes into signed buckets, DrainVideoQueue 31429 restoring the real stack on termination and PackStripColors 32371 arranging partner colors by column and row bits.

[Fresh verification](verification.json) passed byte-identically for 116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319. Source SHA-256 316af987cd46e2c2dae1f418f114d74ac46f24f499af7d75edec98d0c2ca40cd. Refreshed reading SHA-256 7f9697c98da6844754ad6c78456462d7261b9aafbe1b898052f24719ab6a1b73. About 19 GiB free, no scratch or new toolkit issue.

## Final acceptance on pass-002

[Editorial review](editorial-audit.md) and [audit](audit.json) passed. Fresh byte-identical rebuild, refreshed reading and all 1,721 regions and 2,984 units reviewed. See [terminal handoff](../analysis/progress.md) for the four unresolved bytes.

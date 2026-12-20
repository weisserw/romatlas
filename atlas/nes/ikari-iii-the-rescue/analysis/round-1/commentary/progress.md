# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completion

Reviewed pass-001 from the first header byte through the final CHR bank. All 959 [regions](review.json) have source locations and summaries. The 1,005 named routine and data groups appear as 1,379 unit records where physical evidence boundaries split the flow. No classified-source ranges deferred. Six unresolved intervals retain explanatory boundary notes. Editorial audit remains pending.

The [assembly](source/game.asm) uses the fixed and switched CPU views for named control flow and little-endian vector lists. Examples include PollPads, StreamTileRow, ProbeTerrain, DispatchBehavior, TargetPlayer, ProcessSpawnRecords, ExpandScene, DecodeAudioEvent and the distinct collision tails. Field names reflect parallel actor arrays and shared temporary RAM. The original ScoreSources name survives with a depth-sort explanation. Button, mapper, movement, display and timing operands use named constants. Two copied calls retain their raw CPU operand and an explanation of the mismatch.

[Questions and limits](uncertainties.md) cover unresolved record boundaries, unknown seams and possible alternate entries. [Fresh verification](../analysis/commentary1-verification.json) rebuilt byte-identically, followed by a refreshed [reading copy](reading-after.asm). Source and local binary remain together. The analysis scripts and note inputs for this first edit batch assume the original pass-001 layout. Do not rerun them over carried work.

# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete current-source review

Reviewed pass-001's 566 code regions, 48 data regions, two text regions and sixteen image banks. All eight unknown bytes have individual boundary notes. No classified ranges or outstanding naming gaps deferred. The 640 scaffold entries reference 622 distinct physical units, including 508 code units. Inventory checks covered all 262160 bytes, source locations, instruction destinations and non-immediate operands. The 1405 code labels include separate reset-copy loops and stage-specific audio continuations. Bank identity in the review uses physical 16 KiB pair numbers alongside the original 8 KiB slot contexts.

[Source](source/game.asm) names the three interrupt schedules, staged picture transfers, player and secondary motion, object slots, music and effects, room hooks, HUD and both cell update loops. Aliases distinguish the same RAM during cutscenes, simulation and sound. The apparent scroll offsets are edge classes. Exhaustive comparison of all 256 keys found 81 unique classes bijective with the four counts under masks $03, $0C, $50 and $A0. Each class takes 128 bytes in the first stage pair, giving physical $4336..$6BB6 exclusive, exactly up to the first sound routine. Signed weight tables at $BD00 and $BE00 differ on the top tile group. The former sound curves select noise rates. The scene command span includes early and late gameplay tables and overlaps the first track mask. No source-envelope contradictions requiring immediate reclassification found. See [uncertainties](uncertainties.md).

[Verification](verification.json) passed on the final build. ROM SHA-256 6265344efdd04dafea97a36457479ac4c0750ee45fd66b251e7967b2138c6547. Source SHA-256 e33b824a13225ff677d86b2262b12f93754df8a3ed53b2f7fc82393aa1753410. Refreshed [reading copy](reading-after.asm). Editorial audit reserved for final cleanup. Historical dictionaries in ../analysis/r1/commentary were used inside the original phase directory. Do not run them over maintained source.

## Round 1 final editorial handoff

[Editorial review](editorial-audit.md) accepted with no pending source ranges. Corrected the MMC1 reset timing and reflection index order and documented the callback table bound. Source line references remain unchanged. [Audit](audit.json) passed for 640 regions and 979 unit references, including the fresh byte-identical rebuild and refreshed reading copy. Final game.asm SHA-256 81aab514436916007f871cd58cabcc722a5ab2a6a721ca26ba9a09528203ceef. The eight skipped bytes remain unclassified after r1-reset.

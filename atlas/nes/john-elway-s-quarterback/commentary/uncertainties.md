# Commentary uncertainties

The [pass-003 map](../analysis/r3handoff.md) records [S01](source/game.asm#L11259)
as Manual Data at file $726F, CPU $F25F in fixed PRG bank 3 with slots
[0,1,2,3]. The user authorized this one byte with zero structural confidence.
The [entry and placement checks](../analysis/redirect/r2/handoff.md)
found neither an independent entry nor a fill convention. A detached RTS
and a residual byte remain plausible. Only new entry, read or placement
evidence would justify reopening this question.

[Pass 002](../analysis/r2handoff.md) resolved the earlier title boundaries.
The alternate [OAM setup](source/game.asm#L2647) is supported statically.
Its actual use remains unknown. Tune identities, tactical motives for several
coverage states and one [player record byte](source/game.asm#L7911) remain
unclear. Handler names describe behavior without implying every path has
been observed.

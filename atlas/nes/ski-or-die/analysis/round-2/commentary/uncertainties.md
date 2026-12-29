# Commentary uncertainties · pass-002

The [round-one comparisons](../analysis/redirect/r1-tails/review.md) use [the prior source](../analysis/round-1/commentary/source/game.asm). Two single bytes remain structurally unknown. Physical offsets include the header.

* [PulseBoundary](source/game.asm#L1028) at $00240, CPU $8230 [0,1,14,15]. Pulse restoration already has a return. Two matching words in repeated music records have no established transfer role. The envelope and exit tables select other addresses.
* [RoundPanelBoundary](source/game.asm#L20336) at $1EFC5, CPU $EFB5 [10,11,14,15] during snow play. DrawSnowPanel returns through the outer call and the phase directory selects WaitRoundPanel one byte later. Comparable panel jumps have no matching extra return.

Either byte could be a redundant return or a literal. Reopen on independent transfer evidence, a matching exit with an established role, or a specific record extent. No new lead. The [accepted three-byte exits](../analysis/r2/handoff.md) have established effects but no known incoming paths.

## Carried semantic limits

RAM aliases are contextual. The same storage holds a pressure gauge, a clock or judging fields in different events. Scratch names describe common roles, with many temporary lifetimes shorter than a routine. Animation identities, exact sound names, detailed course themes and some flag combinations remain uncertain. The controls and slot mechanics are inferred from consumers and state transitions. The limits of callers supplying event or stream codes are not generally proven. In particular TerrainHandlers has five words despite a three-bit mask, and EffectCommands and MusicCommands have eight secondary entries each. Do not extend those arrays from comparisons alone.

Small records were checked against their consumers and neighbors. ScoreTextDelays at page 5 $AD65 is read through the biased $AD5F,Y lookup from score six upward. CloseBoxOffsets is indexed from the previous byte and its valid cursor set is less clear. ParkTransitionBytes and PressureGap lack established readers. Larger packed material such as the late stream banks, course data and sprite components retains binary spans with the supported field order and base names explained at use. A recognized directory does not establish every internal asset boundary. CHR names are physical slice indices independent of current mapping.

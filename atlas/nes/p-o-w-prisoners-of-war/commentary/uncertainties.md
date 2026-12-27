# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The entry contract of [CheckStageSelect](source/game.asm#L13713) supports controller two and a five-position selection, but the current direct calls and handler tables do not establish normal entry. The separate [seven-press check](source/game.asm#L13687) does run on the title path. No claim about a working stage-select shortcut follows. Similar static entries include SetPursuitFlag and PlayAttractCue. A future trace or indirect caller could clarify natural access.

The larger binary spans in ShotFrames, EventLengths and BearingGrid mix pointer groups, event bytes or tile rows. Indexed loads identify their leading tables. The exact extent of every packed stream, the artwork's subject and the names of individual sounds remain uncertain. See [structural investigation](../analysis/investigation.md) for the reference and layout checks. Names of attacks and panel steps describe their mechanical effects. Zero page temporaries and the encounter area are reused and names describe their principal use in context.

The corrupted assisted encounter warrants checking the preceding setup. [ReadStageEvent](source/game.asm#L4713) reads three bytes when the camera reaches the right band. [DispatchEncounter](source/game.asm#L13523) chooses both a bank pair and a handler, with separate setup in [DispatchRoom](source/game.asm#L7426) for room paths. Compare the problematic route with a matching event or room entry, including the actor slots, stage, pattern registers, encounter index and phase before the first handler. Compare the resulting screen and first few transfers. The current footage alone cannot establish the cause.

## R1 resolution and remaining limits

[Redirect review](../analysis/redirect/r1/review.md) and [checks](../analysis/redirect/r1/check2.log) supersede the open comparisons above. The backdrop fight uses encounter zero, selected by a stage event without room setup. The assisted approach improved the display after restoring more of the scroll history. Some tiles at the right and below the helicopter remain unexplained. All 18 distinct command lists parse to exact boundaries, including empty address runs. The remaining artifacts do not identify a ROM or emulator defect.

No direct pointer, incoming branch or identified dispatch path reaches CheckStageSelect, SetPursuitFlag or PlayAttractCue. The lives check returns after the last mask. A computed entry remains possible, and no working controller-two selector route has been established.

The sprite table has 276 words and 240 distinct targets. Counting parts accounts for the whole frame area up to SpeedLists, including two fitting records with no demonstrated selector. The 32 duration bytes and 256 packed bearing cells now have bounds independent of their neighbors. Remaining limits include the individual sound streams, natural selection of those two sprite records, and the use of the twin panel constants.

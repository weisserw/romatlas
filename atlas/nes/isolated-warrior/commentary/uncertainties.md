# Pass-004 uncertainties

The user authorized Manual generic Data for exactly the nine bytes below despite the [prior ambiguity](../analysis/redirect/r3a/report.md). Their purpose remains unknown. The file offsets include the iNES header. No code entry, padding convention or data consumer follows from this decision.

|PRG bank|File range inclusive|Remaining question|
|---|---|---|
|10|[$140D7](source/game.asm#L2854)|The jump bypasses a possible return or separator before ShotOffsets.|
|10|[$157A5–$157A7](source/game.asm#L4907)|A possible increment addresses a HUD cell, but the input path skips it and replaces the flags.|
|11|[$17D40–$17D41](source/game.asm#L6623)|The sound stream restores its pointer. No recurrent trailer or register convention distinguishes data from a damaged instruction.|
|13|[$1A793](source/game.asm#L10965)|Both paths share the first return. The next byte could be a second return or a separator before PartOffsets.|
|13|[$1AA7F](source/game.asm#L11389)|CallCodeBank changes the mapping. A detached return and a separator before TickKind56 remain possible.|
|13|[$1BE09](source/game.asm#L14101)|The frame-eight drawing jump completes the path. A return or separator could follow.|

The [five previous static exits and earlier resource caveats](../analysis/round-3/commentary/uncertainties.md) remain unchanged. No new reachability evidence or structural leads.

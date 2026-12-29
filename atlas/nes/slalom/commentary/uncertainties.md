# Commentary uncertainties

- `$92C5` (`UnreferencedReturn` in `race_objects.asm`): taken as a leftover RTS by inference (confidence 0.8). No reference or
  fetch was found and reachability is unproven. A stray data byte remains possible; see `analysis/investigation.md`.
- Unused code has no known caller: `ScoreFreestyleDirectionChange`, `StoreFreestyleDirection`,
  `ChooseParTimeDifficulty`, `CopyHarderMountain`, `CopyParTimesMinus`, `CopyParTimesPlus`, `ShowRecordsNext`,
  `DrawCountdownElsewhere`, `DrawAnimatedFinisher`, `AdvanceCurvePage`. Their original purpose is inferred.
- Written but never read, as far as static search shows: `RandomMix` (a short trace also saw no read), `SfxHeaderByteOne`,
  `SfxHeaderByteTwo`, and the new-record mark in `PlayerResults`. Their purpose is unknown.
- Sound effect 9 (`SfxCutMusic...`) has a handler but no caller, and `UnusedMountainTextPointers` has no reader.
- Record scan: name entry was skipped in a test with a record only on course 22 (S18). Courses 23 and 24 follow from the
  same loop bound but were not tested. That it is an oversight is a guess.
- Scroll split: timing was measured in 33 frames on courses 1 and 15 only, to about one line.
- Tree, snowman and mogul object types come in pairs with identical handlers and clearance heights. The low bit may only
  have helped the course editor alternate them.
- Pose names describe the rendered shapes. Song and phrase names follow use and structure, not listening.

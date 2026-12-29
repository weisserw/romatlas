# Commentary uncertainties

## Data by authorized fallback (code or data not decided)
The map lists these two bytes as generic data only because the user authorized that on 2026-12-28. It is not proven. Without the fallback they would still be unknown.
- `UnknownByteAfterWheelFrameRotate` (CPU $B1E3, file 12787, $60): between a final jump and the next routine (lead L-007).
- `UnknownByteAfterArrowPalette` (CPU $E383, file 25491, $60): between a three-color table and the next routine (lead L-001).
- Each could be a stray RTS or a dead constant. Both are kept in a later relinked build, and no reference was found in either build. Evidence: ../analysis/redirect/round-01b/review.md.

## Data without a known reader
- `FireworkTablePrefix` ($B078-$B079), `SlotTablePrefix` ($B3CC-$B3D1), `UnreferencedBytesBeforeCellEdgeOffsets` ($E110-$E111). They are data because, read as code, they would run into the proven table that follows.

## Inferred meaning, marked "probably" or "looks like" in the source
- Piece 14 is a seal and piece 18 a Twiddlebug, judged from their pictures.
- `NmiDrawScoreDigitUnused` is left over from a score or letter counter.
- `startColumnDraw` in the hardest level's goal test is an original mistake for the start row. That the two tests give different boards is measured (5 of 24 samples); the intent is inferred.
- `UpdateBigBird` jumps into `UpdateCookieMonster` after landing, a copy mistake.
- `TaskFollowSongBeat` contains a reset of `beatCounter` that is never reached. That the reset is a mistake is inferred; that it cannot run follows from the code.
- `NmiLyricPaletteUnused` and its palette belong to an earlier lyric screen.

## Read from the code, not checked in play
- After a right answer the helper routine clears the wrong record's `wheelLetterDetached` byte, because X was changed by the frame routine. `WaitForWheelSelection` repairs it.
- In What's Missing the helper brings a random letter A-P.
- Big Bird is drawn at Cookie Monster's height for one frame when a beat is due as he lands.

## Purpose not established
- The short delay before each frame at the end of `PlayRoundFinale` (CPU $AF61).

## No caller found
`QueueSfxNoiseUnused`, `SilenceApuUnused`, `BlankAndRestartWheelMenuUnused`, `WriteMmc1PrgUnused`, `NmiDrawScoreDigitUnused`, `StartLetterArcAltUnused`, `LoadRandomWordUnused`, `NmiCharacterCellPaletteUnused`, `AbortConnectionTestUnused`, `ClearLyricTileRowUnused`, `NmiLyricPaletteUnused`. No request was found for `SfxUnused` and the songs `SongUnusedA` and `SongUnusedB`.

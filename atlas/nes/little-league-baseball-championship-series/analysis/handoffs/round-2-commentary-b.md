# Handoff: round 2 commentary, part B

## Done
- Banks 5, 1, 0, 4, 2 and 3 read completely against their names and comments. Log by section: `commentary/recheck.txt`.

| Bank | Names | Comments | Wrong | Sharpened | Added |
|---|---|---|---|---|---|
| 5 | 419 | 203 | 12 | 23 | 0 |
| 1 | 544 | 267 | 12 | 12 | 2 |
| 0 | 408 | 137 | 21 | 13 | 10 |
| 4 | 191 | 100 | 4 | 3 | 0 |
| 2 | 181 | 103 | 8 | 8 | 1 |
| 3 | 65 | 47 | 4 | 1 | 0 |

- SERIES_* (9) and KEY_* (4) values are right. 7:EB20 corrected from bank 2.
- Large tables were checked for order, stride, extent and reader, not entry by entry.

## Renamed
SkipSeriesLoad SeriesInMemory; BackToItems ChooseFirstAgain; CmdPercussiveNote CmdDetunedNote; VolumeProduct LevelAtVolume;
UnusedAfterNames Bank1Leftover_MenuSong; PointToPreviousRow PointToSharingRow. New aliases IncomingAngle and BatFaceAngle in bank 1.

## Questions for redirect (all from static reading, none run)
1. 2:BBE5, possible crash. Two-player exhibition, both teams chosen: during the 128-frame confirmation both pads press B in the same frame.
   MapStep should go 1, 0, $FF. The table at 2:B9E8 is then read at 2:BAE6 and 2:B9E7, giving a jump to $C280 inside SendMapStrip. Does the map
   hang or recover? MapStep is $BB, alias in bank 2. Test with both presses in one frame and, as control, one frame apart.
2. 4:AB98. Change the pitcher after the old one was replaced in the lineup (pinch hitter). X should be place 18 or 19, so the byte read is
   PrevInningScore ($06F4). Does SavedStamina of the wrong slot change, and does the old pitcher keep his old value?
3. 1:AC37 clears BounceSpin that 1:AAEE chose. Watch the write order on a batted ball, and whether BounceSpin is ever nonzero at 6:B5EB.
4. 0:B2BE. Count the two calls for one pitch with a runner on third and fewer than two outs.
5. 0:ACF2. Can the demo show one team against itself? The code does not prevent it.
6. 5:9DC3. When is the player 1 label drawn at the shifted place, and does it look intended?

## Verification
`sh commentary/tools/v.sh` after each group of edits: byte-identical, 1521 of 1521 regions. `cm.py gaps`: zero. Reading copy refreshed.
No change to map, state, ROM or toolkit.

## Remaining
- Editorial audit by a separate reader (`editorial_audit` is pending).
- Open points without a test: `commentary/uncertainties.md`.

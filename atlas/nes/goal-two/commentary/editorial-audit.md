# Editorial audit

Baseline pass-003, map unchanged. Result: accepted. Errors can still remain; see "Limits".

## Scope

- R2-L04: all 11 rows checked against the code, the logs or the captures, and applied.
- Read: the 161 stretches of `notes/read-twice-r1.txt`, 10,224 instructions, with headers, notes, branch names and operands. This was their third reading.
- Read: the RAM, alias, constant and CHR lists, and routines that the stretches depend on (sound parser, penalty, foul and offside code, among others).
- Searched, with hits judged by reading: prose names that are not symbols, repeated sentences, hedged claims, numeric pad, action and facing operands,
  long code without a note, and topics touched by the corrections (halves and ends, signature, offside, penalties).

## Errors fixed in the 161 stretches (18)

| Place | Was | Is |
|---|---|---|
| SortLineupsByPlayer | ascending, labels FindLargest | descending: forwards first |
| StreamCelebrationRow | upper half of the attribute cell is new; rows on multiples of 8 | lower half; offsets 3 and 11 (2 errors) |
| DrawFoulCaption | first call only blanks the text | it blanks when there is no card |
| DrawMenu_Bracket | teams below the tree | above the tree |
| CoverVacatedZones | scans the side again | again from player 8; possible endless loop noted |
| Sound events $AD, $AE, $AF | $AE "fine tempo"; the added 15 "rounds up" the first countdown | bit 7 of the tempo; one frame more per tick; $AD path reads a wrong address (3 errors) |
| BuildPassword | checksum is the last 7 bits | bits 105-111; 112-119 unused |
| UpdateActorScreenPosition | hidden when more than one screen away | hidden when outside the view |
| ManualKeeperDive | pads change sides after half-time | whenever the teams have swapped ends |
| TackleHits, StartTackle | pair always recorded; 12 by 6 pixels of the player | only if he had the ball; of the ball (2 errors) |
| SetupCorner | overview requested first | requested after placing the players |
| CheckGoalFromOutside | note about the roof bounce on the wrong instruction | describes the outline test |
| SelectTeams | second cursor note | explains why the loop ends |
| QueuePitchColumn, QueuePitchRow, StreamOverviewEdges | bank byte shown as BankId_Sound | SWITCHED_BANK, whichever pair is mapped (1 error, 3 operands) |

## Errors fixed elsewhere (10)

Penalties do not use the corner angles (ShootBall); the celebration camera pans up, not down; StreamUpperAttributes handled the lower half;
SelectSidesForHalf tested swapped ends, not the second half; SONG_MATCH_START is the match music;
the number of result-screen far calls; and the RAM texts of ColumnMapPtrA/B, CameraGoalOffset, KickButton and PlayerSpeed/PlayerSkill.

## Other edits

- 27 numeric operands now use button, action or facing names.
- Two prose mentions of names that were not symbols, and one in the constants, were corrected.
- The zero in FarEntries_SoundSprite is a null pointer that no located far call uses. It is right as a number and is explained there.

## Limits

- The other 13,776 instructions were last read in round 2 and were only searched here.
- The third reading still found about one error per 570 instructions. A similar rate in the round 2 part would mean some 20 to 25 errors, mostly in notes and headers.
- Map and screen tiles, music streams and metasprite bodies were checked by structure and consumer, not byte by byte. CHR pages were named by eye.
- Open questions and probable slips of the game: `uncertainties.md`.

## Results

- `commentary.py verify`: ok, byte-identical. `read`: ok. `audit`: ok, 3,222 regions and 2,258 units reviewed, none pending.
- No suspected classification error.

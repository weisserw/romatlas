# Editorial audit (round 3, 2026-12-23)

## Scope
One reader who had not written the earlier notes, working from `source/`.
- Read in full: constants.inc, ram.inc, chr.asm, game.asm and every instruction, label and comment of bank0.asm to bank7.asm, including the leftover
  copies in banks 1, 3 and 5.
- Data: header, format and first line of each block. Values were not read. In review.json these regions carry the mark `[format level]`
  (290 regions longer than 16 bytes, CHR banks included).
- The changed lines were read again as a diff. The listing was not read a second time as a whole.

## Defects found and fixed
| Kind | Count | Examples |
|---|---|---|
| Comment contradicting the code | 1 | 7:E73F QueueBannerColors named NmiTmp0/NmiTmp1 as the masks; the code uses Tmp18/Tmp19 |
| Comment on the wrong line | 1 | 6:8E68: the tag-up remark stood on the shared exit; now on the BALL_LANDED test at 6:8E50 |
| Comment naming something that does not exist | 2 | "GlyphTiles" (7:C713) is MenuMetatiles, now stated at both ends; HomeRunCrowdSecond in chr.asm |
| Comment too vague, or wrong in a detail | about 45 | 2:B114 row count; 4:ABB8 "Side X"; 4:ADBC "Limited to 15"; "Step 0", "Row A", "By row" in banks 1 and 5 |
| Stretch with a tricky step and no comment | about 25 | song start on channels an effect holds; computer runner near the middle of a leg; TryPlanEntry; dive test; simulated home run |
| Misleading or number-suffixed label | 37 | @return2, @return3 by role; StepBatterHitPose_strike is CallStrike; ClearRunnerTimer_reached_home is RunnerReachesHome; CameraColumn_moving_right is StageColumnMovingRight |
| Two names for one thing | 4 | DrawAttractPictureA, AttractFirstLayout and Tiles_AttractFirstBackground are now all "Pledge", the second picture "Emblem" |
| Mixed spelling | 9 names | Colour/Color, Neighbours/Neighbors; US spelling now in all names and comments |
| Raw operand with an existing constant | 148 operands | pad presses of the computer player, main states, runner states, roles, sounds, inline string addresses |
| Constant groups under a wrong heading | 5 | LEAP_, FIELDING_, PLAY_, FATE_, CALL_ stood under "ObjLead values." |

Also applied: D-01 to D-10, U-01 and U-02 of the round-2 redirect (L-006, L-007). The code side of each was compared again; what happens at run time
rests on the r2-b runs.

Comment notes: 1576 (39 places added, 57 reworded, 17 changed in spelling only). 50 label lines renamed, copies included.

## Tool changes (commentary/tools)
- cm.py: immediates stored to, or compared with, flag variables get their names; the address after JSR SetInlineStringPtr and
  JSR QueueInlineStringList is printed as a symbol; no line break at hyphens.
- units.py (new, run by v.sh after each render): one review unit per routine and code region, with source lines from the final layout. It stops if
  source/ is older than the notes. Units are an index made from names and comments, not a separate review.

## Limits
- Static reading. No emulator run was made in this round, and comments were not measured against a new sample.
- Contents of rosters, metatiles, layouts, field map, player pictures, songs and CHR tiles: format level only.
- Tmp0 to Tmp23 stay generic, and many local labels have a name but no comment.
- Bank numbers before SetPrgBank, object slots, half-inning limits and similar plain numbers stay numeric.
- The leftover copies in banks 1, 3 and 5 are commented by reference to the original in bank 0.
- Inferred names and open questions: uncertainties.md.

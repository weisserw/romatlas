# Round 4 commentary handoff (final acceptance)

Input: checkpoint pass-002, round 3 commentary, analysis/handoffs/r03-redirect.md. ROM, maps and state.json unchanged. The round 3 commentary is kept in analysis/round-3/commentary/.

## Corrections
18 rows in analysis/evidence/r04-comment-fixes.tsv; the round 3 log is unchanged.
- F01, F02, F04 and G01 applied as proposed after checking them against the code.
- F03 applied with one addition: the figure also stops when the departure ends after $80 frames, which comes first if the player is high enough on the screen.
- Both entries of commentary/uncertainties.md replaced after rerunning the r03 scripts meeting_scenes.py and l024.py. A third entry there named CHR pages by old names; corrected.
- 13 more from the scans below: five symbols, eight routines.

## Scans
| Scan | Raised | Fixed |
|---|---|---|
| Names in comments that do not exist (names with inner capitals or underscores) | 2 in source comments, 1 entry in uncertainties.md | F02, G01 and that entry |
| Address-derived names or suffixes | None; the only numbered names are indexes and one multiplier | 0 |
| RAM symbols without a comment, written from different sources in several routines | 163 of 492 | saved_scroll_x (F04), screen_task_state, window_index, helicopter_x (with its partner helicopter_y), text_color |
| Code regions of 60 bytes or more whose comment adds at most nine words to the name | 38 of 218 | BeginTalkBorder, UploadShiftedAttributes, PlaceSwimmer, PlaceWalkingPlayer, UpdateGroundPose, DrawScopePicture, DrawRing, CreateHarpoon |

The 38 routines were all read against the code. Of the 163 symbols, 127 were judged from their list of writers and 11 of these from the surrounding code; the other 36 are scratch bytes, object_ptr and high bytes of pointers and were not judged one by one.
Scripts: analysis/scratch/r04-scan.py, r04-symbols.py, r04-use.py.

## Verification
- cm_apply.py check: 0 errors. commentary.py verify: byte identical. read: refreshed.
- audit: ok, 1,676 regions, 1,160 units, editorial audit reviewed (analysis/r04-commentary-audit.json).

## Accuracy and limits
- Measured on the round 3 build: code of 20 bytes or more 3 of 100 with an error (95% interval 1.0 to 8.5%), wrong facts 1 of 100; shorter code 0 of 30; data 1 of 40. Round 4 was not sampled.
- The scans find only these classes of fault. A wrong statement with valid names passes them. Errors in unsampled regions must be expected.
- Open meanings: commentary/uncertainties.md. Nothing else is left for this phase.

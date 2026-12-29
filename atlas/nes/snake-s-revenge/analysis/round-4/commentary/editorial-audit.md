# Final editorial review

Round 4, source built from commentary/overlay on checkpoint pass-004, which differs from pass-003 only in six labels. Result: accepted.

## What was reviewed
- Round 3: all comments and names of the program banks, read beside the instructions; numbers per bank in progress.md. The review of regions that round 4 did not touch is carried over.
- Round 4: a random second reading of 150 comments with checkable claims found 2 wrong. Scene, picture, colour, door and text comments were then all read again, and 37 more were corrected or made more exact.
- The 75 statements that redirect round 2 tried in the running game: the 7 wrong ones (analysis/redirect/r2/logs/claims.json) are corrected.
- Names: every region name in the source equals the label in maps/current.json. No routine, branch target or table is without a name.
- review.json: every region and every named part of a routine has a summary and a source line.
- Build: byte-identical (verification.json).

## Limits
- 1,778 members of uniform families (sprite layouts, room pictures, metatiles, sound streams, door and object lists and the like) were reviewed by format, not one by one. Their texts were decoded and read.
- Sounds were not listened to. Their names say where the game plays them.
- Pictures: the tile sheets and the screens of the cut scenes were drawn and looked at; only some objects were compared with their picture.
- Rounds 3 and 4 checked comments by reading code and data. No game run was made for them, so timing and visible effects are as read, not as seen.
- 18 code fragments have no caller that was found (uncertainties.md).
- 2 errors in 150 is an estimate for comments that the word search finds, many of them simple. Wrong details must be expected to remain, more likely in summaries of long routines than in notes on single instructions.
- Open questions and 14 entries of misleading map labels are listed in uncertainties.md. None of them blocks reading.

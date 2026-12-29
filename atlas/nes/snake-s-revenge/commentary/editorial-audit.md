# Final editorial review

Round 5, source built from commentary/overlay on checkpoint pass-006, which differs from pass-004 only in 46 labels and 88 map comments. Result: accepted.

## What was reviewed
- Round 3: all comments and names of the program banks, read beside the instructions; numbers per bank in progress.md. The review of regions that later rounds did not touch is carried over.
- Round 4: a random second reading of 150 comments with checkable claims found 2 wrong. Scene, picture, colour, door and text comments were then all read again, and 37 more were corrected or made more exact.
- Round 5: names and notes that depend on the 46 labels or on a digit read from a text. All decoded texts were compared with the map comments. Notes that could repeat a digit from a text (key cards, Metal Gear, operation, ranks, quoted sentences, numbers) were found by a word search; those that did were corrected, and numbers that come from code were left. Key card, equipment number, door condition, pickup message and item handler were read together and agree. The other notes were not read again.
- The 75 statements that redirect round 2 tried in the running game: the 7 wrong ones (analysis/redirect/r2/logs/claims.json) are corrected.
- Names: every region name in the source equals the label in maps/current.json. No routine, branch target or table is without a name.
- review.json: every region and every named part of a routine has a summary and a source line.
- Build: byte-identical (verification.json).

## Limits
- 1,743 members of uniform families (sprite layouts, room pictures, metatiles, sound streams, door and object lists and the like) were reviewed by format, not one by one. Their texts were decoded and read.
- Sounds were not listened to. Their names say where the game plays them.
- Pictures: the tile sheets and the screens of the cut scenes were drawn and looked at; only some objects were compared with their picture.
- Rounds 3 to 5 checked comments by reading code and data, without a game run in this phase, so timing and most visible effects are as read, not as seen. The scenes, the key card pages and the digits were seen in the runs of disassembly round 5.
- 18 code fragments have no caller that was found (uncertainties.md).
- 2 errors in 150 is an estimate for comments that the word search finds, many of them simple. Wrong details must be expected to remain, more likely in summaries of long routines than in notes on single instructions.
- Open questions are listed in uncertainties.md. None of them blocks reading. No map label is known to be misleading.

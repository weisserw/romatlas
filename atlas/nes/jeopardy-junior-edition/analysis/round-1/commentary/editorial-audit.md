# Editorial audit, round 1

## Scope and method
All code and comments of banks 0-3 were read once from start to end after the source was complete. The view was condensed: the instructions of a block on one line, rows of plain bytes left out. Text strings, pointer tables and music streams were seen as source lines. Bank 0 up to the name entry code was read twice; the edits made after the read-through were spot-checked, not read again in full.

Not read closely:
- Picture data (18 image regions and the pose tile numbers). Block limits were checked against tile lists and tile numbers in the maps.
- Question streams. `analysis/tools/commentary/check_sets.py` decodes all 32 sets and confirms 13 + 61 + 61 strings per set, every stream ending exactly at the next block, and prefix values 0-9.
- The loaders of banks 2 and 3 take their branch labels and operands from bank 1 by address shift. They were only skimmed.
- Byte tables such as tile maps, attributes and palettes: layout, size and consumer were checked, not each value.
- Melodies were not compared with the sound of the game.

## Found and fixed
- About 40 notes stood one to ten instructions away from what they describe; moved.
- `AnimateContestant` aside, two notes were wrong and removed: one at `BuzzIn` about returning once per contestant, one at `NoWinnings` about the result array.
- The constants for slide up and slide down were exchanged relative to `CommandTable`.
- `CmdLengthPerNote` was described as working; it never advances.
- `DrawGlobeSprites`: the store to `RightArcIndex` was shown as a sprite offset.
- Wager accesses in `FinishWager`, `PlayDailyDouble`, `RevealNextContestant` and `FormatWager` were shown relative to `ContestantPalette`, which lies just before the wagers.
- The strip renderer used `ReactionContestant` for what is `StringIndex` there.
- Two pointers and several sound requests were still plain numbers (`TxtFinalThanks`, `AttrFinalText`, `KeySound` values).
- `BoardEdgeTiles` is the second row of the board's logo, now `BoardLogoBaseTiles`; `BoardFrameTiles` is the bottom edge, now `BoardBottomTiles`.
- Labels without any comment got one where the name alone did not say enough.

## Left as is
- 546 plain immediates: 0 and -1 as values, loop counts, bit masks, shifts, screen coordinates and tile numbers drawn one at a time. Four compares with `$7E` and `$3E` stay numeric on purpose.
- Music streams and effects carry no comment on single notes.
- Review units were generated from the labels and comments. Some shared branch targets and pointer tables only have a generic one-line summary.

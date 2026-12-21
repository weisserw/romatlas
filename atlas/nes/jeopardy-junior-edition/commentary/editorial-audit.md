# Editorial audit, round 2

## Scope and method
The round 1 source was carried to the pass-002 scaffold (685 regions) unchanged in bytes and labels, then corrected. All code of banks 0-3 was read again from start to end in a condensed view (rows of ten or more plain bytes left out), including the routines edited after the round 1 read-through. Every comment that states a count, a timing or a bit rule was checked against the instructions next to it. The loaders of banks 2 and 3 were compared byte by byte with bank 1 (`analysis/tools/commentary/compare_loaders.py`): 139 + 276 bytes each, every instruction equal, only the 16-bit addresses of the bank's own routines and tables differ. The same holds for the copies of CallIndirect, FarCall, ResetVector, Delay, CallQuestionLoader and the NMI handler in banks 1 and 2 (the NMI copies differ only in the immediate bank number for the return).

Not read closely, as in round 1: picture data, the question streams (format checked by `check_sets.py` in round 1), and the values inside byte tables (tile maps, attributes, palettes, pose records), whose layout, size and consumer were checked. Melodies were not compared with the game's sound.

## Found and fixed
- `ComputerTypes`: the two typing paces were swapped. The computer types every 16 frames, and every 8 when it is going to be wrong.
- `DrawCharacter`: the picture window is 6 x 6 tiles, not 8 x 6. The note that character 1 "covers the left column itself" was wrong: no pose of character 1 uses that column, so it is not cleared.
- `StartSfx`: an effect step lasts one frame more than its speed value, not exactly the speed.
- `MusicChannelTick`: on a tempo tick only the note length is counted; the voice (vibrato, slides, envelope) is updated only in the frames between ticks.
- `NotePeriods`: four entries between B6 and the noise periods are selected by no stream, not three.
- `ComputerRowMoves`: not a step count. Only the random value 0 makes the computer go one amount down; any other value takes the first amount. RAM comment and `BoardFrame` corrected.
- `TickTimer`: a stray note ("Both values are SfxRequest numbers") stood at the wrong instruction; replaced by the tick rule at `@ChooseTick`.
- `CmdSkip`: now says what it would do in music (a wait of 256 ticks), since no stream uses it.
- Character pictures: the count byte now has its own label `CharacterNBaseCount`, as in the map, and `CharacterNTiles` starts at the tiles. Operands changed accordingly (`+1` dropped, reaction offsets reduced by one).
- Split regions: the first block of each split group (palettes, tile lists, attribute layouts, setup text, response prefixes) now says which screen it serves, so the region summary fits the region alone.
- 30 review units had only a generated line ("Shared branch target...", "Part of the parallel pointer tables...", "Continues ..."); each now has a real summary.
- Screen text: 121 string lines were written as quoted text through a character map and the `HighEnd` macro. The archive recipe cannot carry new string literals, so each string is now an `.incbin` slice of the image, as in the baseline, with its wording in a short comment. Macro and character map were removed; the codes are listed once in `game.asm`. The iNES header is an `.incbin` too.

## Corrections carried from redirect and disassembly round 2
`CheckResponse` (any alternative is accepted alone; lower-case letters match any typed letter or digit), `DrawCategoryTitle`/`BoardFrame` (`$7E` = $51, the letter Q; `$3E` matches nothing; counts of affected names), `SetupWagerEntry` (half of $1100 is $580), `TxtTicker` glyphs, `DrawPodiumEdgeTiles`, `CharacterChanged`/`DrawNewCharacterPrompt`, `TxtMustWagerFromBoard`, poses 9 and 10 of character 6, the phase 1 map notes at `AnimFourStepPoses` and `GlobeLines` (removed), padding comments ("no reference found"), and names starting with "Unused".

## Left as is
- About 950 data rows of plain numbers (tile maps, palettes, pose records, prefix tables, effect steps) are still written out, besides the music streams with note symbols. The recipe check accepts them through numeric character references; see the handoff question.
- 546 plain immediates and the four zero-page compares with `$7E` and `$3E`, as in round 1.

# Editorial audit, round 3

Map pass-003 differs from pass-002 only by five region labels (`LoneReturn`, `JumpToShowClue`, `TxtMustWagerFromBoard`, `VecReturnOnly`, `ReturnOnly`), which the source already used. The round 2 source was carried unchanged; the source was not reread in full.

Rechecked:
- Scaffold: 685 regions with the same offsets, lengths and kinds as pass-002; only the five labels in the phase 1 records differ. Map and source labels now agree.
- Review: all 685 region reviews and 750 units carried by physical range; every unit location is the line of its own label and lies inside its region.
- Non-assembly files in `source/` equal the new `before/` copies.
- `game.asm`: code $66, the P-in-circle sign in the credits, added to the character code list (found by `incbin_text.py` in round 2 redirect).
- `BoardFrame` `@ChooseAmount`: the comment now states the rule (low two bits of the random value 0) instead of "one time in four", which assumed an even spread that was not measured. The matching note in `uncertainties.md` was made precise the same way.

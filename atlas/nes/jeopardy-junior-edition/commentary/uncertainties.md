# Commentary uncertainties

Labels refer to `source/`. Round 2 made no emulator run; the confirmations below come from the round 1 redirect runs (`analysis/handoffs/round-1-redirect.md`).

## Settled since round 1
- `CheckResponse`: the code after `@TryShared` is never entered (now also confirmed at run time with two patched clues); the simple method accepts any one alternative alone, not just the first. The remaining open point is below.
- `DrawCategoryTitle` / `BoardFrame`: `$7E` holds $51 (the letter Q) from `NewGame` on, `$3E` matches no character. Effect counted in redirect: 13 of 416 clue titles miscounted, 6 shifted by one column; 11 board lines shifted.
- `SetupWagerEntry`: the odd-digit halving was observed ($1100 gives $580); the wager never exceeds the score for scores of $10-$30,000.
- Ticker bytes `$B6` and `$B7`: an exclamation mark and a P in a circle, seen on a title frame.
- `DrawPodiumEdgeTiles`: floor stripes in columns 0 and 1, rows 15-19; `CharacterChanged`: set for one frame after YES, seen on screen.
- `TxtMustWagerFromBoard` and the other entries without a caller: no reference, now including pointer words, far calls, indirect jumps and stack dispatch.
- Poses 9 and 10 of character 6: never selected by its reactions.
- The question loaders of banks 2 and 3: byte-identical copies of bank 1's apart from addresses (`analysis/tools/commentary/compare_loaders.py`).

## Behavior that looks like a programming error
- `CheckResponse`: what the unreachable second method was meant to accept. It would need `PhraseGroups` to be counted, and no code does that.
- `ReadEffectStream`: the low period byte goes to the music channel's copy instead of the effect's. The next note overwrites it, so the effect seems to be nil.
- `BoardFrame`: the computer moves down to a lower amount only when the low two bits of its random value are 0 (confirmed with RAM-patched runs in round 2 redirect); it looks as if a step count like the column's was intended. How often that happens in play was not measured: the spread of `RandomB`'s low bits is unknown.

## Purpose inferred, not proven
- `DrawTickerBackdrop` (no caller): the name describes the mechanics only.
- Names of the picture blocks in bank 1 come from tile lists, tile numbers in the maps and one rendered tile sheet. Single tiles were not matched to the screen.
- Pose names follow from the frame logic of `AnimateContestant` and the tables, not from pictures of each pose. Song names follow from the call sites.

## Material without a reference
- Code: `LoneReturn`, `SetInputDelay`, `DrawTickerBackdrop`, `ResetScroll` (entry), `AnimToggleLastPoses`, `JumpToShowClue`, `DrawResponseAndWait` (as an entry), `WriteSweptPeriod`, `LoadFont43Entry`, `VecReturnOnly` with `ReturnOnly`.
- Data: `TxtMustWagerFromBoard`, the pose record between poses 5.1 and 5.4, the last byte of `CharacterTileBases` and of `StripCenterOffsets`, four entries of `NotePeriods`.
- Stream commands without a user: 3, 7-9, 12-14, 16, 17. `CmdLengthPerNote` would loop forever.

"No reference found" means no static operand, table, far call or computed access found by the redirect search; why the entries exist cannot be learned from the ROM.

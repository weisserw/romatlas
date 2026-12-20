# Commentary uncertainties

## No reader or caller found
"Not found" means no pointer, immediate pair, operand or far-call number reaches the item. It does not prove the item is dead.
- Text: `TextLessThanFive` (bank 0). A low-score Daily Double printed `TextWagerBoardValue` instead.
- Data: `UnreadColourBytes` follows the pattern of `BorderPaletteCycle`. `UnreadByteAfterTileBases` ($8E) is unexplained.
- Layouts: `Portrait5_Expression2Unlisted` fits the tile gap for that expression, but the pointer list repeats expression 1. `Portrait1_Expression7` and `Portrait4_Expression7` are in the pointer lists, but no reaction selects them.
- Code: `DrawBorderBottomRow`, `UnreferencedRts`, `UnreferencedSetRepeat`, `ResetScrollZero`, `UnreferencedExprTail`, `UnreferencedJumpClue`, `UnreferencedPrintResponse`, `LoadMainFont`, and the far entries `FarEmptyEntry` and `FarWriteAttributesSpare`.

## Names and intent that are inferred
- Songs and effects are named after where the game starts them. The real tune titles are unknown. Song 6 duplicates song 5 and has no caller.
- "Topic" is this source's name for a pack of 13 categories. The categories in a pack have no common subject.
- The portrait descriptions come from pictures rendered from the ROM. The characters' names, if they had any, are unknown.
- The two compares without effect in `CheckAnswer` match punctuation in `ComputerTypoTiles`. That branches were removed is an inference.
- `PrintCategoryTitle` and `BoardFrame` compare with zero-page `$7E` and `$3E` where `#$7E` and `#$3E` appear intended. The effect is at most one column of centring. Six category titles contain the affected letter Q; none was checked in play.
- No visible effect was found for the `DelayLoop` calls in `PressStartFrame`, `CannotPlayFrame`, `GetReadyFrame` and `ResponseFrameTail`, or for the wait at the start of `AnimateGlobeLetters`.

## Behaviour with limits
- `SoundCmd03_EndTick`: the timing follows from the code. No known stream uses this command, and only 10 of the driver's 26 commands appear in the parsed streams.
- `NextFinalWager` writes two bytes past `FinalPlayerState` after player 3. This was observed in play. The first is `LeadingPlayer`; no later harm was found by reading the code.
- `FormatScore` shows -10,000 as -0. This was observed by setting the score in RAM.
- The scanline count in `WaitSprite0Split` was measured once on the setup screen. The one in `TitleScreenFrame` was calculated from cycle counts.

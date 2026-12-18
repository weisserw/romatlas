# Commentary uncertainties

- **Bank 7 $C24C, three bytes (R1-L1).** Their meaning is unknown. The map lists them as data only through a fallback the user authorized (region 1106); that is not proven classification. They read as "jmp $5800" and exactly fill the gap after NewGame, so leftover code is more likely, but unproven. No reader or caller is known.
- **Unused routines.** The unused question printer and its attribute helpers, UploadLowerHalfTiles_Unused, DrawMetaspriteMirrored_Unused, MoveSplitSprite_Unused and two effect queue entries have no known caller. Their mechanics are read from the code; their intended use is not known.
- **Sound commands 3, 7, 8, 9.** No parsed stream uses them. Command 8 does not advance the stream index, so it would loop if used. The purpose given for command 2 (allow the same effect again) is inferred.
- **Songs 6 and 13.** No request for them was found. "Extra" and "Silence" describe their position and content.
- **SONG_MATCH_WON in AskQuestion.** It is stored in songRequest but no call there plays it.
- **MusNoisePart_Unused.** Very probably the missing noise channel of the car selection tune: it directly follows that song's streams and has the same length, 244 steps. The song table selects a silent stream instead.
- **Extra celebrity portrait.** A complete bearded man, probably an alternative for square 8 because it shares that square's sprite slots. Nothing selects it.
- **Eye changes of the contestant screen.** The expression bit switched by blinkTimer is read as blinking from its timing and the drawn tiles.
- **Write-only variables.** nameEntryUnused, savedLineEnd_Unused and savedTextRow_Unused are stored and never read.
- **Text positions in the prize records.** CopyPrizeText skips them; Australia is stored on the second-line row, possibly an oversight.
- **Redraw request after a contestant's pose change ($ECFF).** The code stores the new pose where the person number belongs, so the host or player 1 is redrawn instead. Calling it a programming slip is an inference; the mechanics are certain.
- **Rendering toggles in EraseOldCharacterTiles ($ED79, $EDAA).** Rendering is enabled and disabled around each PPU control write. No reason was found.

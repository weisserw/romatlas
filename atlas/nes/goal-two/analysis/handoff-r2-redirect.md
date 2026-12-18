# Handoff: round 2 redirect

Phase complete. Attempt r2-a, input pass-003 (byte-identical). ROM, maps, analysis/state.json and commentary are unchanged.
Classified 262160 of 262160 bytes; unknown complement empty. **No classification change is proposed, and no lead remains for disassembly.**
One ready lead remains, R2-L04: commentary edits only. Methods, results and limits: analysis/redirect/r2-a/plan-and-results.md.

## Answers

| Question | Answer | Evidence |
|---|---|---|
| Does a bench exchange move a card to the wrong player? | Yes. Bench rows use card entries 10-13 (team 1) or 21-24 (team 2). In a match an opponent's red card can move to an own player: he vanishes and the sent-off opponent returns | Entries: buttons only. Effect: patched cards and foul, exchange by buttons |
| Does the offside scene fade at once? | Yes. The flag is up at full brightness for 7 frames, then the picture fades | Patched foul bytes; the game ran the scene |
| Does a reset in the knockout rounds start cold? | Yes. Also after opening the password entry screen, and after the cup until the next reset. The group stage is warm | Damaged signature on the password screen: buttons only. Resets: PC set to the reset routine |
| What are the waving figures? | Three thrown objects, two red and white and one blue and white, that shrink as they fly from the fans towards the players | Capture of the loss screen, state patched. What the objects are is not settled |
| Wording of the headings | 1P VS 2P, 2P VS COM, SUPER CUP; the screen data itself has 1P VS COM | Captures, buttons only |
| Does located code select CHR $28-$2B, $3C-$3F or $7E? | Only the leftover CHR viewer, which no located code starts | Static list of all writers; viewer run with patched state |

## Commentary corrections (R2-L04)

Edit commentary/notes, not the rendered source. Also update commentary/uncertainties.md for the settled points.

| Symbol | Correction |
|---|---|
| @SwapRecords (09:B1C1) | "Probably a slip" is confirmed. Add the effect in a match. Harmless before a match, when all cards are 0 |
| UpdateFoulScene (00:8463, note at 00:849D) | Confirmed in a run: 7 frames at full brightness after the flag appears |
| DrawLinesman (00:85A7), LinesmanPartPositions, LinesmanFramePointers, Sprite_LinesmanFrame*_Part* | Not one linesman in four pieces. Part 0 is the linesman, 1 a defender, 2 the passer, 3 the teammate who is offside; the ball is drawn with them. The six frames show the pass, and only frame 5 shows the flag. Rename, for example DrawOffsideScene and Sprite_OffsideFrame*_* |
| FlagFrame ($A9) | Picture number of the whole offside scene, 0 to 5 |
| DrawWavingFigure (05:B2E1), Sprite_WavingFigure0-3, DrawFigureSprite, FigureFrame, UpdateLossScreen | Objects thrown by the fans, loss screen only; no figure and no supporters. Rename, for example DrawThrownObjects |
| Chr68-Chr6B_ResultLetters | These pages also hold the thrown objects |
| TeamSelectHeading_Versus, TeamSelectHeading_Together, SuperCupHeadingTiles (bank C) | They read 1P VS 2P, 2P VS COM and SUPER CUP |
| InitMenu_TeamSelect (0C:8E09) | The screen data already reads 1P VS COM, so that match type needs no new heading |
| WarmStart (0F:FD12), BootSignature, KnockoutLost, InitPasswordScreen (05:B501) | The password entry screen clears $0602 and so damages the signature. It stays damaged after the cup. Only a cold start or a warm start writes it again |
| Chr28-2B, Chr3C-3F, Chr7E | Selected only by UpdateMenu_ChrViewer |
| MatchSplitChrBanks (0E:C7C0) | $FF selects the blank page $7F, not "spare pages" |

## Rejection review

The four entries in analysis/handoff-r1-redirect.md stand, with one change:

| Candidate claim | Decisive evidence | What it rules out | What remains, strongest alternative |
|---|---|---|---|
| CHR pages $28-$2B, $3C-$3F and $7E have a user | logs/chr-writers.txt lists every writer of the bank variables; logs/e23.txt shows the viewer reaching them | Selection in play by located code. Corrects the round 1 statement that no located code selects them | Unused art seen only in a debugging aid. They are images whoever uses them, so no bytes depend on the answer |
| The thrown objects can be named | Captures at 4 times size | Figures or supporters | Cans, rolls or bottles: a guess, so describe the look only |

The round 1 reasons for no hidden routines, no computed jump to the caller-less routines and no reader of 0C:87AF do not depend on anything that changed in round 2.
The round 2 corrections were checked for new questions. They gave the wider reset result and the offside picture above, and no further test with a useful result.

## Next step

Apply R2-L04 in commentary, then the editorial audit. Another full round is not justified.
Gameplay not run: match type 3 (no located selector), a cup shoot-out decided by buttons alone, and a foul or offside caused by buttons alone.

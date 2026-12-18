# Round 2 commentary handoff

Input pass-002; map unchanged, no new checkpoint. Source: commentary/source, reading copy commentary/reading-after.asm.
Result: byte identical; `commentary.py audit` passed with 1690 regions and 2462 units reviewed. The archive recipe accepts the tree (tested in memory, nothing written).

## Carry-over
- The whole previous tree is in analysis/round-2/commentary-pass-001 (moved, checksums compared).
- Fresh baseline from pass-002. 1687 of 1690 regions have the same range; 1240, 1689 and 1690 were reviewed again. 113 units have a new name or summary, 55 of them a new name.

## Corrections from analysis/round-1/redirect-handoff.md
All 12 are applied. Four came out differently or more precisely than proposed:
- 3 (headquarters): cell picture 7 leads to the terrain 6 machine level. The special stages of terrain 7 come from cells with picture 0 in a difficulty group. Level 7 repeats level 0 and no cell leads to it.
- 4 (5:A472): a stale piece of BuriedCannonHidden in bank 2.
- 5 (7:FC32): most likely a BEQ, not a BCS; live code at 6:BC33 has a BEQ with the same operand.
- 10 ($9A/$9B): confirmed; the drum bytes $B0-$BF are unused too.

## The two unexamined places
- 1:9C60: type $34 and its bombs are hitters only and the player is never their target, so they are read as a helper of the player. Static reading only.
- 4:9A27: two-picture flinch from $42, 13 frames per step. No located code sets it. 4:9A51 can never be taken.

## Other defects fixed
- "Final fortress" guns are the battleship of level $0F; "final core" is the rock core of levels $17, $1F and $27.
- Wrong statements: LoadPaletteSet destination, ApplyPitchSlide, sound tick start, StepLife remainder, DrawLifeBar maximum, ChooseTargetMonster order, hex outlines, SceneryMineGate, limb redraw flags, CloseMessageWindow, LoopFlyer.
- Four comments lost because an address had two; the build now stops on that.

## For archive-options.json
Markdown under analysis/round-2: commentary-handoff.md, disassembly-handoff.md and, in commentary-pass-001/, AGENTS.md, progress.md, prompt.md, uncertainties.md, workflow.md.
New in commentary/: editorial-audit.md.

## Leads
No map correction. Optional runtime check: place object $34 in a level and confirm that its bombs hurt enemies and not the player.

## Full proofread (after the first handoff)
All live code of banks 0-4, 6 and 7 was read in order against its comments; bank 5 and the stale tails briefly. Figures per bank: commentary/progress.md. Notes before the edits: analysis/round-2/commentary-proofread/notes-before.
- Renamed: StarfieldPattern to StoryText, DrawNextStoryColumn to DrawNextStoryLetters, DuelWallTiles to DuelBlankWidths, SceneryBonusTally to SceneryLevelTally, shotDelay to shotsLeft, RestartIfAlone to AllowRestart, chanPriority to chanLoopIndex2.
- Behaviour found by reading: the bonus after a level that is followed by a duel is read from a code byte (2:9155, value 32); the special stage step cost is a code byte (3:AD80, value 5); the CAST step clears only one byte per object page (6:BCD3); a saved password does not keep which planet a waiting monster waits for (7:E0A9).
- Optional map lead: 3:BBFD-BC04 (FF 85 A5 0A 0A 0A 0A 0A) lies behind the 192 bytes of MaximumLifeByLevel and could be a Data region of its own. Kind would not change.

Not done: no emulator run in this phase. Open meanings: commentary/uncertainties.md. Audit: commentary/editorial-audit.md.

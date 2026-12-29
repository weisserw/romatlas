# Commentary progress

Status: complete. Round 4, baseline maps/pass-007.json. Editorial audit: commentary/editorial-audit.md.

## Round 4
- Regions: 8,074 reviewed. Routine units: 4,367 reviewed. Pending: 0. Source byte identical.
- Round 3 commentary, notes and tools are kept in analysis/round-3/ (SHA256SUMS).
- Carried by physical range: 7,588 regions have the same text as in round 3, 486 changed and were read again
  (analysis/tools/commentary/round-4-credit.json).
- All corrections of L021 and the optional wording list of analysis/handoffs/round-3-redirect.md are applied.
- New boundaries are named: CoffinPatchTable, OpenCoffinPatch, MoeArmPatchTable, MoeArmServing, MoeArmResting, CaptainWalkFrames,
  DeckCaptainWalkFrames.

### Sprites compared with their pictures
All 31 sprite sets (about 560 frames) were drawn as contact sheets and looked at (analysis/round-4/sheets/). Background patches of
the bonus scenes were drawn as well. The bonus games were also looked at in the emulator. Wrong meanings, now corrected:
- Bonus games: the "door" of the bar is Moe's right arm; the igloo figure is Maggie, walked by the player; the "lamps" of quiz and card
  game are Krusty tokens shown after a win; the quiz "arrow" is a pointing hand; an "opened spot" is an opened coffin.
- China: the "shadow" on the Great Wall is a black cover; the fan makes the ball drop with picture $32 and throws it back otherwise;
  the entrance has a post and a MAP sign; "shuriken" is now a small spinning star.
- Eyes: one eye of Lisa in China, the eyes of Marge and an eye of Lisa at the North Pole.
- Egypt: Lisa's head and body were exchanged; the "club guards" are boulder guards.
- Hollywood: no flying skulls but bats, insects and a ghost; missiles are cannonballs, spinning sticks, fireballs and a running figure;
  token, points, ball, Scratchy and EXIT frames.
- Closing scenes: Krusty's eyes, and the face and hand of the man at the right; a PROFITS chart and two pairs of eyes in the scene of
  Burns; party hats and eyes of Smithers and Burns; a balloon instead of a "floater".

### Comments with counts
164 hand-written comments give counts of frames, steps, lines or pixels (analysis/round-4/count-comments.txt). They include the 63 of
the task. All were read against the code. One new error: fallen Maggie waits 32 frames, not 32 steps. The known one at 02:8499
(15 lines) is corrected. Six were made more exact.

### Self-check
Seed 40417, 50 items (30 routines, 20 tables): 0 wrong. The same worker made the changes, so this is not an independent review.

### How the source is made
Edit analysis/tools/commentary/notes/, purpose.py, datafmt.py or songtext.py, not game.asm. Run `python3 -B build.py --review` there, then
`scripts/commentary.py verify` and `audit` of the toolkit. r4_sheet.py, r4_patch.py and r4_counts.py in analysis/tools/ redo the checks.

---

The rest of this file is the record of round 3. Its numbers and remarks describe that state.

# Round 3 record

Baseline: maps/pass-006.json. The source is byte identical (`commentary.py verify`). Round 2 commentary, notes and tools are kept in
analysis/round-2/ (SHA256SUMS), round 1 in analysis/round-1/.

## State
- Regions: 8,072. Pending: 0 regions, 0 of 4,367 routine units. `editorial_audit` is pending on purpose.
- `naming_issue()` reports nothing. All source locations are valid.
- All corrections of lead L017 are applied.

## Re-check of the hand-written claims
Reason: a reviewer found a wrong claim in 17 of 78 sampled items. Every bank with notes was read again in full, comments and names
beside the instructions and data. Banks without an entry have generated texts only.
"Items" counts names plus notes inside routines in notes/bankXX.txt. "Errors" is the approximate number of wrong or unsupported
claims and names corrected; one wrong generated text counts under the generator below, not per use.

| Bank | Items | of them with comment | Errors | Remaining |
|---|---|---|---|---|
| 00 | 248 | 113 | 28 | none |
| 01 | 231 | 100 | 25 | none |
| 02 | 184 | 76 | 15 | none |
| 03 | 890 | 106 | 14 | none |
| 04 | 347 | 112 | 23 | none |
| 05 | 20 | 10 | 4 | none |
| 06 | 316 | 101 | 16 | none |
| 07 | 279 | 89 | 18 | none |
| 08 | 547 | 127 | 32 | none |
| 09 | 172 | 56 | 16 | none |
| 0A | 11 | 6 | 1 | none |
| 0B | 2 | 2 | 0 | none |
| 10 | 395 | 103 | 24 | none |
| 11 | 351 | 87 | 15 | none |
| 14 | 244 | 101 | 18 | none |
| 15 | 1 | 1 | 2 | none |
| 16 | 108 | 24 | 10 | none |
| 17 | 434 | 107 | 20 | none |
| 1D | 45 | 17 | 1 | none |
| 1E, 1F | 884 | 365 | 26 | none |

Total: 5,709 items (5,533 names, 1,703 of them with a comment, and 176 inner notes), about 308 errors. Also read: 288 purpose lines
(about 25 corrected or removed) and symbols.txt (3 renamed).

Generated text classes that were wrong and are corrected at the source (datafmt.py, songtext.py): 86 animation scripts, 23 sprite
headers, patch sizes, metrics, pointer blocks that named a label of another bank pair, 33 sound effect records, song use of 1, 4, 9.

Error classes searched among siblings: exchanged left/right flip tables, exchanged states and rounds, counts off by one, shown/hidden
polarity, field order of records, names in comments that no longer exist (chkref.py).

Not looked at again: the pictures behind the room and picture descriptions. Their wording comes from the earlier rounds.

## Self-tests (sample.py, population 1,331 routines and 605 tables)
| Seed | Size | Wrong claims |
|---|---|---|
| 20261229 | 70 (42 routines, 28 tables) | 0; one stale generated reader line beside a sampled item was corrected |
| 77003 | 80 (48 routines, 32 tables) | 0 |

These samples were read by the same worker that made the corrections. They are not an independent review.

Three wrong claims were found after the full pass and outside both samples: TestStomp (1F:F0AE), FireChargeShot (16:9E0C, scratch
variables described as offsets) and ReadTileAtPlayer (04:83CF, wrong line on pages 1 and up). The first two had been marked as doubtful;
the third had been passed as correct. After them, callers that fill zero page variables under another name were searched (7 pairs of
caller and routine) and mixed ADC/SBC sequences (23 places, 9 of them read). No further wrong claim was found there, but single errors
of this kind may remain.

## How the source is made
Edit analysis/tools/commentary/notes/, purpose.py, datafmt.py or songtext.py, not game.asm. Run `python3 -B build.py` in
analysis/tools/commentary (`--review` also marks every region as reviewed: only after reading the changes), then
`scripts/commentary.py verify` and `read` of the toolkit. carry.py compares with round 2; the result is in round-3-credit.json.
setnote.py takes edits on standard input (`BB ADDR !` drops all notes of an address).

---
# Round 2 record

Baseline: maps/pass-005.json, 393,232 of 393,232 bytes classified. The source is byte identical (`commentary.py verify`).
The round 1 commentary is kept unchanged in analysis/round-1/commentary/ (checksums in analysis/round-1/SHA256SUMS), its notes and
tools in analysis/round-1/commentary-tools/.

## State
- Regions: 7,942 (3,725 code, 3,814 data, 330 text, 41 padding, 32 CHR). Pending: 0 regions, 0 of 4,271 routine units.
- `editorial_audit` is pending on purpose.
- `naming_issue()` reports nothing. No operand uses a bare RAM or hardware address.

## Review credit
Each region was compared with the round 1 source by physical range (analysis/tools/commentary/carry.py; the result for every region is
in analysis/tools/commentary/round-2-credit.json).

| Credit | Regions | Meaning |
|---|---|---|
| same | 6,429 | Same range and same text. Round 1 credit carried over. |
| part | 313 | A piece of a larger round 1 region with the same text. Credit carried over. |
| changed | 1,200 | Text or boundary changed. Reviewed again. |

The changed regions were reviewed through their differences. In 470 of them only names changed; the list of renames was read as a
list. In most of the rest a purpose line, a note or the wording of a reader line was added. Every other difference was read one by one.

## Corrections applied
- LeaveStage, FinishStage, GoToTally and the two sequences: the MAP sign is the normal exit of a stage.
- HideValleyMapSign and ShowValleyMapSign: the object is the MAP sign of the Valley of the Kings.
- Title menu: START left ($20), PRACTICE right (0). The menu of bonus games is not hidden.
- HiddenNames_Trigger counts ten jumps.
- Operands with a base of table minus one or two are written that way (12 places).
- Boundaries and readers of the drum, envelope, flyer, water colour, room, flyer range, block script and junk wall data.
- The fourth word of a state descriptor repeats the main loop.
- Seven $60 bytes are described as unused RTS by inference. Nothing claims that they ran. 08:84D6 is the least certain.
- Boss defeats, both endings, the pie game, the junk wall, controller 2 and the dedication are stated as seen in the emulator.

## Readability pass
- Wrong meanings corrected: BlockStepSizes, BlockMoveRoutines, ResetSpotIcons, DragonHighest and DragonLowest (were exchanged),
  TestFishLeavesWater and PlayFishLeap (were exchanged with diving), GreenColors and GreyColors (were named after other colours),
  CollideWithTower (two lanes, not three), PairDescriptors in Overlay_EnterGameState, FloeContactWidth, CreditsLineIndents.
- Shared tails of the zone entries, the two walker and flyer families (graveyard and pirate ship), the Sphinx slopes and the wall
  obstacles have names of their own.
- About 170 mechanism notes in 90 routines that had none or few.
- About 300 small tables have a purpose line in front of the list of readers (purpose.py). 48 RAM symbols got a description.

## How the source is made
Edit analysis/tools/commentary/notes/ and purpose.py, not game.asm. Run `python3 build.py --review` in analysis/tools/commentary, then
`scripts/commentary.py verify` and `read` of the toolkit. A hand edit of game.asm is lost at the next build.
`build.py --review` marks every region as reviewed. After an edit run carry.py and carrydiff.py and read what changed.

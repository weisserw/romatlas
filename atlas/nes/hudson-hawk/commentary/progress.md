# Commentary progress

## Current state (round 4)
Finished. All classified source is commented and reviewed, the final audit passed, and the rebuild is byte-identical.
The sections below are history, newest first.

| Item | State |
|---|---|
| Baseline | maps/pass-003.json, SHA-256 13499eda..., 1,612 regions, 0 unknown bytes |
| Master | source/, edited by hand. authoring/build.py is out of date: never run it over source/ |
| Size | 1,556 global labels, 868 local labels, 1,375 review units |
| Open meanings | [uncertainties.md](uncertainties.md) |
| Checks and limits | [editorial-audit.md](editorial-audit.md) |
| Earlier versions | analysis/round-1/commentary/ (round 1) and analysis/round-2/commentary/ (end of round 3; its baseline is pass-002) |

## Archive repair, after round 4
119 source lines were respelled so that the archiver accepts them: quoted text and one binary literal are now hex. No label,
map or review range changed; rebuild and strict audit passed. See [archive-repair.md](archive-repair.md).

## Round 4, rebase onto pass-003
- The commentary directory was copied whole to analysis/round-2/commentary/ and compared by checksum before anything changed.
- The map update changed only labels (769 regions) and evidence text (72). All 1,612 review records were matched by
  offset, length and kind, so all review credit was kept.
- The comments of the 72 regions were compared with their new evidence. The 34 exit lists hold 153 records; a script
  decoded each one and found no conflict with its comment.
- One comment was corrected, at Bank4RoomExits_Room8 in bank4.asm: it called the block an exit list. It is ten zero bytes
  that rooms 8 to 15 share as their empty exit, tile class and object lists. Nothing else in source/ was edited.
- 16 review units named the routine or table before their range, for example AlarmColors for QueueBlackBackground. They now
  name the right one. 11 region summaries and the summaries of 45 music units were brought in line with the source comments.
- source/mapping.json is a tool output: a copy of the baseline map. It and diagnostics.json now come from the new baseline.
  The old mapping.json was the pass-002 map. Never edit it by hand.

## Round 3, full second reading of banks 4 to 7
Status: finished; audit passed. No range remains. Every instruction in the four banks was compared with its comments:
13,643 in all, including the far-call stubs and the per-bank copies of the MMC1 and reset code, which were only skimmed.

| File | Instructions | Read up to | Wrong | Imprecise |
|---|---|---|---|---|
| bank7.asm | 6,887 | end of file | 15 | 13 |
| bank6.asm | 5,460 | end of file | 7 | 2 |
| bank4.asm | 566 | end of file | 1 | 1 |
| bank5.asm | 730 | end of file | 0 | 0 |

The files were read in this order. The table was written once, after the last one.

### Wrong, corrected
Bank 7:
- UpdateBall: BallMoveDelay counts steps of four frames and delays only the sideways moves.
- BounceBallVertically: every 16 bounces add a delay step. A ball that bounces while rising gains speed.
- UpdateSecurityCamera: an alarm sets a fixed step of eight frames; it does not double the speed. All cameras get faster,
  since their own steps take 20 to 40 frames.
- CameraBeamSlope: 0 is a diagonal beam, not a level one.
- TouchGuard: the truncheon hits at the end of the swing, not while raised.
- FinishKnockDown: only a guard turns to face the punch. A gunman gets the player's facing.
- QueueFlashColors and its two tables: the colors go to sprite palettes 0 and 2, none to the background. Tables renamed.
- LadderSnapOffsets: the digits stand for ladders one and two cells wide, not for halves of a cell. Two symbols renamed.
- PunchFrames: eight steps of two frames, not two frames each of wind-up and strike.
- StartJump: the timer value 3 delays gravity by one frame.
- LandOnAwning: the bounce depends on the height of the feet, not on the speed of the hit.
- CheckHorizontalScroll: the camera rests over the middle quarter of the screen, not the middle third.
- ReadControllers: the merged expansion-port bit is never used.
- BallHitPogoJumper: the ball stuns the jumper; he does not fall.
- TouchBomb: state 0 is a rolling bomb, not a resting one.

Bank 6:
- UpdateSafePicture: the picture changes palette, it does not wobble.
- UpdateSpikePole: the direction never changes.
- SwallowerTakePlayer: the player stays visible.
- SpearmanStab: one thrust, not two.
- SpearmanPlanJump: without a landing place he jumps forward, not straight up.
- PlanSpearmanJump: TargetAbove was true for a player below. Now TargetBelow.
- UpdateTennisPlayer: @lowerBall chose the higher ball. Now @higherBall.

Bank 4, and the same note in banks 0 to 3 (41 room headers in all):
- Bit 7 of the sprite CHR byte was said to allow standing up. It marks rooms where low ceilings force a crawl.

### Imprecise, corrected
- Bank 7: ContinueScreen, BounceBallSidewaysWhenHigh, BounceBallVerticallyWhenLow, UpdateClosingGate, TouchBarrier,
  PatrolLimits, CameraFacing, PlayerShaft, GrabLadder, PlayerLookUp, TouchRopeCat, TouchDachshund, TouchSpearman.
- Bank 6: SpearmanPlanJump (stab range), UpdateBrawler.
- Bank 4: InsertHighScore.

Only comments, symbols and local labels changed, plus the names of two tables. Sizes are unchanged: 1,556 global labels,
1,375 review units. Produced: LEAD-010, the same two table names in the map
(resolved in round 4 disassembly).

## Round 3, first pass (input: pass-002 unchanged, LEAD-009)
Status: correction pass finished; audit passed. The full second reading above followed it. No new baseline was prepared and all review credit was kept.

- LEAD-009: all three wrong and six imprecise comments corrected, and both emulator confirmations recorded. None rejected.
  symbols.inc now gives both meanings of ATTR_KEEP_ALIVE. In SlideCrate, @playerOnRight is now @moveToPlayerLeft.
- Also corrected, found by reading the neighboring routines:
  - HoverKnockback and ParachutistKnockback: the second pair is a y speed, not a high byte.
  - ChasePoint: the speed limit is 4 right or down and 5 left or up, and movement happens on even frames only.
  - FlyBullet: the tile test is skipped in sprite tile banks $11 and $1d and above, not in "two artwork sets".
  - UpdateObjects: objects are removed by distance after their own turn, not after all have run.
  - ClearObjectMotion also clears the hit count.
  - UpdateParachuteBomb ignores floors above the row the player was in when the bomb was dropped.
- Only comments and one local label changed. Sizes are as in round 2: 1,556 global labels, 1,375 review units.
- commentary.py audit: passed, byte-identical; verification.json, audit.json and reading-after.asm are current.

## Round 2 (input: pass-002, 1,612 regions, map sha256 afad1671)
Status: readability finished and final editorial audit passed. See [editorial-audit.md](editorial-audit.md).
Open meanings are in [uncertainties.md](uncertainties.md).

- The whole round 1 commentary is kept in analysis/round-1/commentary/.
- A fresh baseline was prepared. 1,562 unchanged regions kept their review by physical range; the 50 split parts got
  new records. 137 of the kept regions have new text because their comment changed.
- **source/ is the master and is edited by hand.** authoring/build.py is stale: never run it over source/.

### Changes
- LEAD-007: all nine corrections applied after checking each against code or data. The reachability items say "no path
  was found in decoded code" instead of the proposed "no path in this ROM".
- LEAD-008: all four items applied. The role of ParachutistUnknownBytes stays unknown.
- Round 1 comments that the code contradicted were corrected. Examples: TouchShockTile and
  SolidMetatileFilterUnused had their conditions reversed, AdjustElevatorSpeed slows down *unless* Up or Down is
  held, and TouchParachuteBomb is deadly for the whole explosion.
- BounceBallSidewaysWhenLow is now BounceBallSidewaysWhenHigh, because it acts only above height $8f.
- Claims such as "Nothing reads it" became "No reader was found".
- More numeric operands use symbols (tile classes, buttons, sounds, player states, banks).

### Size
1,556 global labels, 868 local labels, 567 symbols, 1,375 review units.

### Verification
commentary.py audit: passed, with a byte-identical rebuild (audit.json, verification.json). It refreshed reading-after.asm.

## Round 1
See analysis/round-1/commentary/progress.md.

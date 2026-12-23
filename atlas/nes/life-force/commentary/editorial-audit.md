# Editorial audit

Current baseline: pass-003. The source assembles to the original ROM byte for byte. 131086 bytes are classified by evidence and 2 by a user-authorized fallback, which is not proof: file 82480 (5:8220, `UnreferencedByteBank5`) and file 126845 (7:EF6D, `UnreferencedByteFixedBank`). Their meaning is unknown.

# Round 3 review

## What was read
299 of about 860 routines, spread over all banks, each compared once with its comment and names (list: analysis/evidence/round-3-routines-read.txt):
- 56 drawn at random by bank, with a preference for timing and ObjDrop comments;
- 203 more: every other routine whose comment names a duration, a speed comparison, a bit number or ObjDrop;
- 40 further random routines of at least 12 instructions outside those two groups.

| Bank | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Routines | 6 | 9 | 2 | 8 | 3 | 102 | 92 | 77 |

Comments of about 75 small tables were read too. In very long routines (orbit calculation, map and sprite drawing) mainly the claims of the comment were checked, not every instruction.

## Result
21 places changed: 11 wrong statements, 8 incomplete or unclear ones, 2 bare numbers that now use a name.

| Kind | Where |
|---|---|
| Duration one frame short (6) | AnimateWalker 9, AnimateSurfaceFlyer 9, AnimateLeaper 13, HunterHatchRelease 21; the tables AnimationDelays and RammerFrameTimes |
| Other timing (2) | LeapingFlameFly alternates every 4 frames, not 8; the pause of Stage4BossFire has periods of 14 frames |
| Wrong comparison (2) | PlayerLeave is a fixed 2 pixels per frame, not faster than normal flight; LeaperXSpeeds |
| Label names swapped (1) | GetTurnDirection: the local labels said increase/decrease the wrong way round (now lower/raise); its comment was right |
| Incomplete or unclear (8) | ChooseGunAngle, LeaperJump, WallGrowthDraw, OrbitBallFirstShots, ChoosePlayerFrame, WalkerFire (which bit goes where), DrawHatchPicture (note at the wrong line), the ObjDrop entry in ram.inc |

The one-frame errors share a cause: a timer that is reloaded on a frame of its own, or counted below zero, lasts one frame longer than its value. All such counters in the source were then listed by script and checked. The same was done for frame counters shifted right and for local labels that name a direction. No comment named a wrong ObjDrop bit.

In the 96 random routines there was 1 wrong statement (PlayerLeave), so a few may remain in the roughly 560 routines not read again.

# Round 2 full read (pass-002)

At that time the two bytes were unclassified and named LoneRts5 and LoneRts7.

## What was read
The first samples showed too many mistakes, so the whole source was read instead: code against comments, names and inline notes in banks 0-7, plus ram.inc, constants.inc and game.asm. Of long tables only the heading and the first rows were compared; graphics, maps, music and metasprite bulk data were not checked by value. Everything was judged by reading, apart from the missile result (7:C3C3), which redirect round 2 had confirmed in play.

## Result
About 107 findings in 1412 units, roughly one per 13. They led to changes in about 150 note entries. Most findings were wrong statements; some were misplaced or unclear ones.

| Kind | Examples |
|---|---|
| Direction, side, near/far | WalkerTowardsWall and WalkerAwayFromWall were swapped; the dividing cell divides at a distance, not close by; SwayBoss follows the player further away |
| Axes | AngleToVelocity, QuarterSine, MissileProbePoints, NegateMissileX (now NegateMissileY) |
| Flags and results | UpdateLaser (Z), QueueWallDamage (carry), GetTurnDirection (1 = lower the heading) |
| Counts and values | first extra ship at 10,000 points, the next 30,000 later; web tiles, firing angles, impact frames, core animation |
| Wrong mechanism | RightHalf skips the top row (now SkipTopRow); QueueColouredMessage queues two messages (now QueueTwoMessages); the dragon's tail picture is used; $D0 in the status bar screen is a tile |
| Misleading scratch names | aim mode, bullet kind, X speed, page table pointer, score bytes |
| Bare numbers | object types, buttons, speeds and sprites now use their constants |

Each kind was then looked for in the rest of the text during the full read. The corrections proposed by redirect round 2 were checked against the code and applied. A second look at 30 random routines found nothing new.

## Remaining weaknesses
- One reader, no second opinion. Round 3 checked the timing and ObjDrop comments again.
- Names of enemies, sprites and sounds are our own and rest on behaviour or appearance.
- Many object handlers still use bare numbers for delays, coordinates and ObjDrop bits; the routine comment explains them.
- Suspected slips of the original programmers are listed in uncertainties.md. Whether they were intended is unknown.

# Handoff: round 1, commentary

- Input: checkpoint pass-001. Scope: all source, 247 code and 422 other regions. Remaining ranges: none.
- Verification: `commentary.py verify` byte_identical true after the last edit; reading copy refreshed. The archive recipe was built and rendered from this source.
- review.json: 669 entries and 307 units reviewed. `editorial_audit` left pending; `audit` not run.

## Self-check on the final source
| Check | Count |
|---|---|
| Raw numeric jump or branch targets | 0 of 1,379 |
| Raw memory operands | 0 |
| Code regions without a comment | 0 of 247 |
| Address-like names (tool check) | 0 |
| Numeric immediates left | 552: positions, distances, masks, counts, 0 and 1 |

## Weak points
- States 12, 20 and 21 and most sound commands are explained from code, not from observed play.
- Patterns, tracks and most metasprites refer to one format description; the individual tunes and pictures are not described.
- Bank tails have no recognised structure.
- CHR banks were viewed as tile sheets; individual tiles are not catalogued.

## Correction to the disassembly handoff
START on the main menu begins the level from any choice; only A acts on the selected item.

## Leads for redirect
1. Briefings outside Fun should show no rating name (seen for Tricky 4 only). Check one Taxing and one Mayhem level.
2. AssignDigger probably wastes a digger on lemmings in states above mining. Try a floater and a drowning lemming.
3. Trigger states 12, 20 and 21, and the triggered trap (kind 2), whose handler leaves the draw queue open.
4. Compare explosions on TERRAIN_SOLID and TERRAIN_FRAGILE ground.
Details: commentary/uncertainties.md.

## Resume
Notes and generator: `analysis/scripts/commentary`; steps in commentary/progress.md.

## Second editing pass: long stretches without comments
Scope: the 76 stretches of 35 or more instructions with no comment inside. All were read.
70 now have notes at stage changes and surprising steps; the notes are in
`analysis/scripts/commentary/detail.txt`, which build.py reads. Only comments changed.

Left without a note:
| Stretch | Reason |
|---|---|
| ReadController, CutsceneReadController | One step repeated for eight buttons; the header explains the two data lines and the labels name the buttons |
| FollowGround, search above the feet | One test repeated for seven rows; header and first comment give the rule |
| FetchCollisionMasks | Nine calls whose operands name column and row |
| AssignBasher | Same steps as AssignBlocker, which has the note |
| DrawTextScreenBackground | Six identical row calls; the header gives the pattern |

After the pass 21 runs of 35 or more instructions remain, counted between comments. They include
the six above; the others are the rest of an annotated routine, each a single stage or a repetition.

### Corrected
- RunTitleSequence: START is only tested after the scroll has finished.
- Level songs: seven, not six.
- Password letters: 21 (Y is included), not 20.
- Triggered trap: the draw queue is safe, because AnimateLiquid has already written the end marker
  and both levels with this trap (Fun 16, Mayhem 23) have no other trap. This settles the queue part of lead 3.
- Two comments stood at the wrong instruction (title mask sprites, basher start frame).

### New lead
5. Make a shrugging lemming a builder or basher and watch its tiles while it walks to its starting
   position. AssignMiner and AssignDigger reset the animation, these two do not.

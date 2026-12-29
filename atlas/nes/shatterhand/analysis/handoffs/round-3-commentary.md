# Round 3 commentary handoff

Input: pass-005 (Shatterhand, US). Map, state, ROM and toolkit were not changed.

## Scope
| | count |
|---|---|
| Regions reviewed | 2239 of 2239 |
| Units reviewed | 1807 (1736 with their own text or name, 71 continuations) |
| Text or name changed, re-read | 148 regions (103 code, 20 data, 25 CHR) |
| Code compared with its comment again, no change | 1314 regions |
| Tables and padding of pairs 08 and 0C compared again, no change | 122 regions |
| Carried from round 2, same range and kind | 655 regions (586 data, 62 CHR, 6 padding, 1 text) |

All 1709 routines were read beside their code in this round. review.json has a `round3` field for each region and each routine.
The old commentary is in analysis/round-2/commentary/, checksums in analysis/round-2/commentary.sha256 (check from inside the folder).

## Reading results
| part | routines | with an error |
|---|---|---|
| Random sample | 173 | 8 (4.6%) |
| Banks 00-07, 0E, 0F, read whole after the sample | 1148 | counted by text only: about 55 corrected |
| Pairs 08 and 0C, read whole in the second part | 558 | 21 (3.8%), and 4 tables |

All found errors are corrected. The largest ones of the second part:
- Power punches last until the player has been hurt three times. Punching does not use them up, and no timer is involved (RAM name now PowerPunchHitsLeft).
- The colour that flashes with them is the player's green jacket, not skin or gloves (watched).
- Five game states and a table in bank 0E ($0E:C605 to C6E4) are named after boss rooms, but only the exits to an area's second part use them. Found through their callers in pair 08.
- The pose hitbox adds one when the player faces left, not right.
- A coin can takes no damage from punches; it goes away after its time.
- A player hit in the air keeps left and right. The credits are wiped row by row and do not scroll away (watched).
- $08:849E: the bit that seems meant for the side of a hit is set for every hit. Listed as a likely bug.

The first part corrected, among others, the introduction, the air bubbles, the paths of bosses E and F, the jumping gunner and two wall probes.

## Map sync: commentary/tools/map-sync.json
- 154 entries: 30 new labels, 149 new comments. Each has physical offset, address, old and new label, old and new comment, and reason.
- It holds the 15 earlier name differences, 8 Projectile names that become Shot, and 7 new ones (six in bank 0E, StaffRoll_WipeText at $0C:895C).
- It also holds map comments that were wrong or misleading against the source, found by comparing all map comments with the source texts. Map comments that are only shorter than the source are not listed.
- $06:82E7 is noted there as different on purpose.
- Tried on a scratch copy of the map: all old values match and `map validate` accepts the result. The map itself is untouched.
- The source already uses the new names. After the sync, delete the sentence about Projectile from the @objects header in commentary/tools/notes/files.txt and run `src.py build`; `mapdiff.py` should then show only $06:82E7.

## Verification
- `commentary.py verify` and `audit`: ok, byte_identical true. reading-after.asm is fresh.
- `map validate` on maps/current.json: ok. It equals maps/pass-005.json and analysis/state.json.
- consistency.py: no routine without a comment, no address in a symbol, no comment that names a missing symbol.
- This proves bytes and form, not every explanation.

## Remaining
- Reading does not find everything: the boss-room names in bank 0E passed the first reading. Single wrong statements may remain in every bank.
- Data regions outside pairs 08 and 0C were read only where their text or name was in doubt. Animation scripts were checked by drawing two or three of their pictures.
- About 4,000 plain numbers (animation, tile, speed, timer) and many self-named data regions without their own text.
- Likely game bugs, code without a caller and unclear meanings: commentary/uncertainties.md.

No bound or kind is in doubt. There are no open questions for redirect; the sync list replaces the two earlier ones.

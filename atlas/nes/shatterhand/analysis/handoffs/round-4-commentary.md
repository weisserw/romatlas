# Round 4 commentary handoff

Input: pass-006 (Shatterhand, US). Map, state, ROM and toolkit were not changed.

## Scope
| | count |
|---|---|
| Regions reviewed | 2239 of 2239 |
| Units reviewed | 1807 |
| Text corrected and re-read with the code | 2 regions |
| Carried from round 3, same range and text | 2237 regions |

The source was not read again as a whole in this round; that reading (all 1709 routines) was done in round 3. The carry-over is checked: review.py stops if the name or summary of a carried record differs from round 3.
The old commentary is in analysis/round-3/commentary/, checksums in analysis/round-3/commentary.sha256 (check from inside the folder).

## Corrected
- $08:88F6: the grenade blast stops hostile shots too; with the suit only the punch does.
- $09:A109: map row 4 of area A holds the shaft room of column 1 (room map byte $04:8D27 is $07, the rest of the row is 0).
- Header of objects.asm: the sentence about Projectile in the map is gone.
- A line comparison with the round-3 source shows only these three changes and the hex lines below. The thirteen RAM addresses added to map comments are not needed in the source, which has the symbols.
- uncertainties.md is rewritten for a public reader: limits first, settled items and process notes removed. The list of code without a caller was checked against all references and the recorded runs. Nothing listed was wrong; $08:8756, $08:889C, $0E:C006, C3DB and C3E0 were missing and are added.

## Strings as hex bytes
- The archive recipe rejects string literals in .byte lines that the generated baseline does not have. 113 lines with 138 quoted strings, in fixed-engine, fixed-game-states, game, level-data-and-scripts and stage-effects-and-levels, are now hex bytes, one line per old line.
- 62 lines have a comment with the readable text. In it $5E is a full stop, $7D the copyright sign and $7F a slash, as drawn in the font. The other 51 lines are tile or attribute numbers that only looked like letters and have no text comment.
- The generator (commentary/tools/src.py) writes this form; the list of real words is there.
- analysis/tools/check_archive_recipe.py prints "round trip equal: True files: 17". Nothing was archived.
- Line numbers did not move. All source locations in review.json were checked: each points to its label or to a code or data line.

## Map against source
- 2118 map labels compared: only $06:82E7 differs (map EndingTextRecords, source EndingText_CompanyMarkRows), on purpose.
- All 154 entries of map-sync.json are in the map. 15 of its comments differ there from the list: the two corrections above and the thirteen with RAM addresses.

## Verification
- `commentary.py verify` and `audit`: ok, byte_identical true. reading-after.asm is fresh.
- `store validate` and `map validate`: ok. maps/current.json, maps/pass-006.json, analysis/state.json and commentary/baseline.json are equal.
- consistency.py: no routine without a comment, no address in a symbol. It reports VarA, VarB and IrqSlot, which are short forms in comments and not errors.

## Remaining limits
- Single wrong statements may remain. No sample was taken after the last corrections, so there is no error rate for the final text.
- About 4,000 plain numbers; many data regions without their own comment; data outside bank pairs 08 and 0C read only where in doubt.
- Characters and pictures are named by appearance.
- Likely game bugs, code without a caller and unclear meanings: commentary/uncertainties.md.

## For redirect
No open question. No bound or kind is in doubt, and the map needs no further sync.

## Files
- commentary/tools/map-sync.json is kept unchanged because analysis/disassembly/round-4-sync/make_map_sync.py reads it. Its generator is only in the round-3 copy.
- commentary/tools/check.sh now uses a folder in commentary/scratch instead of /tmp. New: check_open.py.

# Round 3 redirect handoff (attempt r03-a1)

Input: checkpoint pass-002 plus commentary round 3. The ROM, state.json, the maps and commentary/ were not changed.

## Result
- Accuracy sample: 4 of 170 regions have an error, one of them a wrong fact. In code of 20 bytes or more it is 3.0%, against 10.0% in round 2.
- No map proposal. Every byte is classified and no lead is open for structure.
- The meeting scenes, scene $4B and the unread table parts are settled as far as the ROM allows.
- The level select opens without a patch, now confirmed on the toolkit emulator.
- Recommendation: apply the corrections below, then go to the final audit. No further accuracy pass or disassembly pass.

## Accuracy sample
All 170 members of `analysis/evidence/r03-accuracy-sample.json` (19,594 bytes) were judged, none replaced. The correction log of round 3 was opened only after the judgments were written down; none of the four errors appears in it. Intervals are Wilson, 95%.

| Group | Sample | Any error | 95% | Wrong fact | 95% |
|---|---|---|---|---|---|
| Code, 20 bytes or more | 100 | 3 (3.0%) | 1.0 to 8.5% | 1 (1.0%) | 0.2 to 5.4% |
| Code, shorter | 30 | 0 | 0 to 11.4% | 0 | 0 to 11.4% |
| Data and text | 40 | 1 (2.5%) | 0.4 to 12.9% | 0 | 0 to 8.8% |
| All | 170 | 4 (2.4%) | 0.9 to 5.9% | 1 (0.6%) | 0.1 to 3.3% |
| Round 2, code of 20 bytes or more | 120 | 12 (10.0%) | 5.8 to 16.7% | 6 (5.0%) | 2.3 to 10.5% |

Only the first and last rows are comparable. The intervals overlap, and Fisher's exact test gives p = 0.06 for any error and 0.13 for wrong facts. A fall is likely but not proven. The "All" row mixes groups sampled at different rates, so it is not an estimate for the whole source.

Basis: code and comments were read; table extents and text formats were decoded by script; F03 was also run in the helper. Claims about looks and sounds were judged from the code only. GunfightFrames, SoundData and the side columns rest on the round 2 decoding plus a reread of their readers.

Files in `analysis/redirect/r03-a1/`: `sample-verdicts.tsv`, `sample-errors.json`, `verdicts.py`.

## Corrections to apply

| ID | Location | Severity | Now says | Code does | New text |
|---|---|---|---|---|---|
| F01 | 5:9A62 `CastDashPointer` | misleading name | Name says dash | Points to $9AF5 `CastAsString`, the word AS | Rename to `CastAsPointer` |
| F02 | 7:C4C8 `CalcNametableAddress` | unclear | "ProbePlayerTile reads it during the next blank." | No such routine; `ReadProbedTile` (7:F6BC) reads it | "The callers store it, and ReadProbedTile reads that tile during the next blank." |
| F03 | 7:DF12 `DropFallingFigure` | wrong fact | "Let one sprite fall from the player's position until it leaves the bottom of the screen." | Starts after $20 frames, stops when Y reaches $D0, above the bottom edge, then hidden. Last drawn Y in the helper: $CF | "After $20 frames, let one sprite fall from the player's position, one pixel per frame, until its Y reaches $D0, near the bottom of the screen. After that it stays hidden." |
| F04 | symbol `saved_scroll_x` $0414 (b3.txt), used in 3:9142 `UploadShiftedAttributes` | unclear | No comment | Holds two different values in turn | "While the talk screen is copied: scroll position in tiles, rounded to 16 pixels. From UploadShiftedAttributes on: the ppu_scroll_x that CloseMessage restores." |
| G01 | 7:EEC9 `FireBullet` (outside the sample) | unclear | "The bullet starts at the gun and moves in SidewaysBullets." | No such routine | "The bullet starts at the gun and is moved by MoveWalkingBullets." |

F02 and G01 are old routine names left in comments. A script over all comments found no others.

Two entries of `commentary/uncertainties.md` need new text:
- Meeting scenes: "Scenes $27, $28, $34, $35 and $4B cannot be reached through any known path. No exit zone, first-person exit, maze record, restart list, level select entry or fixed exit leads to $27, $34 or $4B; $28 and $35 are entered only from $27 and $34. The meeting scenes have one screen, but their exit zone is at column $FD. That they are leftovers is a guess (lead L-025)."
- Unread table parts: "0:833D and 0:83A3 (64 bytes each) are screen lists of a road with trees, the first under the sky of helicopter scenes $09 and $1B. 2:95B8 (128 bytes) is an underwater panorama with blank parts. 4:BCF8 (4 bytes) is a sprite entry. No record selects them. That they are remains of replaced content is a guess (lead L-024)."

## Structural questions

| Question | Settled | Basis | Still an inference |
|---|---|---|---|
| Scenes $27, $28, $34, $35 | Two separate pairs, $27 to $28 to $17 and $34 to $35 to $36, with no way in. Their exit zones are out of reach, and they are the only meeting scenes without a meeting record | Script over all destination sources (`meeting_scenes.py`) | Leftovers |
| Scene $4B (new) | No way in; exit zone all zero, nothing spawns. The final battle is first-person $69, entered from $4A | Same script | Leftover |
| 0:833D, 0:83A3 | Valid screen lists that draw a coherent road. Five of their strips (73, 74, 78, 79, 7A) occur in no live scene | Script and drawing | Older ground line for the helicopter flight |
| 2:95B8 | Underwater panorama: 52 of its 53 column ids occur in the live underwater panoramas | Script and drawing (`l024_pan3.png`) | Unfinished or replaced |
| 4:BCF8 | Unchanged from round 2 | Round 2 decoding | Extra sprite of the frame before it |

The scene search covers the sources known from the code. It treats every exit zone as usable, so it says which scenes have no entry, not that all the others are reached in normal play.

## Scenarios
- Added: level select without a patch. Toolkit emulator, power-on, no RAM write: Start at frame 2,650 (picture of the eyes), then the button code. The code screen shows 02 and A starts scene $02. With Start at frame 1,200 (story text) the same buttons start the game normally. Helper runs at 100-frame steps agree. The finding is also in `analysis/gameplay.md`.
- No unvisited milestone has a practical shortcut left. "Continue limit" is still marked deferred but is covered by "Continue limit reset". The whole game without patches stays deferred.
- The visits to $27, $28, $34, $35 and $4B in "All 79 side-view scenes" exist only through a patched level select code.

## Lead outcomes
- L-016: stays rejected, now re-derived.
- L-024: stays resolved, with the content identified.
- L-025 (new): scenes without an entry, resolved.
- L-001, L-002 and L-003 stay open for meaning or reachability only; not worked on.

## Rejection review

| Claim | Evidence checked now | Scope of the rejection | Outcome |
|---|---|---|---|
| L-004: 4:80A3 and 4:B1AE have a reader | New search in banks 4 and 7 for absolute operands in the 255 bytes before each block or inside it. Two real reads, 4:B0DF and 4:B0E4, use the state jump table at 4:B0EC, six bytes long. The other two matches are not such reads | Round 2 covered only the start address. Now also indexed reads from nearby. A pointer computed at run time is not excluded | Sound; both stay Data |
| L-015: code inside BIT operands as regions | None new; follows from one decode per byte in the map | A limit of the map format, not of the finding | Sound |
| L-016: 4:AE50 has a spare byte | 2B 19 01 FF FF: address $2B19, count 1, data $FF, terminator $FF; region ends at $AE55 | Complete | Sound |
| L-021: a fourth warship pointer | Pointers read again from 1:9307 (`rejections.py`) | First pointer equals $930D, so the table has three entries | Sound |
| L-024: unread parts belong to live content | All scene and panorama records compared again by script; the frame entry not rerun | Known records only | Sound; stay Data |

No rejection hides unknown bytes. Nothing here blocks a terminal decision.

## Map proposal
None. No useful continuation for disassembly was found.

## Not checked
- The 520 other code regions of 20 bytes or more, 510 shorter ones and 476 other non-code regions. 400 of those 520 were in neither sample. At the measured rate about 16 of the 520 (5 to 44) hold an error, about 5 of them a wrong fact (1 to 28).
- Sounds by ear, and most claims about pictures.
- F03 was run from a patched exit request; it shows mechanics, not natural reachability or hardware behaviour.
- Toolkit issues: none new; TK-001 and TK-002 stand.

## Next
Apply F01 to F04, G01 and the two uncertainty entries, rebuild and verify, then the final audit. Another broad accuracy pass is not worth it: the remaining errors are few, scattered and mostly small.

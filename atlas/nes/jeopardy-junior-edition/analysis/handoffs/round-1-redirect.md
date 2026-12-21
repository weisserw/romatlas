# Handoff: round 1 redirect

Input: checkpoint pass-001, 131,088 bytes classified, 0 unknown. ROM, map, state and source were not changed.
Proposed: 5 bytes change owner, 4 of them from Code to Data. Accepted: 0 so far; the disassembly phase decides.

## Ready leads (details and recipes in `analysis/leads.json`)
| Lead | Range | Change |
|---|---|---|
| R1-L01 | 0:$A4F4-$A4F7 | Code to Data, `AnimFourStepPoses`; the code region before it becomes 12 bytes |
| R1-L02 | 1:$FA7B | belongs to `GlobeLines` (148 bytes); `StripCenterOffsets` starts at $FA7C (9 bytes) |
| R1-L03 | 0:$907D-$908D | split at $9082: `SetInputDelay`, `CheckDirectionRelease` |
| R1-L04 | 0:$B0F1-$B127 | split at $B0F4: `UnusedJumpShowClue`, `PlayDailyDouble` |
| R1-L05 | 0:$B932-$B95A | split at $B935: `DrawResponseAndWait`, `FinishRevealFrame` |
| R1-L06 | whole map | 153 labels to take over from the source (`label-sync.json`) |
| R1-L07 | 0:$C457-$C4B5 | stays Code; note that it cannot be entered |

Point 6 of the commentary handoff needs no change. The cursor block loads tiles $04-$0F, but the cursor objects use only $03-$0C, so the three `BoardSurfaceTiles` tiles in it are never shown as cursors.

## Corrections for the next commentary pass
| Label (bank 0) | Now | Replace with |
|---|---|---|
| `CheckResponse`, comment before `@TryShared`; `uncertainties.md` | simple method "accepts the first alternative alone" | confirmed, but any alternative is accepted alone. Never entered: $C457-$C4B5. Observed at run time with two patched clues |
| `DrawCategoryTitle` (`cmp $7e`, `cmp $3e`), the same code in `BoardFrame`; `uncertainties.md` | bytes "normally hold a tile base and a pointer half, so a line break is usually just counted" | $7E holds `CharacterTileBases+3` = $51, the letter Q, so a Q is not counted. $3E is the high byte of `SoundPtr` and matches no letter. Counting a line break is right, because it is drawn as a space; only a break after a hyphen is counted wrongly |
| the same | effect not stated | clue title: 13 of 416 names are miscounted and 6 move by one column. Board line: 11 names move by one column. The sets are printed by `wagers_titles.py` |
| `SetupWagerEntry` `@HalfOfScore` | derived by hand | confirmed: $1100 gives $580 instead of $550 (patched score). Never more than the score for $10-$30,000 |
| `TxtTicker` | "$B6 and $B7 become tiles $8A and $8B" | $B6 is an exclamation mark, $B7 a P in a circle (after the copyright sign) |
| `DrawPodiumEdgeTiles` | "seem to be the edge of a podium" | floor stripes in columns 0 and 1, rows 15-19, left of the first podium. The first four are the tiles at the right edge of `PodiumTiles`, rows 5-8, so the stripes continue there |
| `CharacterChanged`, `DrawNewCharacterPrompt` | purpose a guess | confirmed: set for one frame after YES; the next frame redraws the character instead of the question text |
| `TxtUnusedMustWager`, entries without a caller | "no reference found" | confirmed, now including pointer words, far calls, indirect jumps and stack dispatch |
| `ReturnWrong`, `PosePointers` | character 6 has two unused pose pointers | confirmed: poses 9 and 10, which its reactions never select |
| `StripCenterOffsets`, comment at the end of `GlobeLines` | byte would belong to an empty line | `DrawCategoryLine` handles a missing second line itself. Remove the note about the phase 1 map once R1-L02 is accepted; the same for `AnimFourStepPoses` and R1-L01 |
| `ReadControllers`, `ClueFrame` | buzz-in rules | confirmed for players 2 and 3 |

"Unused" in label names (`UnusedReturn`, `UnusedJumpShowClue`, `TxtUnusedMustWager`) is stronger than the evidence, but each comment says "no reference found". In the source, "never" is otherwise used for table entries and stream bytes whose index range is known. The padding comments ("unused, filled with $FF") should say "no reference found".

## Open, and why each stops
- What the second half of `CheckResponse` was meant to accept: it would need `PhraseGroups` to be counted, and no code does that. Forcing the value shows mechanics, not intent.
- Why the caller-less entries exist: no evidence in the ROM.
- Stream commands 3, 7-9, 12-14, 16 and 17 occur in no song; a forced run would add nothing to the classification.
- Opcode coverage of the new two- and three-player paths was not recorded (tracing is too slow, TK-002), so no region is proposed for Observed.

## Rejection review
| Candidate | Decisive evidence | What it rules out | Verdict |
|---|---|---|---|
| Code operands into code at $851E, $8BE6, $A68C, $B6A9, $B7AB, $C6CE, $FCCF and 1:$FB1C are hidden tables | the index starts at 1, $20 or $E0, so the first byte read is the table behind the code | data inside these code regions | rejected |
| Five code regions fall into data ($992C, $9F99, $A4CA, $BA10, $E18C) | the value loaded before each branch is constant, or the table has no zero | a missing boundary | rejected |
| $C457-$C4B5 is data or padding | complete decoding, calls to the same helpers, branches stay inside the routine | a kind change | rejected, stays Code |
| Caller-less entries are data | each decodes completely and rejoins live code or returns | a kind change; natural use remains unknown | rejected |
| Tile list 4 shows that 1:$9B7E-$9BAD is picture data | the same bytes are the target of a vector and the live `DrawTitleLogo` | a kind change; the list just copies three tiles too many | rejected |

Another round is justified only to apply these leads and corrections. No further research lead is open.

## Reproducing
Static scripts run as they are. `play_*.py` need snapshots in `scratch/`, which was removed: make `title` about 570 frames after power on, then run `play_setup.py 2` and `3` (writes `b2`, `b3`), `play_two.py` (`clue2`) and `play_three.py`. `play_patched.py B` starts from `final2`, made with the patches in the `computer-wager` scenario.

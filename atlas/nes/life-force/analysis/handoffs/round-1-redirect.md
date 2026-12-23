# Round 1 redirect handoff

**Input:** checkpoint pass-001, commentary gate met. ROM, map, state, commentary source and toolkit were not changed.
**Classified:** 131086 / 131088 bytes. Two bytes are proposed, none accepted yet.

## Proposals for disassembly
**R1-L1 (5:8220, file 82480) and R1-L2 (7:EF6D, file 126845): code, one RTS each.** Static; reachability unknown.
- Both neighbours are code with exact instruction boundaries.
- No branch, call, pointer word or data operand reaches either byte, so the data reading has no reader.
- The idiom is common: 40 of 546 absolute JMPs are followed by $60, and in the other 39 that RTS is a live branch target. RTS followed by RTS occurs three times; the other two are live.
- Three entries without a known caller lie within 25 bytes of 7:EF6D. Banks 5-7 have no other one-byte data island.
- Limits: this is an inference. Split low/high pointer tables were checked only by byte coincidence.
- Recipe: review analysis/redirect/R1-A1-residual-rts (README.md, census.py), then annotate or record the failing constraint.

**R1-L3 (optional, 0 bytes):** split 63 composite tables into 217 parts; list in analysis/redirect/R1-A3-table-splits/splits.json.

## Answers to the commentary questions
Tests ran in the auxiliary emulator with patched state: analysis/redirect/R1-A2-play-tests.
1. Lone $60 bytes: see above.
2. Entries without a caller: no pointer, computed jump or RTS trick reaches them. Sine tables E939, E951, E9A9: no reader. Type $79 state 4: no instruction puts it in that state.
3. Hatch write to $14xx: not reached. All 13 hatches are drawn at rows 1-21; the branch needs row 24 or lower on the screen.
4. Hatch hunters start with headings 0-3 (10 of 10).
5. Type $51: hidden spot that drops a power capsule. 26 of them, all in stage 5.

## Commentary corrections
| Place | Change |
|---|---|
| bank5.asm, comment above `LoneRts5`; bank7.asm, above `LoneRts7` | Only if disassembly accepts: write `rts`, and say "RTS that nothing is known to reach; probably left over" |
| bank5.asm, `DrawHatchPicture`, comment before `@wrapAddress` | Replace "Reason unknown, see uncertainties" with "None of the 13 hatches in stage 6 sits low enough to get here. $14 is decimal 20, so perhaps #20 was written for #$20" |
| bank5.asm, `HatchWreckLeft` | "Seven rows; mostly empty tiles with a broken edge. The last block replaces one tile of the third row" |
| bank5.asm, `HatchWreckRight` | "The mirrored picture, eight rows" becomes "The mirrored picture" (it also has seven) |
| bank6.asm, `HiddenTargetStates`, `HiddenTargetAppear`, `HiddenTargetWait`; bank7.asm type table | Rename to `HiddenCapsule...`. Purpose: "an invisible spot in stage 5 that drops a power capsule when shot" |
| bank6.asm, `BattleshipFlyAway` | "No way into this state was found" becomes "No instruction puts a battleship into this state" |
| bank6.asm, `HunterHatchRelease` | Add "confirmed in play" to the note on headings 0-3 |
| uncertainties.md | Close the items on 5:ADA8, type $51 and the start headings; note that computed pointers to the sine tables were searched for |

commentary/notes holds the same texts and needs the same changes.

## Milestones
Added: stage 1 boss, all stages in loops 2 and 3, endings of loops 1-3. The sixth boss was already visited. No staff credits were seen after any ending. No later-game milestone is known to be missing.

## Not pursued further
- Whether uncalled entries, unread tables and the two bytes are leftovers: the ROM alone cannot show the author's intent.
- 6:AFC9 (one pixel drift), 6:A477, 6:BEBE: the code is clear; only the intention is open.
- Sounds and enemy names: no evidence in the ROM would settle official names.

No classification was rejected in this pass, so no rejection review is included. If disassembly rejects R1-L1 or R1-L2, the review should start from the constraint table in R1-A1.

# Round 2 redirect handoff

Input: pass-003 (Shatterhand, US), 262160/262160 bytes classified. Map, state, commentary, source, ROM and toolkit were not changed. Attempt: analysis/redirect/round-2-review/.

## Result
No bound or kind is wrong. One lead is ready: `r2-label-sync`, labels and comments only. List: analysis/redirect/round-2-review/sync.json.

## 1. Names
Assembling the source with debug information gives 52 differences, not 49. The three CHR blocks $11:A000, $11:B000 and $12:8000 were missing from the list.

- 49 source names are better and should be synced. Each has its check against the code in `check`.
- $06:82E7: keep EndingTextRecords. The region is the whole block; the source label names its first record.
- $0C:8CB1: remove AllocateEffectObject. The byte is a loop head; the routine starts at $0C:8CAF, inside the region before it. The source label @loop is local.
- CHR $11:A000: neither name. Bank $08 is loaded only for the area selection page, so use ChrStageSelectPage in the map and in the source.
- 24 comments change with the names. $0E:DE3E still says four bands. The old names in 98 evidence texts are replaced by rule.
- Dry run in memory: 2,239 regions, 153 changed, map.validate ok. Export and rebuild were not run.

The key cases: metatile bits start at one and are cleared by breaking, so "intact" is right. $7D = $8A is set by the title only and blinks PUSH START. The five-band split sets a band at steps 0-4. State $12 follows Start on the title and never came up after GAME OVER. $02:8BA8 reads the speed's sign, not the facing.

For the commentary: rename ChrPageBorderAndEndings, and correct the texts of BitMasksHighFirst (the index is a metatile id, not a column), IrqFiveBandScroll (the ranking page uses it too) and $06:84D6 (the write reaches StageEventCounter).

## 2. Bug tests
| place | RAM edit | forced result | natural sample |
|---|---|---|---|
| $02:8699 | free ShotType slots set to $AF at the call | RTS goes to $03:B401 instead of $02:81B5; hang | at most 5 of 16 slots, 3,000 frames |
| $06:84D6 | free ShotType slots set to $8B at the call | StageEventCounter $01 becomes $8A, jump into RAM $00A2; hang | at most 4 of 16 slots, 3,000 frames |

Controls without the edit ran normally. The samples themselves used start-position or life edits. They make natural exhaustion unlikely; they do not exclude it.

## 3. $0E:CB50
Yes, it is read past its end. All six bosses do so with pad input only (indexes $24 to $6B). All values except the one at index $4F are nonzero, so these objects are tested for body contact on every second frame, like entries with 1. The bytes from $CB64 on are executed code. Bounds and kind stay.

## 4. Integrity checks
All rerun; counts are in analysis/investigation.md. The only differences from round 1 are the corrected items: four JMP $0000 slots, one always-taken branch at $0E:CCF1, and two new entries without a reference ($02:9F7F, $06:8079, both explained).

## 5. Rejection review
1. Claim: uncalled fragments are code. A clean decode alone would not be enough under evidence-policy.md. Together with it: 225 of 226 memory operands are also used by reachable code, all 93 control targets are instruction starts, and each fragment lies between flow ends. Competing reading: tables; no reader points into them. Decision: code supported, use unproven.
2. Claim: $02:9F7F and 13 other single $60 bytes are returns. The policy does not accept a lone return opcode. Here every one-byte gap behind a flow end holds $60 (14 of 14), and the table base at $9F80 fixes the boundary. Decision: code supported.
3. Claim: null slots are code. The jump-table grid decides, not decoding. Decision: stands.
4. Claim: 557 bytes of offset lists and 21 bytes at $00:9872 are data. No new argument; not repeated. Data is safe, "music" stays an inference.
5. Claim: state $08 is unused. Static only; the runs of this round never showed it. Decision: stands, not proved.
6. Claim: the 20-entry table ends at $CB63. Reads beyond it do not extend it, because those bytes are executed code.

No classification rests only on missing execution, a missing caller or a clean decode.

## Gameplay
- Boss A was beaten without RAM edits: pad input from TEST MODE, 1,819 frames, 7 life left, back to the menu. Input list: fight-0.json. The toolkit flag `artificial` stays false in the replay.
- The stage-specific shop tile of stage $07 was bought (start position, gold and life edited): 30 gold for a life refill, as table $0C:9DF9 says. Round 1's note of a wrong column was wrong; the same position worked with the player's height set again after the warp.
- Not attempted: a whole level without RAM edits. High cost and no expected map gain.
- Shop tiles of stages $01 and $09 were in the same script, but the run hit its time limit before them.

## Next
Apply `r2-label-sync`, adjust the four commentary points above, rebaseline, and run the final checks. Nothing else is open that would change the map. Uncertainties that stay: use of the uncalled code and unreferenced data, and the meanings listed in commentary/uncertainties.md.

# Handoff: round 2, redirect (2026-12-15)

- **Checkpoint:** pass-002 (analysis/state.json sha256 ba7dece3...). Map, state and commentary were not changed.
- **Records:** analysis/redirect/r2-a/ (proposals.json, results.json, scripts, two screenshots); analysis/leads.json (L-2, L-3, L-13, L-16 to L-20 updated, L-21 to L-24 new); analysis/scenarios.json (3 entries added).
- **Proposed:** 107 groups. 113 regions become 411 (21,241 bytes); the map goes from 2,598 to 2,896 regions. Also 38 relabels and 7 comment changes. All regions stay Data; no byte changes kind.
- **Runtime:** five stages, the Condor arena and two portraits. All runs are RAM-patched.

## Proposals for the next disassembly pass
Exact offsets, lengths, labels, kinds and evidence are in r2-a/proposals.json. mkprop.py checks that each group covers its old regions exactly. verify.py applies everything in memory and repeats the checks.

| ID | Range | Change |
|---|---|---|
| Q-01 | 15:$F34F, $F387 | L-16. Two tables of 56 bytes (28 entries each). The handler labels IrqSetupHandlers_n become n-1; the one at $FF72 becomes IrqFirstHandlers_27_FF72 |
| Q-02 | relabels | L-17: PlayerStateHandlers_* to PShotHandlers_* (table and 7 routines). Obj0C_Hit_BE88 to Obj40_Init_BE88. MetaspriteTable_A251 and _A255 to OneSpriteRecords_* |
| Q-03 | 11:$B165 | L-20. Six object lists: 7, 15, 11, 11, 11, 7 bytes |
| Q-04 | map records of stages 6-8 | 12 bytes used + 3 unread |
| Q-05 to Q-07 | 10:$9128, 10:$9998, 12:$8B85 | Merge byte-offset pieces into tables of 18, 48 and 96 bytes |
| Q-08 to Q-10 | 12:$866C, 8:$BEDA, 8:$BF50 | Split: 40 + 3, 2 + 8, 8 + 16 bytes |
| Q-11a to i | 12:$860B, $8711, $9CA2, $9E74 (and its continuation), 13:$B2C4, $B39D, $B3A2, $B42A | Split pointer tables from the records they name: 9 regions become 82 |
| Q-12 | CHR ROM sound area | 65 regions become 169 pieces; 13 of the new ones have no reference |
| Q-13 | 22 overlays in the CHR stream | 137 regions: code, tables, texts. The code stays Data (toolkit limit T-3) |
| Comments | object index of stages 2, 4, 10, 17, 23; 11:$A536, 11:$A556 | Correct row counts; double use of 8 bytes (L-19) |

Labels are keys in the commentary tools. consts.py, config.py, mksource and autoname need the new labels and addresses, mainly for $F34F/$F387, SoundStream, OldSpriteList and RamOverlay names.

## Open leads settled
- **L-13:** stage 10 reads all ten screen words, stage 14 reads both. Stages 2 (7-9) and 17 (1-5) confirmed again. In stage 23, words 1 and 2 were read. Word 3 was not seen; it rests on its valid pointer and the round-1 trace.
- **L-18:** TiltAttributes sets only attribute byte $2BD0. The other seven writes use stale low bytes and went to $2B65, $2BA6, $2B99 and $2B00. No fault is visible, because the table on screen already had attributes $FF there.
- **L-19:** in Rock'n Roll's portrait, 8 blocks take the first 8 tile bytes as attributes. One block (column 6, row 8, ammunition belt) gets palette 3 instead of 2. The border at 11:$A556 stays. Whether the artist wanted this is unknown.

**Method note:** a 6502 indexed read that crosses a page first reads the address $100 lower. A bus trace shows this as a read. Round 1 did not filter it; l13.py does.

## Commentary corrections needed
- **Condor arena** (TiltingTunnel, TiltAttributes, SCROLL_TUNNEL, TiltVar, StageScript, Condor_Init, TiltSetup): the band is the body of the Condor aircraft drawn as background. It is not a tunnel, round part or rotating platform. Add the L-18 result.
- **Screen index of stages 10 and 14:** "reading was not observed" is outdated.
- **uncertainties.md:** close L-16 to L-20 and the extra screen words; state stage 23 word 3 as above.
- **chr.asm, sound format:** a note or rest of length 0 (`$94 $00`) ends a stream. Note counts in effect comments include pieces that are never reached.
- **Merged or split regions:** HudExtraTileRows2/4/6, PowersOfTenLow and FlashColorSets2 disappear. Check the notes of FangBombX, FangSwingTimes and PaletteCycle. Write the Q-11 tables as `.addr` lines.

## Rejection review
The round-1 review stands. Added in this round:

| Claim | Decisive evidence | Strongest competing reading | Verdict |
|---|---|---|---|
| The 17 unreferenced runs or 15 lone RTS should be reopened | The scan of all operands and pointer tables gives no new reference | A computed jump not modelled | Rejected; unchanged |
| Split VolleyTable, StarOffsets, StatusPalettes | Read from one base with byte offsets | Separate records | Rejected |
| Split shared sound envelopes and object-list tails | Two starts use the same bytes on purpose | Two copies cut wrongly | Rejected; cannot split without overlap |
| Cut SpawnArgCounts (80 entries for 76 types) | The last four equal the normal filler value 1; no reader | Unused tail | Kept whole |
| Move the border at 11:$A556 | The 8 bytes are tiles first, attributes by overrun | 40 attribute bytes | Rejected; comment only |
| Overlay code should be Code | The toolkit has no Code view for RAM execution from CHR ROM | - | Not possible now (T-3) |

## Checks and their limits
- After the proposals: full cover of 393,216 bytes, no sound call into the middle of a piece (song loops excepted), and no pointer word or object descriptor that misses a region start. Stage tables and scene records were checked separately with scan3.py.
- Remaining reads inside regions are field offsets (+1, +2 ...) or biased bases, such as $F385.
- Table ends without a loop limit were judged from the code that sets the index. They are not proven.
- The checks ran in memory. The map has not been rebuilt with these proposals.

## Unresolved
- L-5: the 3-4 freeze has only a likely cause.
- Purpose of unread bytes: the Q-04 and Q-08 tails, 13 sound pieces, a 15-byte routine at stream $2551 and a $60 at $28AB, plus the leftovers listed in round 1.
- Reachability of the 17 runs and 15 RTS.

## Verdict
One more disassembly pass (Q-01 to Q-13) and the matching commentary update are worth doing. After that, nothing found here justifies another round: the scans are clean, and the unresolved items would not change a border or a kind without new evidence. Finding natural routes through the game would be a separate goal.

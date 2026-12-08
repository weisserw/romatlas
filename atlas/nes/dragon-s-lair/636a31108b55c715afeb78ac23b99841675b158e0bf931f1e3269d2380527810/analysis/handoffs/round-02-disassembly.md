# Round 2 — disassembly handoff

Status: **done; classification complete, ROM not declared complete.** Every byte now has a
structural classification. Commentary for the new and re-split regions and the final editorial
audit are still pending.

## Scope
- Input: pass-001 / commentary-002 map, 96.63% (126,674 / 131,088), 4,414 unknown bytes.
  I used handoff round-01-redirect.md and analysis/redirect/r01-a/proposals.tsv.
- What I did:
  - Verified and applied ready leads L-008..L-016 and L-018..L-024.
  - Upgraded artificial-scenario coverage from R01A-S1 to Observed.
  - Made one bounded gameplay attempt at the level-5 boss (R02-S1).
- Script: traces/round-02/scripts/apply_pass002.py. Exact list of changed regions:
  traces/round-02/changed_regions.tsv.

## Checkpoint and verification
- Checkpoint pass-002: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json.
  Result: ok=true, byte_identical=true, map sha256 ef836d6bf188c707d815f619355f61f2990b5a024f66d4287678b599ea6027f1.
- map.validate returned ok. analysis/state.json is saved and maps/current.json is exported.
- input/game.nes is unchanged (sha256 636a3110...).

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Area | Code | Data | Unknown |
|---|---|---|---|
| header | 0 | 16 | 0 |
| bank 0 | 0 | 16384 | 0 |
| bank 1 | 0 | 16384 | 0 |
| bank 2 | 0 | 16384 | 0 |
| bank 3 | 1583 | 14801 | 0 |
| bank 4 | 9438 | 6946 | 0 |
| bank 5 | 188 | 16196 | 0 |
| bank 6 | 482 | 15902 | 0 |
| bank 7 | 15004 | 1380 | 0 |
| Total | 26695 | 104393 | 0 |

- Regions: 950 in total.
  - Code: 761 regions (504 Observed, 257 Static).
  - Data: 189 regions.
- Execution coverage is a separate metric from classification. 1,072 opcode offsets were added from
  R01A-S1 (artificial warps). This is not evidence of natural reachability.

## Leads
- **Consumed (all verified and applied):**
  - Code:
    - L-008: SndCmd64_GotoPattern, plus the weaker $848B fall-in prefix.
    - L-009: NmiHookTileWriter.
    - L-010: DisableNmi and DeactivateAllActors.
    - L-013: ScriptStepD.
    - L-015: two unlisted level-2 handlers.
  - Data:
    - L-011: BG-object tables (labels BgFrameLo, BgFrameHi).
    - L-012: CHR streams.
    - L-014: step lists (labels StepList_*).
    - L-016: stale code copies at the ends of banks 5 and 6.
    - L-018: bank-0 sprite tiles.
    - L-019: column lists, strips and attributes.
    - L-020: music and sfx data.
    - L-021: screen pieces and attribute rows.
    - L-022: sprite pieces and attribute tables.
    - L-023: animation lists.
    - L-024: $FFF8-$FFF9 filler.
  - Outcomes and recipes are in analysis/leads.json.
- **Weaker items.** These are applied with confidence 0.6-0.7 and evidence that says "position/pattern
  only" (from bank 3 to bank 7):
  - Code: bank 3 $848B-$8491.
  - Data:
    - Bank 4: $83D7, $8F87-$8F88.
    - Bank 5: $8989-$898B, $B669-$B688, $B6C9-$B6E8.
    - Bank 6: $B7C2-$B7E1, $B962-$B981.
    - Stale copies at bank 5 $BFC9-$BFFF and bank 6 $BFE2-$BFFF.
    - Fixed bank $FFF8-$FFF9.

  Revisit any of these if a consumer contradicts it.
- **Produced:** L-025 (open, low priority). Getting the level-5 boss / NmiBank4Hook observed needs
  the position/scroll RAM contract ($06BA/$06BB, camera X). The gain is provenance only.

## Changed regions for commentary
traces/round-02/changed_regions.tsv lists 90 "new" regions and 128 "provenance" regions. The
provenance regions are Static code that was split or upgraded at instruction boundaries.
- Banks touched by the provenance changes:
  - bank 4: $80A5..$9xxx, mostly level-3 and level-5 handlers.
  - fixed bank: $C0D8, $C678-$C75F, $C8BE, $CA0D-$CA48, $D23A, $D36F, $D8ED, $E931/$E951,
    $EAD6/$EAE8, $F9E6, $FA7C/$FA8C.
- The commentary phase should do the following:
  - Regenerate its "before" source from pass-002.
  - Label the new data structures: CHR stream blocks, column lists/strips/attributes, music
    patterns/sfx, screen pieces, BgFrame/BgHitbox tables, SpriteAttrTables, actor
    animation lists.
  - Annotate the new routines.
- Check the new map label names for clashes with commentary NAMES:
  - SndCmd64_GotoPattern, ScriptStepD, Lvl2Event_Unlisted86F8, Lvl2Event_Unlisted870B,
    NmiHookTileWriter, DisableNmi, DeactivateAllActors.
  - BgFrameLo, BgFrameHi.
  - StepList_83D8/89A9/89AE/94B2/9BDA/A545/A54B.

  None of these existed in notes.NAMES when I checked.

## Unresolved questions
- How the unreferenced Static routines are naturally entered: L-008 prefix, L-010, L-013, L-015.
- Owner pieces/states for the generic sub-blocks in banks 5 and 6.
- Level-5 boss and level-5 completion: R02-S1 failed because Dirk dies near X $61 at checkpoint 2
  (traces/round-02/frames/l5_end.png).
- Level-2 completion was not retried.
- 2-player mode (L-006) is still deferred.

## Deferred work
- Commentary for the new and re-split regions, then the final editorial audit and byte-identical
  check before any completion claim.
- Redirect, optional: the L-025 RAM contract, then bounded traced boss and level-2 completion runs.

Toolkit: no toolkit issues found this pass (TK-001..TK-005 from round 1 remain, none blocking;
analysis/toolkit-issues.md).

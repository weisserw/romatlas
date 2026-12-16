# Round 3 disassembly handoff

- Input: pass-003. State was restored with map.load; no classification was lost.
- Output checkpoint: **pass-004**. It includes maps/pass-004.json, generated/pass-004 and
  analysis/pass-004-verification.json. Verification: validate ok, verify ok=true, byte_identical=true;
  map sha256 50f3236a...
- analysis/state.json is saved, and maps/current.json == maps/pass-004.json.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
  - Kinds: Code 29764, Data 90203, Padding 11121, Image 131072. These are unchanged from pass-003
    (0 kind changes).
  - Regions: 706 -> 763.
  - Per-bank table: analysis/progress.md.

## Lead outcomes (analysis/leads.json)
| Lead | Outcome | Map change |
|---|---|---|
| L-016 | verified | region 581 -> B0_HiddenItemCountPtrs 0x048D/58, B0_HiddenItemListPtrs 0x04C7/58, StaleCopy_Bank0 0x0501/6927; 582 relabelled StaleCopy_Bank0Hi (CHR $84F1-$BFFF copy). New consumer evidence: bank-0 CheckHiddenItems reads $847D,x/$84B7,x ($8420/$8432) |
| L-017 | verified | SndCmd_SetTimer $85B0 (0x85C0/32): Static -> Observed (natural, 1965 sound test) |
| L-018 | verified | region 595 -> 0x8B0E/1228, UnrefSndSub1 0x8FDA/36, UnrefSndSub2 0x8FFE/36, UnrefSndSub3 0x9022/22, 0x9038/4056; region 682 -> SoundDataHi 0xA010/1424, UnrefSndStream 0xA5A0/35, 0xA5C3/477 |
| L-019 | verified, narrowed | 32 regions re-checked against replayed fetch sets (traces/round03-cover-s29/s5.json; counts = r02-a). 9 regions Observed in place; 23 split at instruction boundaries into 81 pieces. 2071 B Observed (ARTIFICIAL RAM-patched boss route), 1352 B unfetched stay Static. List: traces/round03-observed-splits.json |

Scripts: tools/r03_cover.py (replay plus fetch-offset dump), tools/r03_observed.py and
tools/r03_annotate.py. Scenario notes were added to S-007 and S-014.

## For commentary (round 3)
- Rewrite the bank-0 notes:
  - Delete "stage data" and "does not match any other bank".
  - B0_UpperData is now StaleCopy_Bank0 + StaleCopy_Bank0Hi: a stale CHR ROM image ($84F1-$BFFF
    = CHR offsets $84F1-$BFFF).
  - Bank 0 is an older build of bank 1. The difference is a 7-byte insertion in bank 1 at $82D3.
  - The 116-byte `.incbin` is now two 58-byte tables.
- Remove "$F6 not observed" from uncertainties.md and the SndCmd_SetTimer note.
- Replace "not reached and may be unused data" with the exact stream framing (UnrefSndSub1-3,
  UnrefSndStream). Say these streams are unreferenced; do not call them dead.
- The L-019 splits add 81 smaller code regions (unlabelled except the original first labels).
  Refresh the unit notes where they say "static only" for the now-Observed (artificial) pieces.

## Blockers / toolkit
None. No new toolkit issues found (analysis/toolkit-issues.md TK-001..TK-004 unchanged).
analysis.conflicts is not served by this build, so it was not used. map.validate and the CLI
`map validate` both report ok. The local bridge is single-client, and long replays take about
5-10 minutes each. No residual has a classification bearing; the round-2 rejection review still holds.

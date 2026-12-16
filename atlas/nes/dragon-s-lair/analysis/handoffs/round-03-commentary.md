# Round 3 — commentary handoff

Status: **done.** Commentary is complete for all currently classified source. The final editorial audit is
still reserved for acceptance.

Map: pass-003, 100.00% classified (131088 / 131088 bytes), 0 unknown. Commentary made no classification
change.

## Baseline and carry-over
- The map changed since commentary-003 (pass-002 → pass-003, provenance only). I copied the whole round-2
  commentary tree to analysis/round-2/commentary/ and checked it with `diff -r` (identical).
- I then prepared a fresh baseline from pass-003 with `commentary.py prepare` (967 scaffold entries).
- Names and notes carry over by bank:address and physical offset through commentary/tools/notes/. The first
  regeneration differed from the round-2 source only in region headers: 53 split or upgraded regions, with
  bytes and labels unchanged. The carried docs on split routines still sit on the same instructions.
- To regenerate, run `python3 commentary/tools/gen_b4.py`, then `annotate.py`, then `gen_review.py`, then
  `commentary.py verify .` and `commentary.py read .`.

## Changes (new notes files 65-68)
- **L-026.** SndCmd64_GotoPattern is now documented as the song loop: every channel of songs 1-7 ends with
  `$64 lo hi`, and a natural run fetched it. Its region note cites R02A-S2.
- **L-027.**
  - Hit_Class28_Table: the +6 index offset applies in level 0, which uses entries 7-11. The index is the
    tile's counter value. I checked this in the code (`ldx CurLevel / bne / adc #6`).
  - Hit_Class28_Special and TileHitCounters: these are per-tile counters. They were seen counting down on
    the level-0 drawbridge planks. At 0 the tile blocks (HitStopFlag and DirkHitFlagsB bit 1). The zero
    branch has not been fetched.
  - $0547: now reads "no reader statically or in a natural trace".
  - Bank-6 links: the header and 05_bankctx now cite the observed reads ($989F, $9997, $BE9C, $BEC5). The
    other links are still marked as assumed.
- **Provenance.** The 39 regions upgraded by L-025 each carry a note: "Execution observed only in the
  artificial L-025 scenarios ...; natural reachability is not shown." The header explains that "Observed"
  headers can include artificial runs.
- **Address-only labels.** All 692 L_xxxx labels and Tbl_E477 are renamed; none remain. About 124 have
  hand-chosen names, for example:
  - Hit_Class28_PairLoop, _TileExhausted, _QueueTileChange
  - DirkCollide_ClassifyHit_Class20
  - GameFrameTasks_NotTask1
  - Reset_WaitVblank1
  - UpdateDaggers_SlotLoop
  - NameEntry_Loop_CheckLeft

  The rest use a systematic Routine_Suffix scheme (_Loop, _WaitNmi, _Return, _If<cond>, _HiByteDone,
  _CompareDone, _AddSignedOffset, _Read/_Set/_Call<sym>, _Join/_Alt). The scheme is explained in the
  source header and in notes/65.
- **Numeric immediates.** 136 lo/hi immediates are now symbolic:
  - Bank-6 rows: StatusAttrRow, TitleAttrs, Credit1/2AttrRows, StatusBarAttrs, PpuRowData, and
    HubWallRows/HubPanelTiles.
  - Actor states: ThiefState, ThiefCompanionState, DirkDeathStateB, DirkEnterState and ActorStateGraph.
  - VramBlockTable, SpriteAttrTables, Hit28Spots*, the option tiles, GoldBigTile and
    OptionsCursorAttrs.
  - 14 bank-4 step lists, and the dagger sprite pieces.

  In addition, 24 joypad masks now use BTN_* constants.
- **Record boundaries.**
  - TextStrings: the table extent is proven as 19 entries, because the first string starts right after
    entry 18.
  - NameEntryGrid, NameEntryCursorOam, ScreenPieceTiles7 (pieces 18-21) and the option value tiles.
  - LevelDesc0-7: level 4 has a null pointer.
  - Hub layout rows and the PpuRowData sub-rows.
  - Hit28SpotsLevel0/Other: 2 and 64 records, each ending with $FFFF.
  - Step lists $871E-$8747, $9332-$934E and $939F-$93AE.
  - DaggerPiecesSet1/2(+Flip) at $AA61-$AAB4. These were described as having "no identified consumer";
    the consumer is UpdateDaggers → Svc_BuildSpritePiece.
  - BuildLeftoverText at $AAB5-$AAC2: the ASCII text "directory not ".
- **review.json**:
  - Scaffold entries: 967 reviewed (Code 778, Data 189).
  - Units: 998 reviewed.
  - editorial_audit: still pending.

## Verification
- `commentary.py verify .`: ok, byte_identical=true. game.asm sha256 is
  10f74f529a714ea8063cc727007869b6ba5a10781358735acd48a02cdfdeb27f.
- `commentary.py read .`: ok. reading-after.asm was refreshed (20770 lines).
- `python3 run.py checkpoint commentary-004`: ok, byte_identical=true. The outputs are
  maps/commentary-004.json and generated/commentary-004, with map sha256 e8a953dc..., identical to pass-003.
- input/game.nes is unchanged (sha256 636a3110...).

## Scope and readability assessment
Covered: **yes.** All classified source has named labels; there are no address-only labels left. Routines
and structures are documented, and the corrections and provenance notes are applied.

Remaining editorial items for the final audit (none block the handoff):
1. About 569 local labels have systematic mechanical names rather than game-meaning names (for example
   `_If<cond>` and `_Join`).
2. About 150 actor-state pointer immediates stay numeric. These are spawn pushes in bank 4 and the Y:X
   spawn arguments. Each one is documented in prose, but the states inside ActorStateGraph are not labelled
   per record.
3. These record internals are still documented by range only: ActorFrameRecords, SpritePieceGfx,
   BgAnimData, the music/sfx streams, the CHR block internals and the level-descriptor sublists
   ($825F-$840F).
4. Two raw RAM operands remain, both commented: the $0547 write and the clear of page $0500.

## Questions for redirect (low priority, provenance/role only)
- **Bank 5 $8989-$898B (physical 84377-84379, reduced confidence 0.6).** Hit28SpotsOther, which is read
  by Hit_Class28_Special, walks 64 4-byte records from $888A and stops at $FFFF at $898A. So $8989 is the
  last byte of record 63 and $898A-$898B is the list terminator. This is consumer evidence for a specific
  role.
  - Suggested check: a static walk is enough. Optionally, run a level-1+ trace for reads.
- **Bank 5 $8878-$887B and $8886-$8889.** These are inside the ScoreDigitColumns region. They look like
  spot records ("68 00 4d 23", "58 00 4b 23") but sit outside both list starts. Are they unused records?
  The label boundary of ScoreDigitColumns may be wrong.
- **StepList_8742.** It has the step-list format, but the immediate-pair scan found no loader.

Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).

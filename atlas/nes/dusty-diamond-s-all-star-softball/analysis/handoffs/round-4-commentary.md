# Round 4 commentary handoff

- Status: COMPLETE (final-acceptance round). Current-source readability done for all
  classified source; fresh byte-identical verification; reading copy refreshed; final
  editorial audit passed.
- Classification (separate, unchanged by commentary): 100.00% (262160 / 262160; 0 unknown),
  checkpoint pass-004 (maps/current.json == maps/pass-004.json == commentary/baseline.json).
- Prior commentary preserved: round 3 in full at analysis/round-3/commentary/ (diff -r identical
  before re-preparation); analysis/round-1/ and analysis/round-2/ untouched. Fresh baseline via
  `commentary.py prepare`; names/comments carried by physical identity (bank + CPU address,
  tools/kb_*.py), review credit by physical range + kind (tools/review.py).

## Verification / audit
- `commentary.py verify`: ok=true, byte_identical=true (commentary/verification.json).
- `commentary.py audit`: ok=true, byte_identical=true, reviewed_regions=1710,
  reviewed_units=2370, editorial_audit=true (commentary/audit.json), first run.
- Reading copy: commentary/reading-after.asm (refreshed by read and by audit).

## Scope
- review.json: 1,710/1,710 reviewed; 1,702 carried (74 re-read because their emitted text
  changed), 8 split/reclassified in pass-004 reviewed anew.
- pass-004 ranges:
  - bank 5 $AE62-$AE9D (0x16E72, Code): commented in place inside LoadBatterLook as the
    evening-substitute fragment; local labels @haveCandidate/@tryCandidate/@compareSlot/
    @nextCandidate. Correction: all exits reach $AE9E (@storeSpecialPlayerId), not $AEA2.
    Reachability unknown (skipped by jmp, no caller); not claimed dead.
  - bank 1: PitcherSpriteTable ($B20F, .word x70 by PitcherId) and PitcherSpriteData; the
    former BatteryPoseTable block split into BatteryPoseTable / BatteryPoseLists /
    BatteryPoseRecords (symbolic .word); the 622-byte remainder 0x6FB1-0x721E is the tail of
    the pose records (last record ends $B20E). DrawBattery operand now PitcherSpriteTable.
  - bank 0: FieldSelectNametable ($B003), DraftNametable ($B403); 0x3813-0x3F52 decoded as
    batting-view screen data (BattingViewMetatiles 176x4, 3 attribute tables, 4 maps) reached
    via ParkScreenTable (.word, split off TeamInitialTiles+14); tiles the block exactly.
    DraftPlayerData (0x2FDC, 55 B) fully laid out.
- Concrete defects fixed in carried material: DrawBigSprite / DrawBatterPieces format
  (position list + parallel tile/attribute list, not "grid"); QueueBlankFace -> RestoreGridFace,
  GridCellAddress -> ReadGridCellAttr, TeamInitialTiles -> InningTiles (tentative);
  BuildBattingViewScreen showed $B0 as the menu alias MenuOpponentShown -> Outs;
  `adc #$03/#$b4` -> #<DraftNametable/#>DraftNametable in 4 routines; PlayerRecordPtrs (70 words)
  / PlayerRecords / TeamNameTiles replace the mechanical QueueTeamNameBatData block; 22 small
  consumer tables with mechanical *Data names now have role names and formats.

## Readability assessment
- Every routine named and commented; no numeric RAM operands; no new undefined symbols in prose.
- Examples: bank1.asm DrawBattery / DrawBigSprite / BatteryPoseTable..PitcherSpriteData;
  bank0.asm BuildBattingViewScreen, ParkScreenTable, BattingViewMetatiles..BattingViewMapPark0,
  NameTilePointer, RestoreGridFace; bank5.asm LoadBatterLook (fragment note), PlayerRecords,
  TeamNameTiles.

## Unresolved meanings (commentary/uncertainties.md)
- Natural reachability of the $AE62 fragment and the *_Unref routines.
- InningTiles = inning numerals (probable); DuelRatingDrops = stamina loss (probable);
  TagOutFlags meanings; terrain property values, rating semantics, sound command set,
  physics/AI formulas (unchanged).

## Remaining gaps
- None for readability. 139 mechanical *_PtrN data labels remain (each states loader and
  consumer); record-level labels inside BatteryPoseRecords / PitcherSpriteData /
  SpecialBatterPieces not added.

## New structural questions
- None. No toolkit issues.

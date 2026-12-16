# Commentary uncertainties (round 4)

Round-1, round-2 and round-3 versions are preserved in analysis/round-1/commentary/,
analysis/round-2/commentary/ and analysis/round-3/commentary/.  Interpretations in source are written tentatively where
they rest on data flow rather than observation.

## Resolved since round 2 (pass-003 and the round-2 redirect)

- Scene-0 handler: $D780 (file 0x1D790) is now Code (`SceneFrame_None`, SceneFrameTable
  entry 0).  Natural execution was not observed (SceneId 0 coincides with NMI off while
  the main loop builds a scene); an artificial SceneId=0 run fetched it.
- bank-4 $9B99 beq -> $9B2E: confirmed as an original off-by-one that cannot be taken
  (the only caller, Fielder_S3_Running, returns before calling MoveAlongVector4 when
  DeferredRequest = REQ_RUNNER0).  Documented at MoveAlongVector4 and emitted as
  MoveVectorNop1-1.
- Word-table extents are now proven and typed: HitPowerTable / HitPowerRowPtrs /
  HitPowerRows (bank 1, row domain 0..7 from RatingSpreadTable) and the batter tables
  of bank 5 (BatterPoseTables, BatterPoseSwingPtrs, BatterLookTable, BatterLookSwingPtrs,
  SpecialBatterTable).  MoveSpeedTable was already exact.

## Resolved since round 3 (round-3 redirect, pass-004)

- bank-5 $AE62-$AE9D (file 0x16E72, 60 B) is Code/Static since pass-004 (L-019).  It is
  commented in place inside LoadBatterLook as the evening-substitute fragment.  Correction:
  round 3 said one branch went to "the tax at $AEA2"; all three exits and the final
  fall-through reach $AE9E (@storeSpecialPlayerId).  Reachability is unknown (no caller,
  skipped by the jmp at $AE5F); not claimed dead.  As written its lineup scan stops at the
  first slot that differs from the candidate, so it only rejects a candidate equal to
  slot 0 - probably an unfinished or abandoned version of the LoadRunnerFromVisitors/Home
  substitution.
- Former bank 0 $B24A "reader not known" block: its head is the tail of
  FieldSelectNametable ($B003, 1 KiB) and the rest DraftNametable ($B403, 1 KiB), both
  CopyNametable1K sources (L-021).  The remainder $B803-$BF42 is the batting-view screen
  data of BuildBattingViewScreen, decoded in commentary only (region kind unchanged):
  BattingViewMetatiles (176 x 4-byte metatiles), three 64-byte attribute tables and four
  240-byte maps, reached through ParkScreenTable (formerly TeamInitialTiles+14); the
  pieces tile the block exactly.  DraftNametable is also read in place for player
  name/face tiles and palette bits (NameTilePointer, PlayerPaletteBits, RestoreGridFace,
  ReadGridCellAttr: the former "+$B403 base" immediates are now #<DraftNametable).
  DraftPlayerData (55 B before it) is fully accounted for: 5 inverted DraftTaken masks,
  10 x 4 Amazons name tiles, 10 Amazons palette bytes.
- Former bank 1 $BAD4 block: part of PitcherSpriteData ($B29B-$BF48) behind
  PitcherSpriteTable ($B20F, 70 words by PitcherId), read by DrawBattery (L-020).  The
  622 bytes $AFA1-$B20E before the table (and the 11-byte block before them) are the
  tail of BatteryPoseRecords, reached from BatteryPoseLists; the last record ends at
  $B20E.
- Corrected round-3 readings found on the way: DrawBigSprite / DrawBatterPieces take a
  (dy, dx) position list plus a parallel (tile, attribute) list (not "grid records");
  QueueBlankFace -> RestoreGridFace (it restores the original cell tiles on undo);
  GridCellAddress -> ReadGridCellAttr; TeamInitialTiles -> InningTiles (indexed by
  HalfInning / 2, probably inning numerals); $B0 in BuildBattingViewScreen is Outs, not
  the menu alias MenuOpponentShown.

## Structural questions for redirect (maps unchanged by commentary)

None new.  Earlier standing items:

1. Unreferenced code with no known caller (Static, reachability unknown; not claimed dead):
   unchanged from round 2 - NmiSplitVariant_Unref, PitchTypeMenu_Unref, the *_Unref math
   and MMC1 helpers (fixed bank); ScoreOneVisitorRun_Unref, SetDraftTakenBit_Unref,
   CallPlayerStatByIndex_Unref (b0); PlaceBallAtStart_Unref, Multiply*_B1_Unref,
   RestoreLaunchVelocity_Unref (b1); MetatileRowPtr_Unref, DrawSignSpritesB2_Unref (b2);
   FielderTargetDirection_Unref, SetFielderTarget_Unref, DominantVectorDirection_Unref,
   CheckCatchZone_Unref (b4); QueueGridDigitsBat/Field_Unref (b5);
   WriteSignBlock2084_Unref, LoadPasswordPalette_Unref, FormationStep9/FormationHandler9,
   Seq1FaceByHalfSwapped_Unref, Seq1DrawMarker_Unref (b6).
2. The nine lone RTS bytes accepted in pass-002 (confidence 0.6) stay commented as
   unreachable trailing returns; revisit if a reader appears.

## Data layouts identified in round 3 (commentary only; region kinds unchanged)

- Park maps (banks 2/3): ParkMapTable/ParkMapTable3 -> per-set 4 x 4 screen and attribute
  lists -> map sets A-F (1 KiB metatile definitions, nine 304-byte screens of 64 attribute
  bytes + 240 metatile numbers, then a 256-byte terrain property table for sets A-E).
  The pointer words tile the area exactly.  Which bank serves which park at run time is
  inferred from the table entries (bank 2 sets A-C for parks 0-2, bank 3 sets D/E for
  parks 3/4; park 5 maps to set A or F depending on the bank), not traced.  The former names TerrainTableA-E pointed at region starts; the real tables are
  TerrainPropsA-E.
- Sound (bank 6): EnvelopeCurves, VolumeScaleTable, 93 SoundRecords and SoundSequences
  ($886E-$9B9A), derived from ApplyEnvelope/StartSoundChannel; the sequence command set
  is still only partly decoded.
- Bank 5 batter drawing: two-level pointer tables; BatterLookSwingPtrs entries all point
  at $80 bytes (empty metasprites), so the "look" draw shows nothing - probably vestigial.
- Data labels created from #<lo/#>hi pointer loads (*_PtrN) now say which routine loads
  them and which routine consumes them; their names stay mechanical.

## Semantic limitations (not blockers)

- Sequence 1 is the home-run celebration (observed only with an artificially forced home
  run): handlers 0-8 walk teammates to a line, handler 9 is probably the batter's trot.
  Start/target point coordinates are not mapped to field positions; the grand-slam pose
  reading of Seq1GrandSlamPose is tentative.
- Scene $0F is an RTS slot nobody requests; PitchTypeMenu_Unref next to it may be an
  older scene-$0F body (same shape as the bank-2 title pitch menu).
- Bank 0 menu sub-modes follow the lineup-menu text order recorded in
  analysis/gameplay.md; pinch-hitter/runner names are tentative.
- Physics/AI comments describe data flow; formulas (rating tables, bounce factors, CPU
  thresholds) are not decoded value by value.  CPU delay tables are indexed by CpuSkill
  (= parks beaten) and shrink for later opponents.
- Terrain property values (TerrainPropsA-E: what each value means for play),
  player-record rating semantics and the sound sequence command format are not decoded.
- Generic data with no identified reader: none of the former two blocks remain (see
  above).  Bank 2 $BFEF is zero padding before the vectors.  Individual records inside
  BatteryPoseRecords, PitcherSpriteData and SpecialBatterPieces are not labelled.
- RAM names added in round 2 for the formerly numeric operands are mechanical (derived
  from their readers/writers); their kb_ram comments say when the meaning is inferred.
  Round-2 corrections of round-1 readings: $05BA/$05BB are the jump height/phase of a
  jumping catch (routine renamed UpdateJumpHeight, state 2 renamed Fielder_S2_Jump, table
  JumpBobDeltas), not the controlled-fielder choice; $05F6 counts visitor runs since the
  CPU's last time-out; $05E6 marks a skipped bottom half; $05EB means "ball was batted".
- Branch labels: hand-named in core paths (the last 13 plain @skip/@join labels were
  renamed in round 3); elsewhere derived from the tested condition
  (e.g. @noA, @lt03, @geTemp3, @ballBelowWallTopNoCarry), from the join point's first
  action (@callX, @storeX) or mechanical (@return/@loop).  Labels after multi-byte
  subtractions without SEC read @borrow/@noBorrow.

## Unknown ranges

None: pass-004 classifies all 262,160 bytes.  The former unknown-range notes were replaced
by explanations of the classified code/data.

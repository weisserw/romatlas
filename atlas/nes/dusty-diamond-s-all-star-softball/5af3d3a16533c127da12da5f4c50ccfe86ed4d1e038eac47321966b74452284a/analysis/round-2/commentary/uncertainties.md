# Commentary uncertainties (round 2)

Round-1 version preserved in analysis/round-1/commentary/uncertainties.md.  Its structural
questions 1-5 were all resolved by pass-002 (scene frames 4/8/9/$0F, sequence-1 and
formation handlers, TensionTunes/PlayerRecordPtrs, MoveSpeedTable/ScriptedFielderPoses,
fixed-bank MMC1 writers are now classified and commented).  Interpretations in source
are written tentatively where they rest on data flow rather than observation.

## Structural questions for redirect (maps unchanged by commentary)

1. Scene-0 frame handler inside data.  SceneFrameTable (fixed $D760, file 0x1D770, 33 B,
   Data/Static) holds 16 code pointers followed by one byte $60 at $D780 (file 0x1D790)
   that entry 0 points to (`SceneFrame_None`).  RunSceneFrame jumps there whenever
   SceneId = 0, so that byte is executed as RTS.  Suggest splitting it off as Code
   (bounded check: any frame with SceneId 0 during a scene change should fetch $D780).
2. Unreferenced code with no known caller (Static, reachability unknown; not claimed dead):
   NmiSplitVariant_Unref $D6BA, PitchTypeMenu_Unref $DAD1, WriteMmc1Control/Prg_Unref
   $E331/$E391, Divide16/Multiply*_Unref $E957-$E9FE (fixed); ScoreOneVisitorRun_Unref
   b0 $95C2, SetDraftTakenBit_Unref $A48B, CallPlayerStatByIndex_Unref $A70C;
   PlaceBallAtStart_Unref, Multiply*_B1_Unref, RestoreLaunchVelocity_Unref (b1);
   MetatileRowPtr_Unref, DrawSignSpritesB2_Unref (b2); FielderTargetDirection_Unref,
   SetFielderTarget_Unref, DominantVectorDirection_Unref, CheckCatchZone_Unref (b4);
   QueueGridDigitsBat/Field_Unref (b5); WriteSignBlock2084_Unref, LoadPasswordPalette_Unref,
   FormationStep9/FormationHandler9, Seq1FaceByHalfSwapped_Unref, Seq1DrawMarker_Unref (b6).
   No action needed unless a caller is found.
3. MoveAlongVector4 (bank 4 $9B95) branches to $9B2E, the high operand byte of the jmp at
   $9B2C (opcode $9B, unofficial).  Emitted as `MoveVectorNop1-1`; taken only when
   DeferredRequest = 3.  Probably an original off-by-one; a bounded runtime check would be
   a play where a runner vector request is pending while slot 4 is processed.
4. The nine lone RTS bytes accepted in pass-002 (confidence 0.6) are commented as
   unreachable trailing returns; revisit if a reader appears.
5. Specific region types: several generic-data blocks are read as word/pointer tables
   (HitPowerTable tail at bank-1 $8C32, BatterSpriteDataA/B/C word tables in bank 5,
   MoveSpeedTable).  Their exact extents are not established.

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
- Terrain property tables A-E (banks 2/3), player-record rating semantics and the sound
  sequence command format are not decoded.
- RAM names added in round 2 for the formerly numeric operands are mechanical (derived
  from their readers/writers); their kb_ram comments say when the meaning is inferred.
  Round-2 corrections of round-1 readings: $05BA/$05BB are the jump height/phase of a
  jumping catch (routine renamed UpdateJumpHeight, state 2 renamed Fielder_S2_Jump, table
  JumpBobDeltas), not the controlled-fielder choice; $05F6 counts visitor runs since the
  CPU's last time-out; $05E6 marks a skipped bottom half; $05EB means "ball was batted".
- Branch labels: hand-named in core paths; elsewhere derived from the tested condition
  (e.g. @noA, @lt03, @geTemp3, @ballBelowWallTopNoCarry), from the join point's first
  action (@callX, @storeX) or mechanical (@return/@loop).  Labels after multi-byte
  subtractions without SEC read @borrow/@noBorrow.

## Unknown ranges

None: pass-002 classifies all 262,160 bytes.  The former unknown-range notes were replaced
by explanations of the classified code/data.

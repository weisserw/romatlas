# Handoff: round 2 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Checkpoint generated/pass-002 is byte-identical ([report](pass-002-verification.json)). Compared with pass-001: 1630 regions are the same,
1002 changed, 10 are new from splits. No kind changed and no byte changed its class.

**Complete list by physical range:** [pass-002-changes.json](pass-002-changes.json). Each entry has offset, CPU address, length, what changed, old and new label,
and old and new evidence. It is made by `python3 scripts/mapdiff.py maps/pass-001.json maps/pass-002.json out.json`.

## Boundaries (carry over by range)

Only these regions were split. The outer ends did not move.

| Start | pass-001 | pass-002 |
|---|---|---|
| A:AA75 | BA_UncalledEnterWorldSelect, 40 bytes | BA_UncalledEnterSceneSelect, 9 bytes; A:AA7E BA_TitleToggleCursor, 31 bytes |
| A:AF37 | BA_TitleScriptPtrs, 24 bytes | BA_TitleScriptTablePtr, 2 bytes; A:AF39 BA_TitleScriptPtrs, 22 bytes |
| B:AAA9 | BB_UncalledScrollPhase3, 38 bytes | BB_UncalledScrollPhase3, 11 bytes; B:AAB4 BB_LockLeftAtScreen, 27 bytes |
| D:AED3 | BD_UncalledJumpTimerInit, 97 bytes | BD_UncalledLandOnGrid, 73 bytes; D:AF1C BD_JumpOutOfWater, 24 bytes |
| E:D369 | BE_SpareJump, 27 bytes | BE_SpareJump, 3 bytes; E:D36C BE_DrawColumnStripLeft, 24 bytes |
| F:E3E5 | BF_LoadAltSpritePalette, 86 bytes | BF_LoadAltSpritePalette, 37 bytes; F:E40A BF_QueueBgPalette, 49 bytes |
| F:EF81 | BF_UncalledAngleVelocityC, 139 bytes | BF_UncalledAngleVelocityC, 11 bytes; F:EF8C BF_SetVelocityFromAngle, 128 bytes |
| F:F065 | BF_UncalledAngleVelocityTable, 243 bytes | BF_UncalledAngleVelocityTable, 74 bytes; F:F0AF BF_AngleToTarget, 169 bytes |
| F:FCA7 | BF_UncalledSub16, 40 bytes | BF_UncalledSub16, 14 bytes; F:FCB5 BF_Multiply8, 26 bytes |
| F:FCCF | BF_UncalledDivide, 261 bytes | BF_UncalledDivide, 34 bytes; F:FCF1 BF_TestCollectedBit, 227 bytes |

A:AF37 is one pointer and an 11-entry table (code A:ABBF-ABD5). In the other nine cases one region held an uncalled or spare entry
and the next routine, which has callers, so its evidence text was wrong for the second part.

## Corrected labels and evidence, banks A to F

| Start | Bytes | Old label | New label |
|---|---|---|---|
| A:AD9E | 2 | BA_TitleFrames | BA_TitleStartledFrames |
| A:AEE7 | 32 | BA_ThrowCurveA | BA_TitleHopCurve |
| A:AF07 | 48 | BA_ThrowCurveB | BA_TitleStartledJumpCurve |
| A:B646 | 2 | BA_MapFlagFrames | BA_MapLakeBirdFrames |
| A:BBCC | 4 | BA_ItemCursorFrames | BA_ItemCarriedAxeFrames |
| B:A8F0 | 38 | BB_StageHandler_58 | BB_StageHandler_58_EggRound |
| B:A964 | 64 | BB_WheelDigitFrames | BB_EggRoundObjectIds |
| B:B9E6 | 6 | BB_SpawnArgs_B9E6 | BB_SpriteViewerObject |
| C:A4E0 | 124 | BC_ScriptOp_18 | BC_ScriptOp_18_KnockedOff |
| C:A6EB | 71 | BC_ScriptOp_5A | BC_ScriptOp_5A_HiddenEgg |
| C:AEFB | 33 | BC_ScriptOp_38 | BC_ScriptOp_38_FairyCompanion |
| C:B541 | 76 | BC_ScriptOp_48 | BC_ScriptOp_48_EggRoundEgg |
| C:B8ED | 123 | BC_ScriptOp_5B | BC_ScriptOp_5B_KeyLift |
| D:A710 | 4 | BD_PlayerFrames_A710 | BD_IdleFramesFootRight |
| D:A714 | 4 | BD_PlayerFrames_A714 | BD_IdleFramesFootLeft |
| D:A718 | 4 | BD_PlayerFrames_A718 | BD_IdleFramesDinosaurRight |
| D:A71C | 4 | BD_PlayerFrames_A71C | BD_IdleFramesDinosaurLeft |
| D:A720 | 4 | BD_PlayerFrames_A720 | BD_IdleFramesLavaRight |
| D:A724 | 4 | BD_PlayerFrames_A724 | BD_IdleFramesLavaLeft |
| D:A728 | 4 | BD_PlayerFrames_A728 | BD_IdleFramesPteranodonRight |
| D:A72C | 4 | BD_PlayerFrames_A72C | BD_IdleFramesPteranodonLeft |
| D:A730 | 4 | BD_PlayerFrames_A730 | BD_IdleFramesElasmosaurusRight |
| D:A734 | 4 | BD_PlayerFrames_A734 | BD_IdleFramesElasmosaurusLeft |
| D:A738 | 4 | BD_PlayerFrames_A738 | BD_WalkFramesFootRight |
| D:A73C | 4 | BD_PlayerFrames_A73C | BD_WalkFramesFootLeft |
| D:A740 | 4 | BD_PlayerFrames_A740 | BD_WalkFramesDinosaurRight |
| D:A744 | 4 | BD_PlayerFrames_A744 | BD_WalkFramesDinosaurLeft |
| D:A748 | 4 | BD_PlayerFrames_A748 | BD_WalkFramesLavaRight |
| D:A74C | 4 | BD_PlayerFrames_A74C | BD_WalkFramesLavaLeft |
| D:A750 | 4 | BD_PlayerFrames_A750 | BD_WalkFramesPteranodonRight |
| D:A754 | 4 | BD_PlayerFrames_A754 | BD_WalkFramesPteranodonLeft |
| D:A758 | 4 | BD_PlayerFrames_A758 | BD_WalkFramesElasmosaurusRight |
| D:A75C | 4 | BD_PlayerFrames_A75C | BD_WalkFramesElasmosaurusLeft |
| D:A788 | 4 | BD_SwimFramesA | BD_PteranodonFlapFramesRight |
| D:A78C | 4 | BD_SwimFramesB | BD_PteranodonFlapFramesLeft |
| D:A8C2 | 100 | BD_SlopeSpeedByTime | BD_WalkSpeedByDistance |
| D:A934 | 9 | BD_SlopeAngleRight | BD_SlopeAngleLeft |
| D:A93D | 9 | BD_SlopeAngleLeft | BD_SlopeAngleRight |
| D:ACA8 | 18 | BD_FlyFrames | BD_TrappedFrames |
| D:AD72 | 59 | BD_UncalledSpawnDismount | BD_UncalledSpawnAirBubble |
| D:B4A0 | 11 | BD_LandingDeltas | BD_JumpApexDeltas |
| D:B4FC | 80 | BD_JumpCurveWater | BD_JumpCurveSpring |
| D:B600 | 1 | BD_Data_B600 | BD_CurveLeadByte |
| D:B80E | 2 | BD_DuckSprites | BD_BlueAttackPose |
| D:B899 | 4 | BD_MountDuckSprites | BD_RedAttackPose |
| D:BA2C | 88 | BD_ThrowCurveA | BD_AxeDropCurve |
| D:BA84 | 64 | BD_ThrowCurveB | BD_AxeBounceCurve |
| D:BB20 | 2 | BD_FireFrames | BD_BlueStrikeFrames |
| D:BB7D | 4 | BD_TailFrames | BD_RedFlameFrames |
| E:DFB9 | 43 | BE_SpawnDismountObject | BE_SpawnMountLostPuff |
| F:E4BF | 1 | BF_Data_E4BF | BF_PaletteLeadByte |
| F:F848 | 12 | BF_DismountFrames | BF_MountingFrames |

Only the evidence changed:

- A:A99D BA_TitleObjectInit (63 bytes)
- A:AF4F BA_TitleScripts (582 bytes)
- B:A89D BB_StageHandler_57 (83 bytes)
- C:A43C BC_ScriptSpawnIds (10 bytes)
- C:ABBC BC_PickupDefs (70 bytes)
- E:C146 BE_StageRecords (2232 bytes)
- E:DB34 BE_InitObjectFromId (231 bytes)

## Label families

| Family | Regions | Change |
|---|---|---|
| Sub_x_addr, JumpTable_addr in A-F | 249 | Reviewed commentary names, with DealEggRound and AnimateLakeBird corrected |
| Fixed entries BX_ApiX_addr_Name | 106 | BX_ plus the commentary name, for example BF_Kernel_PlaySound |
| B9_Seq_addr | 137 | B9_Sequence_05_Pulse1 style, same as commentary |
| B2_ObjDefA/B_nn | 163 | B2_ObjDef_id_Name, with the object id and not the table index |
| B7_ObjScriptA/B, HitA/HitB | 155 | B7_Script_id_Name, B7_DefeatScript_id_Name |
| B8_SpawnList_nn | 92 | Evidence only: stage ids and objects |
| B9_Sound_nn | 27 | Name added (not for 46) and place of use |
| 2:806A B2_ObjBossSprite | 1 | B2_DefeatPoses |
| 2:8010, 2:85EA, 7:801A path | | Evidence: which code reads the pointers |

A record shared by several ids keeps the number of the first id without a name; its evidence lists the ids.

## Notes for commentary

- commentary/tools matches map labels by pattern: the Api pattern in build.py, the renames in scripts_fmt.py and the patterns in notes/families.txt.
  They expect the old labels. Match by offset, or take the old label from pass-002-changes.json. The named records have a suffix that `B7_Script_..` does not match.
- E:DB3F/DB44 and C:A501/A506 read bank 2 (2:8030 and 2:802C/802E). The map has no operand symbols, so corrections C01 and C02 remain to be done in the source.
- BonusNumberIds in the source, B:A964, is a table of object ids. Use the OBJ_ names there.
- Spawn lists 0B and 4B count one entry more than they store. The last entry is read from the start of the next list.
- The remaining corrections concern comments and names in the source. Nothing in corrections.json was found to be wrong.
- Not used as labels: the low confidence names for 00, 28, 2E, 38, A3-A7 and sound 46.

## Open

Same as before: PRG checksum 43E7, the pictures of 28, 2E and 38, and the records without a located reader. No toolkit issues found.

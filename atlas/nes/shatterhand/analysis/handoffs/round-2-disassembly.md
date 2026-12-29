# Round 2 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Current checkpoint: pass-003 (names, see the next section). The range tables below compare pass-001 with pass-002, and some of the names in them were replaced again in pass-003. Both checkpoints: byte_identical true, map.validate ok. commentary/ still describes pass-001.

All 12 leads were applied; outcome and reason per lead are in analysis/leads.json. File offsets below include the 16-byte header. Machine-readable list with all texts: analysis/disassembly/round-2/changes.json.

## Second batch: names (pass-003)
Only labels and comments differ from pass-002; bounds, kinds, provenance, evidence and views are equal (checked by analysis/disassembly/round-2-names/compare.py).

- 1,167 numbered or address-derived labels replaced: 371 DispatchTable_*/Case_* and 796 numbered ones (handlers by type, step or state, sound and music, level and spawn data, scripts, animations, layouts, CHR banks). The ids remain in the comments, except for the CHR banks, whose number follows from the offset.
- 422 labels added to unlabelled regions: 411 from the commentary, 11 for interrupt slots named after their jump target.
- 1,048 comments changed: 980 with the commentary's description, 68 that say which routine the region continues. No "Case n" comment is left; 47 step tables keep "dispatch table" with the dispatcher address because the source has no text for them.
- 120 regions stay without a label: 69 code (parts of a routine that is already named, and single unreached returns), 46 data (inline words and unreferenced sprite layouts), 5 padding.

Names follow commentary/source, so the source already has them, with these exceptions:
| CPU | source name or text | map |
|---|---|---|
| 12 level tables | *_ReplacementMetatiles | *_IntactMetatiles |
| $05:A633 | Screen_IntroPictureColumnA | IntroPicture_ColumnA |
| $0E:C02A | Svc_TestObjectNearPlayer | Svc_LoadObjectHitbox |
| $02:9F7F | LeapSpeedTable starts here | the table starts at $9F80 |
| $03:B5FB | "the object in A" | the object template is in Y |
| $0E:C036-C08F, 11 slots | unnamed | IrqSlot_* |

Old and new name of every region: analysis/tools/commentary_labels.json.

## Changed bounds or kind
| file range | old | new |
|---|---|---|
| 04017-04019 | 04017-04019 02:8007 Data 3 ObjectNullService | 04017-04019 02:8007 Code 3 ObjectNullService |
| 05F8F-05F9F | 05F8F-05F9F 02:9F7F Data 17 BossArcHeights | 05F8F-05F8F 02:9F7F Code 1 (no label)<br>05F90-05F9F 02:9F80 Data 16 LeapSpeedTable |
| 08047-0804C | 08047-0804C 04:8037 Data 6 LevelNullServices | 08047-08049 04:8037 Code 3 LevelNullServiceFirst<br>0804A-0804C 04:803A Code 3 LevelNullServiceSecond |
| 0A762-0A76C | 0A762-0A768 05:A752 Data 7 VramUpdate_18<br>0A769-0A76C 05:A759 Data 4 (no label) | 0A762-0A76C 05:A752 Data 11 VramUpdate_18 |
| 0C01D-0C08B | 0C01D-0C08B 06:800D Data 111 LevelDescriptorsPair6 | 0C01D-0C088 06:800D Data 108 LevelDescriptorsPair6<br>0C089-0C08B 06:8079 Code 3 StageEffect_WallSparkPair |
| 0C2B9-0C47F | 0C2B9-0C2F2 06:82A9 Data 58 EndingTextPointers<br>0C2F3-0C47F 06:82E3 Data 397 EndingTextRecords | 0C2B9-0C2F6 06:82A9 Data 62 EndingTextPointers<br>0C2F7-0C47F 06:82E7 Data 393 EndingTextRecords |
| 1002C-1002E | 1002C-1002E 08:801C Data 3 CollisionNullService | 1002C-1002E 08:801C Code 3 CollisionNullService |
| 12FC1-130D2 | 12FC1-130D2 09:AFB1 Data 274 SpawnGroups_Stage00 | 12FC1-13000 09:AFB1 Data 64 SpawnGroupHeaders_Stage00<br>13001-130D2 09:AFF1 Data 210 SpawnPoints_Stage00 |
| 1350A-135BF | 1350A-135BF 09:B4FA Data 182 SpawnRoomMap_Stage06 | 1350A-13583 09:B4FA Data 122 SpawnRoomMap_Stage06<br>13584-135BF 09:B574 Data 60 SpawnPoints_Stage0A |
| 135C0-13633 | 135C0-13633 09:B5B0 Data 116 SpawnGroups_Stage0A | 135C0-135DF 09:B5B0 Data 32 SpawnGroupHeaders_Stage0A<br>135E0-13633 09:B5D0 Data 84 SpawnPoints_Stage0B |
| 13634-13709 | 13634-13709 09:B624 Data 214 SpawnGroups_Stage0B | 13634-1365B 09:B624 Data 40 SpawnGroupHeaders_Stage0B<br>1365C-13709 09:B64C Data 174 SpawnPoints_Stage04 |
| 1370A-13911 | 1370A-13911 09:B6FA Data 520 SpawnGroups_Stage04 | 1370A-1373D 09:B6FA Data 52 SpawnGroupHeaders_Stage04<br>1373E-13797 09:B72E Data 90 SpawnPoints_Stage05<br>13798-13911 09:B788 Data 378 SpawnPoints_Stage0F |
| 13912-13A41 | 13912-13A41 09:B902 Data 304 SpawnGroups_Stage0F | 13912-13999 09:B902 Data 136 SpawnGroupHeaders_Stage0F<br>1399A-13A41 09:B98A Data 168 SpawnPoints_Stage03 |
| 13A42-13B19 | 13A42-13B19 09:BA32 Data 216 SpawnGroups_Stage03 | 13A42-13A65 09:BA32 Data 36 SpawnGroupHeaders_Stage03<br>13A66-13B19 09:BA56 Data 180 SpawnPoints_Stage09 |
| 13B1A-13B85 | 13B1A-13B85 09:BB0A Data 108 SpawnGroups_Stage09 | 13B1A-13B3D 09:BB0A Data 36 SpawnGroupHeaders_Stage09<br>13B3E-13B85 09:BB2E Data 72 SpawnPoints_Stage02 |
| 13B86-13C63 | 13B86-13C63 09:BB76 Data 222 SpawnGroups_Stage02 | 13B86-13BC1 09:BB76 Data 60 SpawnGroupHeaders_Stage02<br>13BC2-13C63 09:BBB2 Data 162 SpawnPoints_Stage06 |
| 13C64-13D4D | 13C64-13D4D 09:BC54 Data 234 SpawnGroups_Stage06 | 13C64-13C93 09:BC54 Data 48 SpawnGroupHeaders_Stage06<br>13C94-13D4D 09:BC84 Data 186 SpawnPoints_Stage07 |
| 13D4E-13E1B | 13D4E-13E1B 09:BD3E Data 206 SpawnGroups_Stage07 | 13D4E-13D91 09:BD3E Data 68 SpawnGroupHeaders_Stage07<br>13D92-13E1B 09:BD82 Data 138 SpawnPoints_Stage01 |
| 1B913-1B94E | 1B913-1B94E 0D:B903 Data 60 PlayerTerrainProbeOffsets | 1B913-1B942 0D:B903 Data 48 AttackBoxOffsets<br>1B943-1B94E 0D:B933 Data 12 AttackBoxPoses |
| 1CCE5-1CD0B | 1CCE5-1CD0B 0E:CCD5 Code 39 State_AttractSelect | 1CCE5-1CD02 0E:CCD5 Code 30 State_AttractSelect<br>1CD03-1CD06 0E:CCF3 Data 4 AttractIntroStates<br>1CD07-1CD0B 0E:CCF7 Code 5 AttractSelect_StoreState |

Kind changes: Data to Code at $02:8007 (3), $02:9F7F (1), $04:8037 (6), $06:8079 (3), $08:801C (3); Code to Data at $0E:CCF3 (4).

## Same bounds, new map name
| file range | CPU, kind, length, new name | old name |
|---|---|---|
| 040E4-040E9 | 02:80D4 Code 6 ClearHitAge | HideObject |
| 0418F-04194 | 02:817F Code 6 TestObjectArmored | TestObjectHitFlag |
| 0436D-04374 | 02:835D Data 8 BurstPieceVelocities | SplitShotVelocities |
| 0473D-04744 | 02:872D Data 8 SpreadShotSpeeds | SwingOffsets |
| 04F35-04F3E | 02:8F25 Data 10 MineShotVelocities | DiagonalShotVelocities |
| 052D4-052D7 | 02:92C4 Data 4 BlastOffsets | AlternatingFacingBytes |
| 05485-05494 | 02:9475 Data 16 LastBossAttackChoices | AttackDelayTable |
| 055C1-055C4 | 02:95B1 Data 4 AfterimageBlinkAges | AttackStepChoices |
| 0563C-0564D | 02:962C Data 18 BeamShotTypes | BossShotPatternTables |
| 05F49-05F50 | 02:9F39 Data 8 FloorJoltLines | BossAnimationChoices |
| 06B00-06B0E | 03:AAF0 Code 15 SetSpawnPosition | SetSpawnVerticalPosition |
| 07490-0749F | 03:B480 Data 16 StarTilePairs | SpreadProjectileVectors |
| 074FC-07503 | 03:B4EC Data 8 WheelTilePairs | ProjectileTileCycle |
| 078E3-078F2 | 03:B8D3 Code 16 TestShotTerrain | DrawProjectileSprite |
| 07A8A-07A95 | 03:BA7A Data 12 GravityRoomPalettes | ImpactPalettes |
| 07BF0-07BFB | 03:BBE0 Data 12 SparkVelocities | WaveVelocityTables |
| 089DB-08A76 | 04:89CB Data 156 Level_IntactMetatiles_Stage00_08 | Level_ReplacementMetatiles_Stage00_08 |
| 095B7-09636 | 04:95A7 Data 128 Level_IntactMetatiles_Stage0A_0B_0E | Level_ReplacementMetatiles_Stage0A_0B_0E |
| 0A643-0A649 | 05:A633 Data 7 VramUpdate_00 | ScreenScript_32 |
| 0B573-0B638 | 05:B563 Data 198 Level_IntactMetatiles_Stage0F_13 | Level_ReplacementMetatiles_Stage0F_13 |
| 0B639-0B6AE | 05:B629 Data 118 Level_IntactMetatiles_Stage10 | Level_ReplacementMetatiles_Stage10 |
| 0C4CA-0C4D7 | 06:84BA Code 14 SpawnStrikeFlash | SpawnProjectileDownFast |
| 0C4D8-0C4E5 | 06:84C8 Code 14 SpawnArrowAhead | SpawnProjectileDownSlow |
| 0C50B-0C55E | 06:84FB Code 84 SpawnFloatingSpark | SpawnFallingDebris |
| 0C55F-0C5A9 | 06:854F Code 75 SpawnSplittingBall | SpawnForwardProjectile |
| 0C5AA-0C5BE | 06:859A Code 21 SpawnWallSparkPair | SpawnSplitPair |
| 0C5E8-0C637 | 06:85D8 Code 80 SpawnThreeArcingShots | SpawnThreeWayShots |
| 0C638-0C662 | 06:8628 Code 43 SpawnShotRing | SpawnExplosionRing |
| 0C67B-0C68E | 06:866B Data 20 RingShotVelocities | ExplosionVelocityX |
| 0C68F-0C6B6 | 06:867F Data 40 RingShotOffsets | ExplosionOffsets |
| 0D26D-0D2C0 | 06:925D Data 84 Level_IntactMetatiles_Stage04 | Level_ReplacementMetatiles_Stage04 |
| 0D2C1-0D318 | 06:92B1 Data 88 Level_IntactMetatiles_Stage05_11 | Level_ReplacementMetatiles_Stage05_11 |
| 0E10D-0E174 | 07:A0FD Data 104 Level_IntactMetatiles_Stage01 | Level_ReplacementMetatiles_Stage01 |
| 0E175-0E1C6 | 07:A165 Data 82 Level_IntactMetatiles_Stage02_0D | Level_ReplacementMetatiles_Stage02_0D |
| 0F347-0F38E | 07:B337 Data 72 Level_IntactMetatiles_Stage06 | Level_ReplacementMetatiles_Stage06 |
| 0F38F-0F3E9 | 07:B37F Data 91 Level_IntactMetatiles_Stage07_0C | Level_ReplacementMetatiles_Stage07_0C |
| 0FF43-0FF8A | 07:BF33 Data 72 Level_IntactMetatiles_Stage03 | Level_ReplacementMetatiles_Stage03 |
| 0FF8B-1000A | 07:BF7B Data 128 Level_IntactMetatiles_Stage09_12 | Level_ReplacementMetatiles_Stage09_12 |
| 1096C-1096E | 08:895C Data 3 ShotTestRates | ProjectileCollisionMode |
| 11E09-11E19 | 08:9DF9 Code 17 LastBoss_Scene | RunStageTransition |
| 11E44-11E61 | 08:9E34 Code 30 FaceLastBoss | GetBossDistanceX |
| 11E94-11EAB | 08:9E84 Code 24 LastBossScene_Step05 | StageTransition_Step05 |
| 11EAC-11EC4 | 08:9E9C Code 25 LastBossScene_Step06 | StageTransition_Step06 |
| 11EC5-11EF0 | 08:9EB5 Code 44 LastBossScene_Step07 | StageTransition_Step07 |
| 11EF1-11F07 | 08:9EE1 Code 23 LastBossScene_Step08 | StageTransition_Step08 |
| 11F08-11F23 | 08:9EF8 Code 28 LastBossScene_Step09 | StageTransition_Step09 |
| 11F24-11F32 | 08:9F14 Code 15 LastBossScene_Step0A | StageTransition_Step0A |
| 11F33-11F42 | 08:9F23 Code 16 LastBossScene_Step0B | StageTransition_Step0B |
| 11F43-11F5D | 08:9F33 Code 27 LastBossScene_Step0C | StageTransition_Step0C |
| 11F5E-11F73 | 08:9F4E Code 22 LastBossScene_Step0D | StageTransition_Step0D |
| 11F74-11F83 | 08:9F64 Code 16 LastBossScene_Step0E | StageTransition_Step0E |
| 11F84-11FA4 | 08:9F74 Code 33 LastBossScene_Step0F | StageTransition_Step0F |
| 11FA5-11FBC | 08:9F95 Code 24 LastBossScene_Step10 | StageTransition_Step10 |
| 11FBD-11FD3 | 08:9FAD Code 23 LastBossScene_Step11 | StageTransition_Step11 |
| 11FD4-11FE4 | 08:9FC4 Code 17 LastBossScene_Step12 | StageTransition_Step12 |
| 11FE5-12003 | 08:9FD5 Code 31 LastBossScene_Step13 | StageTransition_Step13 |
| 12004-12011 | 08:9FF4 Code 14 LastBossScene_Step14 | StageTransition_Step14 |
| 1206B-120A0 | 09:A05B Code 54 LastBossScene_Step00 | StageTransition_Step00 |
| 120A1-120B5 | 09:A091 Code 21 LastBossScene_Step01 | StageTransition_Step01 |
| 120B6-120CE | 09:A0A6 Code 25 LastBossScene_Step02 | StageTransition_Step02 |
| 120CF-120DF | 09:A0BF Code 17 LastBossScene_Step03 | StageTransition_Step03 |
| 120E0-120E9 | 09:A0D0 Code 10 LastBossScene_Step04 | StageTransition_Step04 |
| 12B4B-12BAE | 09:AB3B Code 100 TryStartWarpOut | TryStartBossExitDropIn |
| 12C4E-12C72 | 09:AC3E Data 37 WarpBeamTables | BossDoorTables |
| 12C8E-12CAA | 09:AC7E Code 29 LoadStageAfterWarp | ReturnRobotToPlayer |
| 130D3-130F2 | 09:B0C3 Data 32 SpawnGroupHeaders_Stage05 | SpawnGroups_Stage05 |
| 13E1C-13E53 | 09:BE0C Data 56 SpawnGroupHeaders_Stage01 | SpawnGroups_Stage01 |
| 18036-18074 | 0C:8026 Code 63 StepAnimation | StepPlayerSuitAnimation |
| 18858-1885C | 0C:8848 Code 5 UpdateStaffRoll | UpdateEndingScene |
| 18887-1889F | 0C:8877 Code 25 StaffRollStep_0D | EndingStep_0D |
| 188A0-188A6 | 0C:8890 Code 7 StaffRollStep_0E | EndingStep_0E |
| 188A7-188AE | 0C:8897 Code 8 StaffRollStep_11 | EndingStep_11 |
| 188AF-188BA | 0C:889F Code 12 StaffRollStep_12 | EndingStep_12 |
| 188BB-188BF | 0C:88AB Code 5 StaffRollStep_14 | EndingStep_14 |
| 188C0-188CE | 0C:88B0 Code 15 StaffRollStep_04 | EndingStep_04 |
| 188CF-188FE | 0C:88BF Code 48 StaffRollStep_03 | EndingStep_03 |
| 188FF-1890B | 0C:88EF Code 13 StaffRollStep_00 | EndingStep_00 |
| 1890C-18919 | 0C:88FC Code 14 StaffRollStep_01 | EndingStep_01 |
| 1891A-18936 | 0C:890A Code 29 StaffRollStep_02 | EndingStep_02 |
| 18937-1893B | 0C:8927 Code 5 StaffRollStep_0C | EndingStep_0C |
| 1893C-18945 | 0C:892C Code 10 StaffRollStep_06 | EndingStep_06 |
| 18946-1896B | 0C:8936 Code 38 StaffRollStep_05 | EndingStep_05 |
| 1896C-1897F | 0C:895C Code 20 StaffRollStep_07 | EndingStep_07 |
| 18980-18990 | 0C:8970 Code 17 StaffRollStep_08 | EndingStep_08 |
| 18991-189D1 | 0C:8981 Code 65 StaffRollStep_09 | EndingStep_09 |
| 189D2-189D6 | 0C:89C2 Code 5 UpdateEndingSkyline | UpdateStaffRoll |
| 18A01-18A0D | 0C:89F1 Code 13 EndingSkylineStep_00 | StaffRollStep_00 |
| 18A0E-18A18 | 0C:89FE Code 11 EndingSkylineStep_01 | StaffRollStep_01 |
| 18A19-18A23 | 0C:8A09 Code 11 EndingSkylineStep_13 | StaffRollStep_13 |
| 18A24-18A2A | 0C:8A14 Code 7 EndingSkylineStep_14 | StaffRollStep_14 |
| 18A2B-18A3D | 0C:8A1B Code 19 EndingSkylineStep_08 | StaffRollStep_08 |
| 18A3E-18A48 | 0C:8A2E Code 11 EndingSkylineStep_12 | StaffRollStep_12 |
| 18A49-18A6C | 0C:8A39 Code 36 EndingSkylineStep_11 | StaffRollStep_11 |
| 18A6D-18A7C | 0C:8A5D Code 16 EndingSkylineStep_0B | StaffRollStep_0B |
| 18A7D-18ACD | 0C:8A6D Code 81 EndingSkylineStep_03 | StaffRollStep_03 |
| 18ACE-18B03 | 0C:8ABE Data 54 SkylineColours | StaffRollPalettes |
| 18B13-18B37 | 0C:8B03 Code 37 SetSkylineSplit | SetCreditsSplit |
| 18B38-18BCD | 0C:8B28 Code 150 DrawOldLogoColumns | DrawStaffRollRow |
| 18BCE-18C51 | 0C:8BBE Data 132 OldLogoTiles | StaffRollLogoRows |
| 18DC5-18DCF | 0C:8DB5 Code 11 FindFreeHostileShot | FindFreePlayerProjectile |
| 19C20-19C67 | 0C:9C10 Data 72 PlayerBrakingTables | PlayerAccelerationTables |
| 19D8B-19DDA | 0C:9D7B Data 80 ShopTileTable | ShopPlatformColumns |
| 19E09-19E1C | 0C:9DF9 Data 20 SpecialShopItems | ShopPlatformKinds |
| 1A6CF-1A6D6 | 0D:A6BF Data 8 RobotHandOffsets | RobotReturnOffsets |
| 1AB66-1AB85 | 0D:AB56 Data 32 FlameSweepCurve | RobotHoverCurve |
| 1AE0B-1AE10 | 0D:ADFB Data 6 RobotAngleLimits | RobotFrameLimits |
| 1B85A-1B87D | 0D:B84A Data 36 PunchFrames | PlayerUpperBodyAnimations |
| 1B9E1-1B9E8 | 0D:B9D1 Data 8 CrateContents | ReverseGravityAnimations |
| 1C0BC-1C0C8 | 0E:C0AC Code 13 UpdateFollowerFromObjects | UpdateBossTailObject |
| 1C0C9-1C0E6 | 0E:C0B9 Code 30 PolarToVelocityFromObjects | PlayerWeaponUpdateThunk |
| 1C6D5-1C6E6 | 0E:C6C5 Data 18 BossRunFrames | BossWarpAnimationTables |
| 1CB05-1CB28 | 0E:CAF5 Code 36 LoadObjectHitbox | TestPlayerAttackOnObject |
| 1DF7B-1DF8B | 0E:DF6B Code 17 DrawAreaBackdrop | DrawAreaNameText |
| 1DF8C-1DF98 | 0E:DF7C Data 13 AreaBackdropScripts | AreaTextScriptIds |
| 1F57B-1F58C | 0F:F56B Code 18 ApplyPaletteNormal | StartFadeIn |
| 1F58D-1F59E | 0F:F57D Code 18 ApplyPaletteBlack | StartFadeFromBlack |

## Same bounds and name, new text

- 04091-04099 02:8081 Code 9 CallStageEffectAt80xx
- 0552D-0552E 02:951D Data 2 (no label)
- 068A4-068A9 03:A894 Data 6 (no label)
- 068D9-068E0 03:A8C9 Data 8 (no label)
- 0690E-06911 03:A8FE Data 4 (no label)
- 06932-06933 03:A922 Data 2 (no label)
- 07609-0760A 03:B5F9 Data 2 (no label)
- 0801D-08040 04:800D Data 36 LevelDescriptorsPair4A
- 130F3-1316B 09:B0E3 Data 121 SpawnRoomMap_Stage04
- 1316C-131E8 09:B15C Data 125 SpawnRoomMap_Stage00
- 131E9-132A8 09:B1D9 Data 192 SpawnRoomMap_Stage08
- 132A9-132F2 09:B299 Data 74 SpawnRoomMap_Stage03
- 132F3-1339B 09:B2E3 Data 169 SpawnRoomMap_Stage0F
- 1339C-13414 09:B38C Data 121 SpawnRoomMap_Stage0A
- 13415-13509 09:B405 Data 245 SpawnRoomMap_Stage01
- 1CD40-1CD41 0E:CD30 Data 2 (no label)
- 1D43A-1D43B 0E:D42A Data 2 (no label)
- 1D50C-1D50D 0E:D4FC Data 2 (no label)
- 1D5CD-1D5CE 0E:D5BD Data 2 (no label)
- 1D609-1D60A 0E:D5F9 Data 2 (no label)
- 1D62E-1D62F 0E:D61E Data 2 (no label)
- 1D66A-1D66B 0E:D65A Data 2 (no label)
- 1D706-1D707 0E:D6F6 Data 2 (no label)
- 1E0B2-1E0B3 0F:E0A2 Data 2 (no label)
- 1E233-1E234 0F:E223 Data 2 (no label)

## To correct in the commentary
Most new names came from the commentary, so its source needs few renames. These points differ from it:
1. GravityRoomPalettes ($03:BA7A): green is normal gravity, blue is reversed gravity, red is the mode in which the player's jumps reverse gravity. The orb code tests for red ($05), so "with the green palette active" at Shot_GravityOrb is wrong too.
2. WarpBeamTables ($09:AC3E): five places ($0040, $0160, $00A0, $01D0, $0100), no unused bytes, and one order of sixteen entries plus $FF.
3. OldLogoTiles ($0C:8BBE): the bank header points at the first row. DrawOldLogoColumns ($0C:8B28) draws 32 by 4 tiles, and nothing in it erases the logo.
4. TestObjectNearPlayer ($0E:CAF5) only loads a hitbox; the map calls it LoadObjectHitbox.
5. New regions need their own text: the 24 spawn header tables and point arrays, AttackBoxPoses, AttractIntroStates, StageEffect_WallSparkPair, the four null slots and the return at $02:9F7F.

## Unresolved
- No caller is known for 648 code bytes and no reader for 578 data bytes. The kind is supported; use is unproven.
- Provenance changed from Static to Observed for 8 regions, from traces recorded in round 1; they are listed in changes.json.
- No concrete classification lead is open.

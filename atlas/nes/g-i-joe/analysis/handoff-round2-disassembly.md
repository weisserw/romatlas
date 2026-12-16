# Handoff: round 2, disassembly (2026-12-15)

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- **Checkpoint:** pass-002 (maps/pass-002.json, generated/pass-002, pass-002-verification.json), byte-identical. analysis/state.json equals maps/current.json; sha256 ba7dece3.
- **Regions:** 2551 before, 2598 now. One byte changed kind: 13:$BFDF, Code to Data.
- **Generator:** analysis/tools/round2.py holds the changed regions; build.py applies them, then loadmap.py. Two builds give the same file.
- **Reasons for every decision:** investigation.md I-8.
- **Not touched:** commentary/. Its before/ directory and its manifest still belong to pass-001-r2.

Addresses are bank:CPU address; S = offset in the CHR stream at file $5A810 (CHR $3A800). Lengths are in parentheses; c = confidence if below 1.0.
Bank 4 is written with $8000 addresses here, but the sound data is mapped at $A000 when it is read: 4:9E00 is $BE00, 4:9F9A is $BF9A, 4:9FEC is $BFEC.

## 1. Regions with new borders (52 old, 99 new)
| Old | New |
|---|---|
| 0:8950 Screen_0_8950 (880) | 0:8950 Screen_0_8950 (256), 0:8A50 Screen_0_8A50 (208), 0:8B20 Screen_0_8B20 (208), 0:8BF0 Screen_0_8BF0 (208) |
| 0:90F8 Palette_0_90F8 (27) | 0:90F8 Palette_0_90F8 (19), 0:910B UnreferencedPaletteSet_0_910B (8) |
| 0:92D6 Screen_0_92D6 (512) | 0:92D6 Screen_0_92D6 (256), 0:93D6 Screen_0_93D6 (256) |
| 0:94D6 Screen_0_94D6 (768) | 0:94D6 Screen_0_94D6 (256), 0:95D6 Screen_0_95D6 (256), 0:96D6 Screen_0_96D6_Unreferenced (256) |
| 1:A881 Screen_0_A881 (384) | 1:A881 Screen_0_A881 (192), 1:A941 Screen_0_A941 (192) |
| 1:BE26 UnusedMapLikeTail_0_BE26 (474) | 1:BE26 Stage24_AltMap (6), 1:BE2C Stage24_AltMap_Attributes (21), 1:BE41 Stage24_AltMap_MetatileTiles (84), 1:BE95 Stage24_AltMap_Screens (4), 1:BE99 Stage24_AltMap_Layout (96), 1:BEF9 Stage24_AltMap_Leftover (7), 1:BF00 CHRUnderlayFiller_1_BF00 (256) |
| 2:92EB Screen_2_92EB (512) | 2:92EB Screen_2_92EB (256), 2:93EB Screen_2_93EB (256) |
| 2:9F8C MapLikeScene_2_9F8C (116) | 2:9F8C Stage20_AltMap (10), 2:9F96 Stage20_AltMap_Screens (4), 2:9F9A Stage20_AltMap_LayoutA (102) |
| 3:A000 MapLikeScene_2_9F8C_tail (432) | 3:A000 Stage20_AltMap_LayoutA_tail (58), 3:A03A Stage20_AltMap_LayoutB (160), 3:A0DA Stage20_AltMap_Attributes (42), 3:A104 Stage20_AltMap_MetatileTiles (168), 3:A1AC Stage20_AltMap_Leftover (4) |
| 3:BC03 Metatiles_2_BC03 (1021) | 3:BC03 Metatiles_2_BC03 (1020), 3:BFFF CHRUnderlayFiller_3_BFFF (1) c=0.9 |
| 4:8882 MapLikeScene_4_8882 (470) | 4:8882 Stage05_AltMap (13), 4:888F Stage05_AltMap_Screens (10), 4:8899 Stage05_AltMap_Layout (192), 4:8959 Stage05_AltMap_Attributes (47), 4:8988 Stage05_AltMap_MetatileTiles (188), 4:8A44 Stage05_AltMap_Leftover (20) |
| 4:9E00 SoundPointerBlock (1), 4:9E01 Table_04_9E01 (2), 4:9E03 Table_04_9E03 (2), 4:9E05 Table_04_9E05 (31) | 4:9E00 SoundPointerBlock (36) |
| 4:9F9A EffectTable (86), 4:9FF0 GraphicsLikeFill_4_BFF0 (16) | 4:9F9A EffectTable (82), 4:9FEC CHRUnderlayFiller_4_BFEC (20) |
| 5:A19E MetaspriteTable_A19E (32) | 5:A19E MetaspriteTable_A19E (24), 5:A1B6 OneSpriteRecords_A1B6 (8) |
| 5:A1C6 Metasprite_A1C6 (26) | 5:A1C6 Metasprite_A1C6 (8), 5:A1CE OldSpriteList_A1CE (9), 5:A1D7 OldSpriteList_A1D7 (9) |
| 5:A1E0 Metasprite_A1E0 (36) | 5:A1E0 OldSpriteList_A1E0 (9), 5:A1E9 OldSpriteList_A1E9 (9), 5:A1F2 OldSpriteList_A1F2 (9), 5:A1FB OldSpriteList_A1FB (9) |
| 5:A588 Metasprite_A588 (21) | 5:A588 Metasprite_A588 (12), 5:A594 Metasprite_A594_Unlisted (9) |
| 5:ACE1 Metasprite_ACE1 (58) | 5:ACE1 Metasprite_ACE1 (24), 5:ACF9 Metasprite_ACF9_Unlisted (34) |
| 5:B3DA Metasprite_B3DA (190) | 5:B3DA Metasprite_B3DA (16), 5:B3EA Metasprite_B3EA (6), 5:B3F0 Metasprite_B3F0 (6), 5:B3F6 Metasprite_B3F6 (9), 5:B3FF Metasprite_B3FF (9), 5:B408 MetaspriteTable_B408_Unreferenced (48), 5:B438 Metasprites_B438_B497 (96) |
| 5:BFDC Metasprite_BFDC (36) | 5:BFDC Metasprite_BFDC (5), 5:BFE1 CHRUnderlayFiller_5_BFE1 (31) |
| 6:8000 ObjectDescriptorTable (1), 6:8001 Table_06_8001 (151) | 6:8000 ObjectDescriptorTable (152) |
| 6:8D14 Metasprite_8D14 (35) | 6:8D14 Metasprite_8D14 (12), 6:8D20 Metasprite_8D20_Unlisted (12), 6:8D2C Metasprite_8D2C_Unlisted (11) |
| 7:BFD1 Table_07_BFD1 (47) | 7:BFD1 DestroPodBoxes (12), 7:BFDD CHRUnderlayFiller_7_BFDD (32), 7:BFFD TailRemnant_BFFD (3) |
| 8:AA90 ItemEffectHandlers_AA90 (1), 8:AA91 Table_08_AA91 (13) | 8:AA90 ItemEffectHandlers_AA90 (14) |
| 8:BF68 Table_08_BF68 (152) | 8:BF68 FangSwingSpeeds (16), 8:BF78 CHRUnderlayFiller_8_BF78 (136) |
| 10:92F6 MissionIntroHandlers_92F6 (1), 10:92F7 Table_10_92F7 (11) | 10:92F6 MissionIntroHandlers_92F6 (12) |
| 11:A1BC PortraitSceneTable (1), 11:A1BD Table_11_A1BD (17) | 11:A1BC PortraitSceneTable (18) |
| 11:A1CE SceneRecord_A1CE (9), 11:A1D7 SceneRecord_A1CE_Palette (3) | 11:A1CE SceneRecord_A1CE (12) |
| 11:A9B3 SceneMetatiles_A9B3 (333) | 11:A9B3 SceneMetatiles_A9B3 (180), 11:AA67 BombWindow_Layout_AA67 (80), 11:AAB7 BombWindow_Attributes_AAB7 (12), 11:AAC3 BombWindow_MetatileTiles_AAC3 (48), 11:AAF3 BombWindow_Leftover_AAF3 (13) |
| 11:BFBD ObjectList_BFBD (67) | 11:BFBD ObjectList_BFBD (7), 11:BFC4 CHRUnderlayFiller_11_BFC4 (60) |
| 13:B002 PlayerStateHandlers_B002 (1), 13:B003 Table_13_B003 (23) | 13:B002 PlayerStateHandlers_B002 (24) |
| 13:BFDF Obj40_DefaultState_BFDF (1), 13:BFE0 TailRemnant_BFE0 (32) | 13:BFDF CHRUnderlayFiller_13_BFDF (33) c=0.95 |
| 14:C087 SceneRecordPointers_C087 (1), 14:C088 Table_14_C088 (8) | 14:C087 AltMapPointers (8), 14:C08F CHRUnderlayFiller_14_C08F (1) c=0.9 |
| 14:C7D3 ScrollModeHandlers_C7D3 (1), 14:C7D4 Table_14_C7D4 (25) | 14:C7D3 ScrollModeHandlers_C7D3 (26) |
| 15:F385 IrqSetupHandlers_F385 (1), 15:F386 Table_15_F386 (57) | 15:F385 IrqSetupHandlers_F385 (58) |
| S344C SceneRecord_S344C (13) | S344C SceneRecord_S344C (12), S3458 SceneRecord_S344C_Leftover (1) |
| S4E1D MissionText_4E1D (721) | S4E1D MissionText_4E1D (69), S4E62 UnreferencedRecord_S4E62 (12), S4E6E StatusPortrait_Layouts_S4E6E (144), S4EFE StatusPortrait_Attributes_S4EFE (84), S4F52 StatusPortrait_Leftover_S4F52 (76), S4F9E StatusPortrait_MetatileTiles_S4F9E (336) |
| S560C SceneMetatiles_S560C (500) | S560C SceneMetatiles_S560C (364), S5778 SceneMetatiles_S560C_UnusedTail (136) |

## 2. Same borders, new label (16)
| Address | Old label | New label | Bytes |
|---|---|---|---|
| 4:9DCC | GraphicsLikeFill_4_9DCC | CHRUnderlayFiller_4_9DCC | 52 |
| 5:A204 | Metasprite_A204 | OldSpriteList_A204 | 9 |
| 5:A20D | Metasprite_A20D | OldSpriteList_A20D | 9 |
| 5:A216 | Metasprite_A216 | OldSpriteList_A216 | 9 |
| 5:A21F | Metasprite_A21F | OldSpriteList_A21F | 9 |
| 5:A228 | Metasprite_A228 | OldSpriteList_A228 | 9 |
| 5:A231 | Metasprite_A231 | OldSpriteList_A231 | 5 |
| 5:A236 | Metasprite_A236 | OldSpriteList_A236 | 9 |
| 5:A23F | Metasprite_A23F | OldSpriteList_A23F | 9 |
| 5:A248 | Metasprite_A248 | OldSpriteList_A248 | 9 |
| 5:AC5B | Metasprite_AC5B | OldSpriteList_AC5B | 17 |
| 5:AC6C | Metasprite_AC6C | OldSpriteList_AC6C | 17 |
| 5:AC7D | Metasprite_AC7D | OldSpriteList_AC7D | 17 |
| 9:BFF0 | TailRemnant_BFF0 | CHRUnderlayFiller_9_BFF0 | 16 |
| 11:A1F3 | SceneRecord_A1F3 | SceneLayout_A1F3 | 112 |
| 13:BA2D | AlignmentRemnant_BA2D | CHRUnderlayFiller_13_BA2D | 211 |

## 3. Same borders and label, new role text (8)
- 0:8034 ScreenIndex_0_8034: 7x2 word table of screen pointers; the map record says 7x1, second row read at run time (r1-a)
- 0:9113 ScreenIndex_0_9113: word table of screen pointers; 3 words by the map record (1x3), then 7 more valid pointers, reads not observed
- 0:9AF6 ScreenIndex_0_9AF6: 2 screen pointers; the map record says 1x1, the second is column 1 for scroll mode 5, read not observed
- 2:890F ScreenIndex_2_890F: 1x6 word table of screen pointers; the map record says 1x5, sixth word read at run time (r1-a)
- 3:A249 ScreenIndex_2_A249: 4 screen pointers; the map record says 1x2, the last two words read at run time (r1-a)
- 3:B42B ScreenIndex_2_B42B: 3 screen pointers; the map record says 3x2, but the next structure follows at $B431
- 5:AC29 MetaspriteTable_AC29: 5-entry metasprite pointer table; only frames 0 and 1 are metasprites, 2-4 point to lists in the older format
- 5:B2D0 MetaspriteTable_B2D0: 24-entry metasprite pointer table; entry 19 is 0

## 4. Confidence only
The 15 lone RTS regions went from 0.7 to 0.85: deadrts_06_9264, deadrts_06_9E67, deadrts_07_A541, deadrts_07_A805, deadrts_07_BD70, deadrts_07_BDA4, deadrts_08_B3EA, deadrts_09_A495, deadrts_09_A684, deadrts_09_A746, deadrts_09_AE81, deadrts_09_AF6C, deadrts_10_949C, deadrts_13_AEF4, deadrts_15_EC50.

## 5. Provenance Static to Observed (18 code regions)
7:A960 Obj30_Init_A960, 7:ADA9 sub_07_ADA9, 9:B7CC sub_09_B7CC, 12:800C loc_12_800C, 13:A34C sub_13_A34C, 13:A872 sub_13_A872, 13:AE08 sub_13_AE08, 13:AEB4 sub_13_AEB4, 13:B177 PlayerStateHandlers_7_B177, 13:B501 sub_13_B501, 13:B5C7 sub_13_B5C7, 13:B72E sub_13_B72E, 14:C472 sub_14_C472, 14:C581 sub_14_C581, 14:C971 ScrollModeHandlers_5_C971, 15:EAD9 sub_15_EAD9, 15:F552 IrqSetupHandlers_3_F552, 15:F555 IrqFirstHandlers_2_F555.
All their instructions have now been fetched, some only in the r1-a runs (RAM-patched or password-started). This does not show that normal play reaches them. Another 65 code regions changed only in the fetch count of their evidence text.

## For the commentary worker
- Corrections from handoff-round1-redirect.md still apply, with three changes:
  - 1:$BEF9-$BEFF is not zero padding. It is 00 03 07 0B 0F 13 00, a copy of the start of layout row 6.
  - 0:$910B is a LoadPaletteSet list (groups 6 and 7), not plain palette sets.
  - 14:$C08F, the byte after AltMapPointers, is filler.
- Four leftover blocks are exact copies of the bytes a fixed distance before them: 1:$BEF9 (16), 4:$8A44 (474), 3:$A1AC (548) and S4F52 (80). S5778 nearly is (121 of 136 bytes at distance 121). 2:$888C is not a copy and stays unexplained.
- In the merged tables the ...Hi labels of the commentary (AltMapPointersHi, ScrollModeHandlersHi and so on) no longer have a region. Use base+1 in the operands.
- Stage 14's map record (0:$9AB6) is also entry 1 of AltMapPointers, for scroll mode 5.
- The frames 2-11 of BulletShot and 2-4 of the Overlord claw are in the older format and are never drawn: their code uses frames 0 and 1 only.
- analysis/scratch/walk.pkl, ins.json, loc.json and names.json were left as they were. They date from pass-001-r2, so delete or rebuild them before using the commentary tools on pass-002.

## Open
- L-13: reads of the extra index words of stages 10 and 14. L-3: whether an unreferenced run can be reached.
- Purpose of 2:$888C, S4E62, 5:$B408 and 7:$BFFD.

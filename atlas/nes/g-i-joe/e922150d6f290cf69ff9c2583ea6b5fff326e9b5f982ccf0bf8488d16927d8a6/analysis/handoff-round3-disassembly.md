# Handoff: round 3, disassembly (2026-12-15)

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- **Checkpoint:** pass-003 (maps/pass-003.json, generated/pass-003, pass-003-verification.json), byte-identical. analysis/state.json equals maps/current.json; sha256 55f45999.
- **Regions:** 2598 before, 2896 now. No byte changed kind; confidence values are unchanged.
- **Generator:** analysis/tools/round3.py (new) holds the changes, on top of round2.py. config.py has the new table bases and names, build.py applies both. Two builds give the same file.
- **Reasons and changes against the proposal:** investigation.md I-9.
- **Not touched:** commentary/ and analysis/scratch. The cache files there date from pass-002.

Addresses are bank:CPU address; C = offset in CHR ROM; S = offset in the CHR stream at file $5A810 (CHR $3A800). Lengths are in parentheses.
Bank 4 is written with $8000 addresses.

## For the commentary worker
**Statements that differ from redirect's handoff or from the present commentary**
- **10:$9998:** 12 sets of four colours. The number of sets comes from the values 0-5 in FlashSteps (10:$998D) plus 6. The reads do not stop there: the code uses a random number as index, as the commentary already says.
- **12:$860B:** two flash sequences of nine steps (0-8) and seven steps (9-15), not twice eight.
- **Shot motion lists (13:$B2E6-$B474):** the final $80 means "continue at byte 0". The low 7 bits are a byte offset, not a step number.
- **S2693:** the code reads characters from the first byte to $FF. There is no x,y pair, and the $80 at S269D is not read.
- **S2BAA, third byte of each record:** added to the stage number to select a start record (S2072). It does not change the stage number itself. The highest result is 33, the last of the 34 records.
- **SoundSection_01D4:** two of its three callers are pieces without reference.
- **Stage 23, 3:$A249, word 3:** seen read only in the r1-a trace, which did not filter dummy reads.
- The other corrections in handoff-round2-redirect.md, "Commentary corrections needed", still apply.

**Labels used as keys by the tools**
- IrqSetupHandlers_n is now n-1. The table moved from 15:$F385 to $F387, and the code at $FF72 is IrqFirstHandlers_27_FF72. The operand `lda $f385,y` now points into IrqFirstHandlers (+54).
- PlayerStateHandlers_* became PShotHandlers_*.
- RamOverlay_xxxx became RamOverlay_xxxx_Code plus named parts. Only S10F9 and S1DE7 keep the old label; they are pure code.
- These old starts no longer have a region (use base + n in operands): 10:912A Table_10_912A, 10:999A Table_10_999A, 12:8B87 Table_12_8B87, 12:8B89 Table_12_8B89, 12:8B8B Table_12_8B8B, 15:F385 IrqSetupHandlers_F385.
- consts.py line 140 still describes 15:$F34F with 27 entries and $F385 with mode 0.

## 1. Regions with new borders (107 groups)
| Group | Old | New |
|---|---|---|
| Q-01 | 15:F34F IrqFirstHandlers_F34F (54), 15:F385 IrqSetupHandlers_F385 (58) | 15:F34F IrqFirstHandlers_F34F (56), 15:F387 IrqSetupHandlers_F387 (56) |
| Q-03 | 11:B165 ObjectList_B165 (62) | 11:B165 ObjectList_B165 (7), 11:B16C ObjectList_B16C (15), 11:B17B ObjectList_B17B (11), 11:B186 ObjectList_B186 (11), 11:B191 ObjectList_B191 (11), 11:B19C ObjectList_B19C (7) |
| Q-04.6 | 4:8A58 Stage06_MapRecord (15) | 4:8A58 Stage06_MapRecord (12), 4:8A64 Stage06_MapRecord_Leftover (3) |
| Q-04.7 | 4:8A67 Stage07_MapRecord (15) | 4:8A67 Stage07_MapRecord (12), 4:8A73 Stage07_MapRecord_Leftover (3) |
| Q-04.8 | 4:8A76 Stage08_MapRecord (15) | 4:8A76 Stage08_MapRecord (12), 4:8A82 Stage08_MapRecord_Leftover (3) |
| Q-05 | 10:9128 Table_10_9128 (2), 10:912A Table_10_912A (16) | 10:9128 Table_10_9128 (18) |
| Q-06 | 10:9998 Table_10_9998 (2), 10:999A Table_10_999A (46) | 10:9998 Table_10_9998 (48) |
| Q-07 | 12:8B85 Table_12_8B85 (2), 12:8B87 Table_12_8B87 (2), 12:8B89 Table_12_8B89 (2), 12:8B8B Table_12_8B8B (90) | 12:8B85 Table_12_8B85 (96) |
| Q-08 | 12:866C Table_12_866C (43) | 12:866C Table_12_866C (40), 12:8694 Table_12_8694_Unreferenced (3) |
| Q-09 | 8:BEDA Table_08_BEDA (10) | 8:BEDA Table_08_BEDA (2), 8:BEDC Table_08_BEDC_Unreferenced (8) |
| Q-10 | 8:BF50 Table_08_BF50 (24) | 8:BF50 Table_08_BF50 (8), 8:BF58 Table_08_BF58_Unreferenced (16) |
| Q-11a | 12:860B Table_12_860B (97) | 12:860B Table_12_860B (32), 12:862B FlashPalette_862B (13), 12:8638 FlashPalette_8638 (13), 12:8645 FlashPalette_8645 (13), 12:8652 FlashPalette_8652 (13), 12:865F FlashPalette_865F (13) |
| Q-11b | 12:8711 Table_12_8711 (120) | 12:8711 Table_12_8711 (54), 12:8747 ExitArea_8747 (6), 12:874D ExitArea_874D (6), 12:8753 ExitArea_8753 (6), 12:8759 ExitArea_8759 (6), 12:875F ExitArea_875F (6), 12:8765 ExitArea_8765 (6), 12:876B ExitArea_876B (6), 12:8771 ExitArea_8771 (6), 12:8777 ExitArea_8777 (6), 12:877D ExitArea_877D (6), 12:8783 ExitArea_8783 (6) |
| Q-11c | 12:9CA2 Table_12_9CA2 (225) | 12:9CA2 Table_12_9CA2 (36), 12:9CC6 MeleeSequence_9CC6 (16), 12:9CD6 MeleeSequence_9CD6 (15), 12:9CE5 MeleeSequence_9CE5 (5), 12:9CEA MeleeSequence_9CEA (15), 12:9CF9 MeleeSequence_9CF9 (5), 12:9CFE MeleeSequence_9CFE (4), 12:9D02 MeleeSequence_9D02 (8), 12:9D0A MeleeSequence_9D0A (8), 12:9D12 MeleeSequence_9D12 (5), 12:9D17 MeleeSequence_9D17 (16), 12:9D27 MeleeSequence_9D27 (15), 12:9D36 MeleeSequence_9D36 (5), 12:9D3B MeleeSequence_9D3B (16), 12:9D4B MeleeSequence_9D4B (15), 12:9D5A MeleeSequence_9D5A (5), 12:9D5F MeleeSequence_9D5F (16), 12:9D6F MeleeSequence_9D6F (15), 12:9D7E MeleeSequence_9D7E (5) |
| Q-11d | 13:B2C4 Table_13_B2C4 (217) | 13:B2C4 Table_13_B2C4 (34), 13:B2E6 GunPath_B2E6 (3), 13:B2E9 GunPath_B2E9 (3), 13:B2EC GunPath_B2EC (3), 13:B2EF GunPath_B2EF (5), 13:B2F4 GunPath_B2F4 (5), 13:B2F9 GunPath_B2F9 (3), 13:B2FC GunPath_B2FC (33), 13:B31D GunPath_B31D (33), 13:B33E GunPath_B33E (33), 13:B35F GunPath_B35F (33), 13:B380 GunPath_B380 (5), 13:B385 GunPath_B385 (5), 13:B38A GunPath_B38A (3), 13:B38D GunPath_B38D (3), 13:B390 GunPath_B390 (5), 13:B395 GunPath_B395 (5), 13:B39A GunPath_B39A (3) |
| Q-11e | 13:B39D Table_13_B39D (5) | 13:B39D Table_13_B39D (2), 13:B39F StarPath_B39F (3) |
| Q-11f | 13:B3A2 Table_13_B3A2 (136) | 13:B3A2 Table_13_B3A2 (12), 13:B3AE VehiclePath_B3AE (11), 13:B3B9 VehiclePath_B3B9 (33), 13:B3DA VehiclePath_B3DA (3), 13:B3DD VehiclePath_B3DD (33), 13:B3FE VehiclePath_B3FE (11), 13:B409 VehiclePath_B409 (33) |
| Q-11g | 13:B42A Table_13_B42A (75) | 13:B42A Table_13_B42A (6), 13:B430 WalkerPath_B430 (33), 13:B451 WalkerPath_B451 (3), 13:B454 WalkerPath_B454 (33) |
| Q-11h | 12:9E74 Table_12_9E74 (396) | 12:9E74 Table_12_9E74 (24), 12:9E8C PlayerFrameList_9E8C (68), 12:9ED0 PlayerFrameList_9ED0 (44), 12:9EFC PlayerFrameList_9EFC (66), 12:9F3E PlayerFrameList_9F3E (48), 12:9F6E PlayerFrameList_9F6E (70), 12:9FB4 PlayerFrameList_9FB4 (76) |
| Q-11i | 13:A000 PlayerSpriteFrames_A000 (358) | 13:A000 PlayerFrameList_9FB4_tail (12), 13:A00C PlayerFrameList_A00C (66), 13:A04E PlayerFrameList_A04E (48), 13:A07E PlayerFrameList_A07E (66), 13:A0C0 PlayerFrameList_A0C0 (48), 13:A0F0 PlayerFrameList_A0F0 (66), 13:A132 PlayerFrameList_A132 (52) |
| Q-12.0040 | C20040 SoundStream_0040 (68) | C20040 SoundStream_0040 (57), C20079 SoundSection_0079 (11) |
| Q-12.0084 | C20084 SoundStream_0084 (31) | C20084 SoundStream_0084 (18), C20096 SoundStream_0096_Unreferenced (13) |
| Q-12.00A3 | C200A3 SoundStream_00A3 (57) | C200A3 SoundStream_00A3 (10), C200AD SoundStream_00AD_Unreferenced (32), C200CD SoundStream_00CD_Unreferenced (15) |
| Q-12.00E5 | C200E5 SoundStream_00E5 (76) | C200E5 SoundStream_00E5 (43), C20110 SoundSection_0110 (12), C2011C SoundStream_011C_Unreferenced (21) |
| Q-12.0131 | C20131 SoundStream_0131 (83) | C20131 SoundStream_0131 (42), C2015B SoundStream_015B_Unreferenced (13), C20168 SoundStream_0168_Unreferenced (28) |
| Q-12.01C2 | C201C2 SoundStream_01C2 (21) | C201C2 SoundStream_01C2 (18), C201D4 SoundSection_01D4 (3) |
| Q-12.01F0 | C201F0 SoundStream_01F0 (22) | C201F0 SoundStream_01F0 (6), C201F6 SoundStream_01F6_Unreferenced (16) |
| Q-12.024C | C2024C SoundStream_024C (15) | C2024C SoundStream_024C (8), C20254 SoundStream_0254_Unreferenced (7) |
| Q-12.0265 | C20265 SoundStream_0265 (27) | C20265 SoundStream_0265 (23), C2027C SoundSection_027C (4) |
| Q-12.0280 | C20280 SoundStream_0280 (27) | C20280 SoundStream_0280 (24), C20298 SoundSection_0298 (3) |
| Q-12.02C3 | C202C3 SoundStream_02C3 (38) | C202C3 SoundStream_02C3 (16), C202D3 SoundStream_02D3_Unreferenced (22) |
| Q-12.02E9 | C202E9 SoundStream_02E9 (18) | C202E9 SoundStream_02E9 (10), C202F3 SoundStream_02F3_Unreferenced (8) |
| Q-12.02FD | C202FD SoundStream_02FD (4) | C202FD SoundStream_02FD (2), C202FF SoundStream_02FF_Unreferenced (2) |
| Q-12.0301 | C20301 SoundStream_0301 (25) | C20301 SoundStream_0301 (19), C20314 SoundSection_0314 (6) |
| Q-12.031A | C2031A SoundStream_031A (15) | C2031A SoundStream_031A (11), C20325 SoundSection_0325 (4) |
| Q-12.0329 | C20329 SoundStream_0329 (24) | C20329 SoundStream_0329 (19), C2033C SoundSection_033C (5) |
| Q-12.034F | C2034F SoundStream_034F (44) | C2034F SoundStream_034F (37), C20374 SoundSection_0374 (7) |
| Q-12.037B | C2037B SoundStream_037B (42) | C2037B SoundStream_037B (35), C2039E SoundSection_039E (7) |
| Q-12.04EB | C204EB SoundStream_04EB (46) | C204EB SoundStream_04EB (40), C20513 SoundSection_0513 (6) |
| Q-12.0519 | C20519 SoundStream_0519 (53) | C20519 SoundStream_0519 (43), C20544 SoundSection_0544 (10) |
| Q-12.05C5 | C205C5 SoundStream_05C5 (89) | C205C5 SoundStream_05C5 (42), C205EF SoundSection_05EF (13), C205FC SoundSection_05FC (5), C20601 SoundSection_0601 (8), C20609 SoundSection_0609 (8), C20611 SoundSection_0611 (6), C20617 SoundStream_0617_Unreferenced (7) |
| Q-12.061E | C2061E SoundStream_061E (36) | C2061E SoundStream_061E (21), C20633 SoundSection_0633 (15) |
| Q-12.068B | C2068B SoundStream_068B (171) | C2068B SoundStream_068B (155), C20726 SoundSection_0726 (7), C2072D SoundSection_072D (3), C20730 SoundSection_0730 (6) |
| Q-12.0736 | C20736 SoundStream_0736 (185) | C20736 SoundStream_0736 (173), C207E3 SoundSection_07E3 (6), C207E9 SoundSection_07E9 (6) |
| Q-12.07EF | C207EF SoundStream_07EF (215) | C207EF SoundStream_07EF (209), C208C0 SoundSection_08C0 (6) |
| Q-12.08C6 | C208C6 SoundStream_08C6 (48) | C208C6 SoundStream_08C6 (42), C208F0 SoundSection_08F0 (6) |
| Q-12.08F6 | C208F6 SoundStream_08F6 (180) | C208F6 SoundStream_08F6 (147), C20989 SoundSection_0989 (8), C20991 SoundSection_0991 (25) |
| Q-12.09AA | C209AA SoundStream_09AA (263) | C209AA SoundStream_09AA (207), C20A79 SoundSection_0A79 (8), C20A81 SoundSection_0A81 (9), C20A8A SoundSection_0A8A (39) |
| Q-12.0AB1 | C20AB1 SoundStream_0AB1 (233) | C20AB1 SoundStream_0AB1 (194), C20B73 SoundSection_0B73 (39) |
| Q-12.0BA6 | C20BA6 SoundStream_0BA6 (176) | C20BA6 SoundStream_0BA6 (75), C20BF1 SoundSection_0BF1 (39), C20C18 SoundSection_0C18 (62) |
| Q-12.0C56 | C20C56 SoundStream_0C56 (197) | C20C56 SoundStream_0C56 (104), C20CBE SoundSection_0CBE (39), C20CE5 SoundSection_0CE5 (54) |
| Q-12.0D1B | C20D1B SoundStream_0D1B (108) | C20D1B SoundStream_0D1B (93), C20D78 SoundSection_0D78 (15) |
| Q-12.0DA1 | C20DA1 SoundStream_0DA1 (50) | C20DA1 SoundStream_0DA1 (45), C20DCE SoundSection_0DCE (5) |
| Q-12.0DD3 | C20DD3 SoundStream_0DD3 (149) | C20DD3 SoundStream_0DD3 (92), C20E2F SoundSection_0E2F (17), C20E40 SoundSection_0E40 (40) |
| Q-12.0E68 | C20E68 SoundStream_0E68 (163) | C20E68 SoundStream_0E68 (91), C20EC3 SoundSection_0EC3 (17), C20ED4 SoundSection_0ED4 (40), C20EFC SoundSection_0EFC (15) |
| Q-12.0F0B | C20F0B SoundStream_0F0B (98) | C20F0B SoundStream_0F0B (90), C20F65 SoundSection_0F65 (8) |
| Q-12.0F8B | C20F8B SoundStream_0F8B (148) | C20F8B SoundStream_0F8B (96), C20FEB SoundSection_0FEB (26), C21005 SoundSection_1005 (26) |
| Q-12.101F | C2101F SoundStream_101F (146) | C2101F SoundStream_101F (94), C2107D SoundSection_107D (26), C21097 SoundSection_1097 (26) |
| Q-12.10B1 | C210B1 SoundStream_10B1 (104) | C210B1 SoundStream_10B1 (91), C2110C SoundSection_110C (13) |
| Q-12.1119 | C21119 SoundStream_1119 (41) | C21119 SoundStream_1119 (35), C2113C SoundSection_113C (6) |
| Q-12.1146 | C21146 SoundStream_1146 (39) | C21146 SoundStream_1146 (19), C21159 SoundSection_1159 (20) |
| Q-12.1283 | C21283 SoundStream_1283 (128) | C21283 SoundStream_1283 (96), C212E3 SoundSection_12E3 (16), C212F3 SoundSection_12F3 (8), C212FB SoundSection_12FB (8) |
| Q-12.130D | C2130D SoundStream_130D (158) | C2130D SoundStream_130D (138), C21397 SoundSection_1397 (3), C2139A SoundSection_139A (8), C213A2 SoundSection_13A2 (4), C213A6 SoundSection_13A6 (5) |
| Q-12.13AB | C213AB SoundStream_13AB (109) | C213AB SoundStream_13AB (101), C21410 SoundSection_1410 (3), C21413 SoundSection_1413 (5) |
| Q-12.1418 | C21418 SoundStream_1418 (123) | C21418 SoundStream_1418 (110), C21486 SoundSection_1486 (8), C2148E SoundSection_148E (5) |
| Q-12.1493 | C21493 SoundStream_1493 (78) | C21493 SoundStream_1493 (73), C214DC SoundSection_14DC (5) |
| Q-12.14E1 | C214E1 SoundStream_14E1 (169) | C214E1 SoundStream_14E1 (160), C21581 SoundSection_1581 (6), C21587 SoundSection_1587 (3) |
| Q-12.158A | C2158A SoundStream_158A (188) | C2158A SoundStream_158A (182), C21640 SoundSection_1640 (3), C21643 SoundSection_1643 (3) |
| Q-12.1646 | C21646 SoundStream_1646 (137) | C21646 SoundStream_1646 (131), C216C9 SoundSection_16C9 (6) |
| Q-12.16CF | C216CF SoundStream_16CF (62) | C216CF SoundStream_16CF (52), C21703 SoundSection_1703 (10) |
| Q-12.170D | C2170D SoundStream_170D (82) | C2170D SoundStream_170D (75), C21758 SoundSection_1758 (7) |
| Q-12.175F | C2175F SoundStream_175F (79) | C2175F SoundStream_175F (66), C217A1 SoundSection_17A1 (13) |
| Q-12.17AE | C217AE SoundStream_17AE (78) | C217AE SoundStream_17AE (65), C217EF SoundSection_17EF (13) |
| Q-12.1876 | C21876 SoundStream_1876 (94) | C21876 SoundStream_1876 (80), C218C6 SoundSection_18C6 (14) |
| Q-12.18D4 | C218D4 SoundStream_18D4 (115) | C218D4 SoundStream_18D4 (101), C21939 SoundSection_1939 (14) |
| Q-12.1947 | C21947 SoundStream_1947 (103) | C21947 SoundStream_1947 (62), C21985 SoundSection_1985 (25), C2199E SoundSection_199E (7), C219A5 SoundSection_19A5 (9) |
| Q-12.19B6 | C219B6 SoundStream_19B6 (81) | C219B6 SoundStream_19B6 (68), C219FA SoundSection_19FA (13) |
| Q-12.1A07 | C21A07 SoundStream_1A07 (101) | C21A07 SoundStream_1A07 (57), C21A40 SoundSection_1A40 (44) |
| Q-12.1A9C | C21A9C SoundStream_1A9C (59) | C21A9C SoundStream_1A9C (51), C21ACF SoundSection_1ACF (3), C21AD2 SoundSection_1AD2 (5) |
| Q-12.1AD7 | C21AD7 SoundStream_1AD7 (198) | C21AD7 SoundStream_1AD7 (97), C21B38 SoundSection_1B38 (37), C21B5D SoundSection_1B5D (64) |
| Q-12.1B9D | C21B9D SoundStream_1B9D (199) | C21B9D SoundStream_1B9D (101), C21C02 SoundSection_1C02 (37), C21C27 SoundSection_1C27 (61) |
| Q-12.1C64 | C21C64 SoundStream_1C64 (135) | C21C64 SoundStream_1C64 (89), C21CBD SoundSection_1CBD (22), C21CD3 SoundSection_1CD3 (24) |
| Q-12.1CEB | C21CEB SoundStream_1CEB (131) | C21CEB SoundStream_1CEB (121), C21D64 SoundSection_1D64 (10) |
| Q-12.1DA4 | C21DA4 SoundStream_1DA4 (73) | C21DA4 SoundStream_1DA4 (65), C21DE5 SoundSection_1DE5 (8) |
| Q-12.1FCF | C21FCF SoundStream_1FCF (49) | C21FCF SoundStream_1FCF (18), C21FE1 SoundSection_1FE1 (8), C21FE9 SoundSection_1FE9 (8), C21FF1 SoundStream_1FF1_Unreferenced (6), C21FF7 SoundStreamPadding_1FF7 (9) |
| Q-13.0010 | S0010 RamOverlay_0010 (3603) | S0010 RamOverlay_0010_Code (640), S0290 RamOverlay_0010_TextPointers (12), S029C RamOverlay_0010_FacePointers (18), S02AE RamOverlay_0010_Face0 (102), S0314 RamOverlay_0010_Face1 (102), S037A RamOverlay_0010_Face2 (102), S03E0 RamOverlay_0010_Face3 (102), S0446 RamOverlay_0010_Face4 (102), S04AC RamOverlay_0010_Face5 (102), S0512 RamOverlay_0010_Face6 (102), S0578 RamOverlay_0010_Face7 (102), S05DE RamOverlay_0010_Face8 (102), S0644 RamOverlay_0010_Text1 (532), S0858 RamOverlay_0010_Text2 (223), S0937 RamOverlay_0010_Text3 (224), S0A17 RamOverlay_0010_Text4 (222), S0AF5 RamOverlay_0010_Text5 (260), S0BF9 RamOverlay_0010_Text6 (373), S0D6E RamOverlay_0010_HawkText (181) |
| Q-13.0E23 | S0E23 RamOverlay_0E23 (334) | S0E23 RamOverlay_0E23_Code (60), S0E5F RamOverlay_0E23_Text (274) |
| Q-13.0F71 | S0F71 RamOverlay_0F71 (392) | S0F71 RamOverlay_0F71_Code (231), S1058 RamOverlay_0F71_Palette (25), S1071 RamOverlay_0F71_Text (136) |
| Q-13.1133 | S1133 RamOverlay_1133 (738) | S1133 RamOverlay_1133_Code (629), S13A8 RamOverlay_1133_SymbolTables (64), S13E8 RamOverlay_1133_FixedPasswords (45) |
| Q-13.1415 | S1415 RamOverlay_1415 (525) | S1415 RamOverlay_1415_Code (420), S15B9 RamOverlay_1415_Palette (25), S15D2 RamOverlay_1415_HexDigits (16), S15E2 RamOverlay_1415_Attributes (64) |
| Q-13.1622 | S1622 RamOverlay_1622 (276) | S1622 RamOverlay_1622_Code (203), S16ED RamOverlay_1622_HexDigits (16), S16FD RamOverlay_1622_Palette (25), S1716 RamOverlay_1622_Text (32) |
| Q-13.1736 | S1736 RamOverlay_1736 (172) | S1736 RamOverlay_1736_Code (162), S17D8 RamOverlay_1736_Text (10) |
| Q-13.17E2 | S17E2 RamOverlay_17E2 (761) | S17E2 RamOverlay_17E2_Code (129), S1863 RamOverlay_17E2_TextPointers (10), S186D RamOverlay_17E2_Text0 (115), S18E0 RamOverlay_17E2_Text1 (114), S1952 RamOverlay_17E2_Text2 (141), S19DF RamOverlay_17E2_Text4 (120), S1A57 RamOverlay_17E2_Text3 (132) |
| Q-13.1ADB | S1ADB RamOverlay_1ADB (483) | S1ADB RamOverlay_1ADB_Code (108), S1B47 RamOverlay_1ADB_ScenePointers (12), S1B53 RamOverlay_1ADB_TextPointers (12), S1B5F RamOverlay_1ADB_Text1 (49), S1B90 RamOverlay_1ADB_Text2 (45), S1BBD RamOverlay_1ADB_Text3 (75), S1C08 RamOverlay_1ADB_Text4 (50), S1C3A RamOverlay_1ADB_Text5 (35), S1C5D RamOverlay_1ADB_Text6 (79), S1CAC RamOverlay_1ADB_MenuText (18) |
| Q-13.1CBE | S1CBE RamOverlay_1CBE (297) | S1CBE RamOverlay_1CBE_Code (257), S1DBF RamOverlay_1CBE_Text (10), S1DC9 RamOverlay_1CBE_Palette (25), S1DE2 RamOverlay_1CBE_Times (5) |
| Q-13.1E24 | S1E24 RamOverlay_1E24 (423) | S1E24 RamOverlay_1E24_Code (164), S1EC8 RamOverlay_1E24_BombMasks (9), S1ED1 RamOverlay_1E24_Times (27), S1EEC RamOverlay_1E24_BombCounts (27), S1F07 RamOverlay_1E24_SetupPointers (54), S1F3D RamOverlay_1E24_StageCode (115), S1FB0 RamOverlay_1E24_Music (27) |
| Q-13.1FCB | S1FCB RamOverlay_1FCB (507) | S1FCB RamOverlay_1FCB_Code (167), S2072 RamOverlay_1FCB_StartRecords (340) |
| Q-13.21C6 | S21C6 RamOverlay_21C6 (196) | S21C6 RamOverlay_21C6_Code (124), S2242 RamOverlay_21C6_FadePalettes (32), S2262 RamOverlay_21C6_Text (40) |
| Q-13.228A | S228A RamOverlay_228A (84) | S228A RamOverlay_228A_Code (66), S22CC RamOverlay_228A_Text (18) |
| Q-13.22DE | S22DE RamOverlay_22DE (667) | S22DE RamOverlay_22DE_Code (609), S253F RamOverlay_22DE_FacePointers (18), S2551 RamOverlay_22DE_UnreferencedCode (15), S2560 RamOverlay_22DE_Palette (25) |
| Q-13.2579 | S2579 RamOverlay_2579 (423) | S2579 RamOverlay_2579_Code (282), S2693 RamOverlay_2579_Text (11), S269E RamOverlay_2579_SymbolTables (64), S26DE RamOverlay_2579_Code2 (34), S2700 RamOverlay_2579_LetterTops (16), S2710 RamOverlay_2579_LetterBottoms (16) |
| Q-13.2720 | S2720 RamOverlay_2720 (396) | S2720 RamOverlay_2720_Code (279), S2837 RamOverlay_2720_PowersOfTen (18), S2849 RamOverlay_2720_FailureText (54), S287F RamOverlay_2720_TimeUpText (44), S28AB RamOverlay_2720_Leftover (1) |
| Q-13.28AC | S28AC RamOverlay_28AC (661) | S28AC RamOverlay_28AC_Code (242), S299E RamOverlay_28AC_Palette (25), S29B7 RamOverlay_28AC_TitleText (22), S29CD RamOverlay_28AC_ScrollText (372) |
| Q-13.2B41 | S2B41 RamOverlay_2B41 (406) | S2B41 RamOverlay_2B41_Code (99), S2BA4 RamOverlay_2B41_FirstStages (6), S2BAA RamOverlay_2B41_Records (80), S2BFA RamOverlay_2B41_Name1 (20), S2C0E RamOverlay_2B41_Name2 (10), S2C18 RamOverlay_2B41_Name3 (15), S2C27 RamOverlay_2B41_Name4 (17), S2C38 RamOverlay_2B41_Name5 (19), S2C4B RamOverlay_2B41_Name6 (14), S2C59 RamOverlay_2B41_Name7 (16), S2C69 RamOverlay_2B41_Name8 (11), S2C74 RamOverlay_2B41_Name9 (12), S2C80 RamOverlay_2B41_Name10 (9), S2C89 RamOverlay_2B41_Name11 (12), S2C95 RamOverlay_2B41_Name12 (10), S2C9F RamOverlay_2B41_Name13 (14), S2CAD RamOverlay_2B41_Name14 (13), S2CBA RamOverlay_2B41_Name15 (10), S2CC4 RamOverlay_2B41_Name16 (19) |
| Q-13.2CD7 | S2CD7 RamOverlay_2CD7 (442) | S2CD7 RamOverlay_2CD7_Code (76), S2D23 RamOverlay_2CD7_TextPointers (32), S2D43 RamOverlay_2CD7_Text1 (19), S2D56 RamOverlay_2CD7_Text2 (14), S2D64 RamOverlay_2CD7_Text3 (15), S2D73 RamOverlay_2CD7_Text4 (14), S2D81 RamOverlay_2CD7_Text5 (15), S2D90 RamOverlay_2CD7_Text6 (17), S2DA1 RamOverlay_2CD7_Text7 (19), S2DB4 RamOverlay_2CD7_Text8 (22), S2DCA RamOverlay_2CD7_Text9 (24), S2DE2 RamOverlay_2CD7_Text10 (26), S2DFC RamOverlay_2CD7_Text11 (18), S2E0E RamOverlay_2CD7_Text12 (19), S2E21 RamOverlay_2CD7_Text13 (24), S2E39 RamOverlay_2CD7_Text14 (47), S2E68 RamOverlay_2CD7_Text15 (18), S2E7A RamOverlay_2CD7_Text16 (23) |
| Q-13.2E91 | S2E91 RamOverlay_2E91 (615) | S2E91 RamOverlay_2E91_Code (457), S305A RamOverlay_2E91_PowersOfTen (18), S306C RamOverlay_2E91_ScoreText (25), S3085 RamOverlay_2E91_QuestionText (51), S30B8 RamOverlay_2E91_SymbolTables (64) |
| Q-13.30F8 | S30F8 RamOverlay_30F8 (449) | S30F8 RamOverlay_30F8_Code (82), S314A RamOverlay_30F8_Text1 (37), S316F RamOverlay_30F8_Text2 (82), S31C1 RamOverlay_30F8_Text3 (248) |

## 2. Same borders, new label (38)
| Address | Old label | New label | Bytes |
|---|---|---|---|
| 5:A251 | MetaspriteTable_A251 | OneSpriteRecords_A251 | 4 |
| 5:A255 | MetaspriteTable_A255 | OneSpriteRecords_A255 | 52 |
| 13:B002 | PlayerStateHandlers_B002 | PShotHandlers_B002 | 24 |
| 13:B01A | PlayerStateHandlers_0_B01A | PShotHandlers_0_B01A | 192 |
| 13:B0E0 | PlayerStateHandlers_1_B0E0 | PShotHandlers_1_B0E0 | 81 |
| 13:B131 | PlayerStateHandlers_2_B131 | PShotHandlers_2_B131 | 70 |
| 13:B177 | PlayerStateHandlers_7_B177 | PShotHandlers_7_B177 | 39 |
| 13:B19E | PlayerStateHandlers_6_B19E | PShotHandlers_6_B19E | 59 |
| 13:B1D9 | PlayerStateHandlers_8_B1D9 | PShotHandlers_8_B1D9 | 106 |
| 13:B243 | PlayerStateHandlers_11_B243 | PShotHandlers_11_B243 | 129 |
| 13:BE88 | Obj0C_Hit_BE88 | Obj40_Init_BE88 | 6 |
| 15:F3BF | IrqSetupHandlers_1_F3BF | IrqSetupHandlers_0_F3BF | 3 |
| 15:F445 | IrqSetupHandlers_2_F445 | IrqSetupHandlers_1_F445 | 3 |
| 15:F552 | IrqSetupHandlers_3_F552 | IrqSetupHandlers_2_F552 | 3 |
| 15:F65E | IrqSetupHandlers_4_F65E | IrqSetupHandlers_3_F65E | 3 |
| 15:F678 | IrqSetupHandlers_5_F678 | IrqSetupHandlers_4_F678 | 3 |
| 15:F7B4 | IrqSetupHandlers_6_F7B4 | IrqSetupHandlers_5_F7B4 | 4 |
| 15:F8F8 | IrqSetupHandlers_7_F8F8 | IrqSetupHandlers_6_F8F8 | 58 |
| 15:F9DC | IrqSetupHandlers_8_F9DC | IrqSetupHandlers_7_F9DC | 3 |
| 15:FA06 | IrqSetupHandlers_9_FA06 | IrqSetupHandlers_8_FA06 | 19 |
| 15:FAAD | IrqSetupHandlers_10_FAAD | IrqSetupHandlers_9_FAAD | 10 |
| 15:FAEC | IrqSetupHandlers_11_FAEC | IrqSetupHandlers_10_FAEC | 10 |
| 15:FB2B | IrqSetupHandlers_12_FB2B | IrqSetupHandlers_11_FB2B | 19 |
| 15:FB7D | IrqSetupHandlers_13_FB7D | IrqSetupHandlers_12_FB7D | 10 |
| 15:FBA6 | IrqSetupHandlers_14_FBA6 | IrqSetupHandlers_13_FBA6 | 3 |
| 15:FBD4 | IrqSetupHandlers_15_FBD4 | IrqSetupHandlers_14_FBD4 | 19 |
| 15:FC72 | IrqSetupHandlers_17_FC72 | IrqSetupHandlers_16_FC72 | 7 |
| 15:FC9C | IrqSetupHandlers_18_FC9C | IrqSetupHandlers_17_FC9C | 9 |
| 15:FCDB | IrqSetupHandlers_19_FCDB | IrqSetupHandlers_18_FCDB | 3 |
| 15:FCFD | IrqSetupHandlers_20_FCFD | IrqSetupHandlers_19_FCFD | 14 |
| 15:FD65 | IrqSetupHandlers_21_FD65 | IrqSetupHandlers_20_FD65 | 3 |
| 15:FD8C | IrqSetupHandlers_22_FD8C | IrqSetupHandlers_21_FD8C | 43 |
| 15:FE64 | IrqSetupHandlers_24_FE64 | IrqSetupHandlers_23_FE64 | 4 |
| 15:FE79 | IrqSetupHandlers_25_FE79 | IrqSetupHandlers_24_FE79 | 9 |
| 15:FEEA | IrqSetupHandlers_26_FEEA | IrqSetupHandlers_25_FEEA | 3 |
| 15:FF49 | IrqSetupHandlers_27_FF49 | IrqSetupHandlers_26_FF49 | 3 |
| 15:FF6F | IrqSetupHandlers_28_FF6F | IrqSetupHandlers_27_FF6F | 3 |
| 15:FF72 | IrqSetupHandlers_0_FF72 | IrqFirstHandlers_27_FF72 | 110 |

## 3. Same borders, new comment (13)
- 0:9113 ScreenIndex_0_9113: word table of screen pointers; 3 words by the map record (1x3), then 7 more; all ten read at run time (r2-a)
- 0:9AF6 ScreenIndex_0_9AF6: 2 screen pointers; the map record says 1x1, the second is column 1 for scroll mode 5; both read at run time (r2-a)
- 3:A249 ScreenIndex_2_A249: 4 screen pointers; the map record says 1x2; words 1 and 2 read at run time (r2-a), word 3 only in the r1-a trace, which did not filter dummy reads
- 5:A251 OneSpriteRecords_A251: one 4-byte sprite record: Y, tile, attributes, X per sprite, for DrawOneSprite 14:$C581
- 5:A255 OneSpriteRecords_A255: 13 4-byte sprite records: Y, tile, attributes, X per sprite, for DrawOneSprite 14:$C581
- 11:A536 SceneAttributes_A536: scene attributes: one byte for each of metatiles 0-31; metatiles 32-39 read on into the first 8 bytes of the tile table
- 11:A556 SceneMetatiles_A556: scene metatiles, 40 x 4 tiles; the first 8 bytes also serve as attributes of metatiles 32-39 (lead L-19)
- 11:AD0C Stage02_ObjectIndex: (7+2)x4 word table of per-screen object lists (bordered grid)
- 11:ADE2 Stage04_ObjectIndex: (3+2)x3 word table of per-screen object lists (bordered grid)
- 11:B0F3 Stage10_ObjectIndex: (1+2)x13 word table of per-screen object lists (bordered grid)
- 11:B7B6 Stage17_ObjectIndex: (1+2)x8 word table of per-screen object lists (bordered grid)
- 11:BC89 Stage23_ObjectIndex: (1+2)x7 word table of per-screen object lists (bordered grid)
- 13:B002 PShotHandlers_B002: 12-entry handler pointer table: player shot routines by weapon number

## 4. Evidence text only (3)
0:93D6 Screen_0_93D6, 0:95D6 Screen_0_95D6, 1:A941 Screen_0_A941. The index words were read at run time in r2-a.

## Open
- Purpose of the unread bytes: 4:$8A64, $8A73 and $8A82 (3 each), 12:$8694 (3), 8:$BEDC (8), 8:$BF58 (16), 13 sound pieces, S2551 (15, decodes as a routine), S28AB (1), and the leftovers listed in round 2.
- L-3: whether an unreferenced run can be reached. L-5: the 3-4 freeze has only a likely cause.

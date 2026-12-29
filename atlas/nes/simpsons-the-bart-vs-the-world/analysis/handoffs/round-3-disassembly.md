# Round 3 disassembly handoff

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Checkpoint `pass-006`, verified byte identical. Execution coverage (separate from classification): 39279 of 73288 code bytes executed (53.6%); 17395 by controller input alone, the rest only after RAM patches. Coverage is sampled, so a byte not listed may still have run.

## Result
- L016: all seven groups checked against their readers and applied.
- L018 (new): the same defect was found in 20 more places and corrected.
- One byte changed kind: 08:8F84, Data to Code. It is an unused RTS by static inference (confidence 0.85), like the seven of L010. No caller, never seen running.
- Coverage from the junk exit and cape routes: 528 opcodes never seen before, and 1,810 seen before only after RAM patches.

## For commentary
Machine-readable list: `analysis/round-3-changes.json`. Each entry has `lead` (L016, screen or coverage) and `action`:
- `split`: `before[]` and `after[]` with address, length and label; `reason`.
- `relabel`: same bytes, new label or evidence.
- `provenance`: coverage only. The code is unchanged and needs no comment work; the new `Loc_` labels only mark where executed and unexecuted parts meet.

Names and comments of the tables below must follow the new boundaries. "Table-1" means the operand is one byte before the table because the index starts at 1.

| Lead | Before | After | Reason |
|---|---|---|---|
| L016 | 16:93BE (167)<br>16:9465 (26) | 16:93BE (193) PairB_SpawnXLo_93BE | Y is shared with three 193-entry tables; 93BE+193 = 947F |
| L016 | 16:947F (100) | PairB_MirrorXOffset_947F | relabel or new evidence only |
| L016 | 08:8EDE (51)<br>08:8F11 (20) | 08:8EDE (14) Lv4_ScriptPtrHi_8EDE<br>08:8EEC (7) Lv4_WalkerScript_8EEC<br>08:8EF3 (7) Lv4_WalkerScript_8EF3<br>08:8EFA (7) Lv4_WalkerScript_8EFA<br>08:8F01 (7) Lv4_WalkerScript_8F01<br>08:8F08 (5) Lv4_WalkerScript_8F08<br>08:8F0D (5) Lv4_WalkerScript_8F0D<br>08:8F12 (19) Lv4_SquirtFrames_8F12 | lo/hi spacing 14; the last script needs the $FF at 8F11, and the table after it is never read at element 0 |
| L016 | 08:8ED0 (14) | Lv4_ScriptPtrLo_8ED0 | relabel or new evidence only |
| L016 | 04:8BDE (50) | 04:8BDE (7) Lv2_ScriptPtrHi_8BDE<br>04:8BE5 (7) Lv2_FlyerScript_8BE5<br>04:8BEC (7) Lv2_FlyerScript_8BEC<br>04:8BF3 (5) Lv2_FlyerScript_8BF3<br>04:8BF8 (2) Lv2_FlyerScriptShared_8BF8<br>04:8BFA (7) Lv2_FlyerScriptRest_8BFA<br>04:8C01 (8) Lv2_FlyerFrames_8C01<br>04:8C09 (7) Lv2_FlyerFrames_8C09 | lo/hi spacing 7; scripts and frame lists start at the pointer targets |
| L016 | 04:8BD7 (7) | Lv2_ScriptPtrLo_8BD7 | relabel or new evidence only |
| L016 | 06:9C88 (20)<br>06:9C9C (22) | 06:9C88 (16) Lv3_CoordinatePointers<br>06:9C98 (26) Lv3_CoordinatePairs | lowest pointer target is 9C98 |
| L016 | 07:B1E5 (7)<br>07:B1EC (29) | 07:B1E5 (4) Lv3_CreditsListLengths_B1E5<br>07:B1E9 (4) Lv3_CreditsListPtrHi_B1E9<br>07:B1ED (4) Lv3_CreditsListPtrLo_B1ED<br>07:B1F1 (24) Lv3_CreditsLineNumbers_B1F1 | X runs 4 to 1, so every operand is table-1 |
| L016 | 09:B932 (2)<br>09:B934 (10) | 09:B932 (12) Lv4_PuzzleChrBanks_B932 | one record array, operands +0 and +2 |
| L016 | 08:9ECA (17)<br>08:9EDB (4) | 08:9ECA (18) Lv4_SpriteFrameTable_9ECA<br>08:9EDC (3) Lv4_FloorYLo_9EDC | Y reaches $11; floor lists are one-based |
| screen | 1F:E18C (6)<br>1F:E192 (2)<br>1F:E194 (25) | 1F:E18C (33) BitMasks_E18C | split at absolute operands that name single elements |
| screen | 1F:E6DF (5)<br>1F:E6E4 (2)<br>1F:E6E6 (1) | 1F:E6DF (8) BitClearMasks_E6DF | split at absolute operands that name single elements |
| screen | 1F:EE82 (17)<br>1F:EE93 (9) | 1F:EE82 (18) CollisionRecordOperandHandlers<br>1F:EE94 (8) CollisionRecordLengths | the word $EF0C at EE92 is handler 8; lengths are one-based |
| screen | 1F:F4F8 (11)<br>1F:F503 (6)<br>1F:F509 (6)<br>1F:F50F (6)<br>1F:F515 (6)<br>1F:F51B (7) | 1F:F4F8 (6) ShotFrames_F4F8<br>1F:F4FE (6) ShotYOffsets_F4FE<br>1F:F504 (6) ShotXOffsetsRight_F504<br>1F:F50A (6) ShotXOffsetsLeft_F50A<br>1F:F510 (6) ShotSpeeds_F510<br>1F:F516 (6) ShotHeadings_F516<br>1F:F51C (6) ShotAttributes_F51C | seven one-based tables of 6 fill F4F8-F521 exactly; $F4F7 is the RTS before them |
| screen | 17:B95E (24) | 17:B95E (12) PairB_PoseRowOffsets17_B95E<br>17:B96A (12) PairB_PoseRowOffsets_B96A | two zero-ended lists, each read at table-1 |
| screen | 16:9B35 (19) | 16:9B35 (12) PairB_HandGraveXLo_9B35<br>16:9B41 (7) PairB_HandGraveSet_9B41 | Y at 9A98 is an X page; $9B34+$0D = 9B41 |
| screen | 11:AB75 (12) | 11:AB75 (1) Pair8_UnreadByte_AB75<br>11:AB76 (11) Pair8_SpawnParams_AB76 | loop base is AB76, Y = 10-0 |
| screen | 11:AE17 (6)<br>11:AE1D (42) | 11:AE17 (48) Pair8_MapSpotCoordinates_AE17 | start indices are 12 apart, so X and Y alternate in blocks of 6 |
| screen | 11:AE4F (8) | 11:AE4F (4) Pair8_StagesNeeded_AE4F<br>11:AE53 (4) Pair8_UnreadMasks_AE53 | index is masked to 0-3 at 11:B76A |
| screen | 10:8D5C (11) | 10:8D5C (8) Pair8_VramAddrLo_8D5C<br>10:8D64 (3) Pair8_UnreadBytes_8D64 | index is masked to 0-7 at 10:8DF7 |
| screen | 03:B5A6 (8) | 03:B5A6 (4) Lv1_SecondFlagBit_B5A6<br>03:B5AA (4) Lv1_UnreadBytes_B5AA | X is 0-3 in all entries of the routine |
| screen | 07:AFF3 (74) | 07:AFF3 (8) Lv3_ButtonSequence_AFF3<br>07:AFFB (66) Lv3_HiddenNames_AFFB | operands AFF2 (X from 8) and AFFB (CPX #$42) |
| screen | 05:A000 (26) | 05:A000 (8) Lv2_VramAddressesRest_A000<br>05:A008 (18) Lv2_VramPatch_A008 | X reaches 10 (CMP #$06 at 04:9F03) |
| screen | 04:9FFC (4) | Lv2_VramAddresses_9FFC | relabel or new evidence only |
| screen | 04:854B (8) | 04:854B (4) Lv2_UnreadZeros_854B<br>04:854F (4) Lv2_BoardStateTable_854F | loop base is 854F |
| screen | 01:A5EB (110) | 01:A5EB (6) Lv0_UnreadBytes_A5EB<br>01:A5F1 (104) Lv0_PlacedPositions_A5F1 | record base is A5F1; (last index $64)+4 = 104 |
| screen | 02:894A (2)<br>02:894C (13)<br>02:8959 (14) | 02:894A (3) Lv1_ParamTable_894A<br>02:894D (13) Lv1_LightningSky_894D<br>02:895A (13) Lv1_LightningClouds_895A | counter $05B1 is 1-13 when read |
| screen | 08:84F6 (4)<br>08:84FA (3)<br>08:84FD (4) | 08:84F6 (2) Lv4_StageFlags_84F6<br>08:84F8 (3) Lv4_InkColor1_84F8<br>08:84FB (3) Lv4_InkColor2_84FB<br>08:84FE (3) Lv4_InkColor3_84FE | Y = $07AF is 3-1 (set at 08:8C9E, zero is skipped at 08:83A1); step 1 gives the normal colours 11 16 28 |
| screen | 08:8F79 (7)<br>08:8F80 (5) | 08:8F79 (8) Lv4_MaskTable_8F79<br>08:8F81 (3) Lv4_FloorThresholds_8F81<br>08:8F84 (1) SpareReturn_08_8F84 | Y of the first table reaches 7; the second is one-based |
| screen | 08:850A (23) | 08:850A (21) Lv4_SpritePalettes_850A<br>08:851F (1) Lv4_PlacedOrdinal_851F<br>08:8520 (1) Lv4_PlacedXHiZero_8520 | the highest index is $14 |
| screen | 14:8D31 (16) | 14:8D31 (8) SfxNoteList_8D31<br>14:8D39 (8) SfxNoteList_8D39 | two pointers, 8 apart |

Points where the present comments are likely wrong:
- 1F:F4F8-F521 is seven tables of 6 (frame, Y offset, X offset right, X offset left, speed, heading, attributes) for shot types 1-6. All were one entry off.
- 08:84F8, 84FB and 84FE are three colours for steps 1-3; 84F6 is only two bytes of stage flags.
- 02:894D and 895A have 13 steps each, and 02:894A has three bytes.
- 11:AE17 is four blocks of 6 X bytes and 6 Y bytes, not one X table and one Y table.
- 1F:EE82 has nine handlers; record lengths start at 1F:EE94 with type 1.
- 1F:E18C is one 33-entry bit mask table and 1F:E6DF one 8-entry clear mask table.
- 08:8F11 is the end byte of the last walker script; SquirtPrizes starts at 08:8F12.
- L017 is still open and unchanged.

## Doubts
- 08:8F84 could be a stray data byte. The case for RTS is the pattern, not a reference.
- The screen proves where an operand points. Whether an index can be 0 was read from the code for each table that follows other data, not proven by execution.
- Bytes split off without a reader: 01:A5EB (6), 03:B5AA (4), 04:854B (4), 08:851F (1), 10:8D64 (3), 11:AB75 (1), 11:AE53 (4). They stay Data.
- Toolkit: no new issues; see analysis/toolkit-issues.md.

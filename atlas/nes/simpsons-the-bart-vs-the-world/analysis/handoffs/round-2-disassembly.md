# Round 2 disassembly handoff

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Checkpoint `pass-005`, verified byte identical. Execution coverage (separate): 38085 of 73287 code bytes (52.0%), 12273 by controller
input alone. Reasons for every decision: analysis/investigation.md, last section.

## For commentary
Machine-readable list: `analysis/round-2-changes.json`. Each entry of `changes` has `lead` and `action`:
| action | Fields | Meaning |
|---|---|---|
| unknown->Code | address, length, label, confidence | L010, seven bytes |
| split | before[], after[] (address, length, label) | L011, L012: old regions replaced by new ones |
| reader, relabel, rename | address, label_before, label | same bytes, new label or evidence |
| provenance | label, pieces[] (address, length, observed) | coverage only. The code is unchanged; new `Loc_` labels only mark where executed and unexecuted parts meet. No comment work needed. |

### Newly classified (L010)
- 00:9661 `SpareReturn_00_9661`
- 04:936A `SpareReturn_04_936A`
- 06:902D `SpareReturn_06_902D`
- 07:AE0A `SpareReturn_07_AE0A`
- 08:84D6 `SpareReturn_08_84D6`
- 09:A7E8 `SpareReturn_09_A7E8`
- 1F:E66E `SpareReturn_1F_E66E`

Comments that say "unknown" or "stays unknown" for these bytes are out of date. Say "unused RTS, inferred; no caller found". Keep that wording
for 08:84D6 in particular, which has the weakest support.

### Splits (L011, L012)
| Before | After |
|---|---|
| 14:851B (34)<br>14:853D (20) | 14:851B (36) DrumTable<br>14:853F (18) NoiseEnvelopePointers |
| 1E:D05A (34)<br>1E:D07C (20) | 1E:D05A (36) UnusedDrumTableCopy<br>1E:D07E (18) UnusedNoisePointerCopy |
| 17:A7AF (84) | 17:A7AF (12) PairB_ParamTable_A7AF<br>17:A7BB (72) PairB_FourByteLists_A7BB |
| 14:9137 (127) | 14:9137 (35) InstrumentEnvelopeLengths<br>14:915A (92) InstrumentEnvelopes |
| 02:89B0 (52) | 02:89B0 (7) Lv1_BgPaletteTable_89B0<br>02:89B7 (6) Lv1_RoomSwapPair_89B7<br>02:89BD (6) Lv1_RoomSwapPair_89BD<br>02:89C3 (32) Lv1_UnreadOrdinals_89C3<br>02:89E3 (1) Lv1_PlacedXHiZero_89E3 |
| 03:B663 (36) | 03:B663 (12) Lv1_Param0668Table_B663<br>03:B66F (24) Lv1_UnreadRecords_B66F |
| 00:8C75 (130) | 00:8C75 (6) Lv0_BlockScript_8C75<br>00:8C7B (67) Lv0_BlockScript_8C7B<br>00:8CBE (8) Lv0_BlockScript_8CBE<br>00:8CC6 (26) Lv0_BlockScript_8CC6<br>00:8CE0 (23) Lv0_BlockScript_8CE0 |
| 08:84F3 (7) | 08:84F3 (3) Lv4_FloorLines_84F3<br>08:84F6 (4) Lv4_StageFlagsMaskRecords_84F6 |

### Points the source comments should reflect
- 08:84F3, 08:9551 and 08:84D7 are line lists for floors 1-3, floors being $F0 apart. The last one has no reader.
- 02:89B7 and 02:89BD: each holds two 3-byte records (room, vertical scroll), chosen by scroll direction.
- DrumTable has nine records of 4 bytes; the pointer table starts at 14:853F and is read with base $853D.
- 14:919E, the last instrument envelope, continues through the table at 14:91B6.
- 03:B66F: 4 records of 6 bytes, no reader. 16:9E03 has nine frames and a reader (the source says seven and no reader).
- The corrections listed for commentary in round-1-redirect.md still apply.

### Fixed labels renamed (L013)
| Address | Before | After |
|---|---|---|
| 1F:FA8C | PlaySongFar | SaveRegisters |
| 1F:FAC7 | PlaySoundFar | PlaySong |
| 1F:FADA | Sub_1F_FADA | PlaySfx |
| 1E:D46C | WaitFrame | AdvanceRandom |
| 1E:D479 | Sub_1E_D479 | WaitFrame |
| 1F:F3A9 | Sub_1F_F3A9 | SetObjectHeading |
| 1F:F3B3 | Sub_1F_F3B3 | SetObjectSpeed |
| 17:B013 | PlayerStateDispatch | PlayerModeHandlers |
| 1F:ECBB | Fixed_TriggerHandler_1F_ECBB | LeaveStage |
| 1F:ECAC | Loc_1F_ECAC | FinishStage |

The labels `RoomNN_MetatileTopRight` and `RoomNN_MetatileBottomLeft` are swapped in the map for all 22 rooms. The names in
commentary/source were already right.

## Not done
- No caller or execution for the seven RTS bytes; none can be expected.
- Coverage is sampled. No full playthrough by input alone was made.
- No lead is ready. L014 (no reader), L003 and L009 (no caller) reopen only with new evidence.
- Toolkit: no new issues; see analysis/toolkit-issues.md.

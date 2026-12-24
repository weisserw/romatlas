# Round 2 disassembly handoff

**Status:** finished. **Checkpoint:** `maps/pass-004.json`, `generated/pass-004`; same map as `analysis/state.json` and `maps/current.json`.
**Verification:** rebuild byte-identical (`analysis/pass-004-verification.json`); `map.validate` ok.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

## Outcome
- CM-001 to CM-003 and RD-001 to RD-005 were checked against the ROM bytes. All hold and are applied; none was rejected.
- Every byte has the same kind (code, data, image) as in pass-003. Per-bank counts are unchanged (`analysis/progress.md`).
- 70 of 3,450 regions differ from pass-003: 22 from the proposals (one of them removed), 48 from added execution evidence.
- The only offset or length change is the merge of 3182 into 3181. Id 3182 is retired, so no other id moved.
- RD-005 is worded more narrowly than proposed, and the optional border move was not made. Reasons: `analysis/investigation.md`, round 2.

## Regions changed by the proposals (22)
| Id | Address | File offset | Length | Kind | Label now | Changed | Lead |
|---|---|---|---|---|---|---|---|
| 8 | 5:$B800 | 47120 | 2048 | Data | `Residue_5` | evidence | RD-005 |
| 12 | 8:$B000 | 69648 | 4096 | Data | `Residue_8` | evidence | RD-005 |
| 42 | 10:$B781 | 87953 | 2175 | Data | `Residue_10` | evidence | RD-005 |
| 43 | 11:$A000 | 90128 | 4096 | Data | `Residue_11A` | evidence | RD-005 |
| 44 | 11:$B000 | 94224 | 4096 | Data | `Residue_11B` | evidence | RD-005 |
| 45 | 12:$A000 | 98320 | 4096 | Data | `Residue_12A` | evidence | RD-005 |
| 46 | 12:$B000 | 102416 | 4096 | Data | `Residue_12B` | evidence | RD-005 |
| 128 | 13:$9833 | 112707 | 1997 | Data | `Residue_13` | evidence | RD-005 |
| 181 | 14:$8A59 | 117353 | 1447 | Data | `Residue_14A` | evidence | RD-005 |
| 182 | 14:$9000 | 118800 | 4096 | Data | `Residue_14B` | evidence | RD-005 |
| 222 | 15:$B519 | 128297 | 2791 | Data | `Residue_15` | evidence | RD-005 |
| 585 | 18:$A99F | 149935 | 250 | Code | `sub_12_A99F` | evidence | CM-003 |
| 892 | 20:$8509 | 165145 | 176 | Data | `ObjectHalfHeight` | label was `ObjectHitboxH`; evidence | CM-002 |
| 893 | 20:$85B9 | 165321 | 176 | Data | `ObjectHalfWidth` | label was `ObjectHitboxV`; evidence | CM-002 |
| 1859 | 23:$AE61 | 192113 | 89 | Code | `sub_17_AE61` | evidence | CM-003 |
| 1860 | 23:$AEBA | 192202 | 44 | Code | `sub_17_AEBA` | evidence | CM-003 |
| 2100 | 24:$9A19 | 203305 | 53 | Data | `PasswordGridPackets` | label was `Tbl_24_9A19`; evidence; confidence 0.95 to 1.0 | CM-001 |
| 2741 | 28:$9822 | 235570 | 12 | Code | `StaleShiftObjectsLeftTail_28` | label was `StaleSlotLoopTail_28`; evidence; confidence 0.85 to 0.95 | RD-001 |
| 2743 | 28:$984B | 235611 | 5 | Code | `StaleMaskShotRequest_28` | label was `StaleAndStore_28`; evidence; confidence 0.85 to 0.95 | RD-002 |
| 3181 | 30:$DE24 | 253492 | 438 | Data | `StaleScreenMap_30` | length was 433; evidence | RD-004 |
| 3182 | 30:$DFD5 | 253925 | 5 | Data | `StaleZeros_30` | **removed**, merged into 3181 | RD-004 |
| 3183 | 30:$DFDA | 253930 | 38 | Code | `StaleCollisionLookup_30` | evidence; confidence 0.85 to 0.98 | RD-003 |

## Regions changed by execution evidence only (48)
The redirect round's 244 opcode starts were merged into `analysis/observed.json`. This raised the observed count in the evidence text, and in some regions the confidence (to 1.0) or provenance (to Observed). All of it comes from artificially entered boss rooms. Labels, kinds and bounds are the same, so no commentary text depends on these.

| Id | Address | File offset | Length | Label | Changed |
|---|---|---|---|---|---|
| 647 | 19:$A6B9 | 157385 | 16 | `sub_13_A6B9` | confidence, evidence |
| 648 | 19:$A6C9 | 157401 | 1 | `sub_13_A6C9` | provenance, confidence, evidence |
| 650 | 19:$A6F1 | 157441 | 14 | `sub_13_A6F1` | confidence, evidence |
| 651 | 19:$A6FF | 157455 | 26 | `sub_13_A6FF` | confidence, evidence |
| 656 | 19:$A762 | 157554 | 25 | `sub_13_A762` | confidence, evidence |
| 695 | 19:$AA04 | 158228 | 6 | `sub_13_AA04` | provenance, confidence, evidence |
| 723 | 19:$ABF0 | 158720 | 59 | `sub_13_ABF0` | confidence, evidence |
| 725 | 19:$AC34 | 158788 | 26 | `sub_13_AC34` | confidence, evidence |
| 744 | 19:$AFA8 | 159672 | 12 | `sub_13_AFA8` | provenance, confidence, evidence |
| 747 | 19:$B004 | 159764 | 1 | `sub_13_B004` | provenance, confidence, evidence |
| 748 | 19:$B005 | 159765 | 84 | `sub_13_B005` | confidence, evidence |
| 760 | 19:$B128 | 160056 | 26 | `sub_13_B128` | confidence, evidence |
| 761 | 19:$B142 | 160082 | 22 | `sub_13_B142` | confidence, evidence |
| 772 | 19:$B207 | 160279 | 119 | `sub_13_B207` | evidence |
| 779 | 19:$B39C | 160684 | 81 | `sub_13_B39C` | confidence, evidence |
| 780 | 19:$B3ED | 160765 | 65 | `sub_13_B3ED` | confidence, evidence |
| 785 | 19:$B491 | 160929 | 87 | `sub_13_B491` | confidence, evidence |
| 787 | 19:$B50D | 161053 | 20 | `sub_13_B50D` | confidence, evidence |
| 797 | 19:$B5B7 | 161223 | 14 | `sub_13_B5B7` | confidence, evidence |
| 798 | 19:$B5C5 | 161237 | 19 | `sub_13_B5C5` | confidence, evidence |
| 799 | 19:$B5D8 | 161256 | 8 | `sub_13_B5D8` | confidence, evidence |
| 806 | 19:$B68A | 161434 | 51 | `sub_13_B68A` | confidence, evidence |
| 807 | 19:$B6BD | 161485 | 22 | `sub_13_B6BD` | confidence, evidence |
| 838 | 19:$BAD2 | 162530 | 97 | `sub_13_BAD2` | confidence, evidence |
| 855 | 19:$BD27 | 163127 | 38 | `sub_13_BD27` | confidence, evidence |
| 856 | 19:$BD4D | 163165 | 35 | `sub_13_BD4D` | confidence, evidence |
| 857 | 19:$BD70 | 163200 | 31 | `sub_13_BD70` | confidence, evidence |
| 860 | 19:$BDBB | 163275 | 33 | `sub_13_BDBB` | confidence, evidence |
| 1910 | 23:$B449 | 193625 | 6 | `sub_17_B449` | provenance, confidence, evidence |
| 1913 | 23:$B47C | 193676 | 1 | `sub_17_B47C` | provenance, confidence, evidence |
| 1915 | 23:$B48E | 193694 | 25 | `sub_17_B48E` | confidence, evidence |
| 1916 | 23:$B4A7 | 193719 | 8 | `sub_17_B4A7` | confidence, evidence |
| 1918 | 23:$B4B0 | 193728 | 27 | `sub_17_B4B0` | provenance, confidence, evidence |
| 1920 | 23:$B4EB | 193787 | 6 | `sub_17_B4EB` | provenance, confidence, evidence |
| 1923 | 23:$B523 | 193843 | 29 | `sub_17_B523` | confidence, evidence |
| 1925 | 23:$B553 | 193891 | 42 | `sub_17_B553` | confidence, evidence |
| 1926 | 23:$B57D | 193933 | 24 | `sub_17_B57D` | confidence, evidence |
| 1927 | 23:$B595 | 193957 | 56 | `sub_17_B595` | confidence, evidence |
| 1928 | 23:$B5CD | 194013 | 54 | `sub_17_B5CD` | confidence, evidence |
| 1929 | 23:$B603 | 194067 | 137 | `sub_17_B603` | confidence, evidence |
| 1931 | 23:$B69A | 194218 | 45 | `sub_17_B69A` | confidence, evidence |
| 1933 | 23:$B6E4 | 194292 | 19 | `sub_17_B6E4` | confidence, evidence |
| 1934 | 23:$B6F7 | 194311 | 30 | `sub_17_B6F7` | confidence, evidence |
| 2473 | 26:$81B3 | 213443 | 136 | `sub_1A_81B3` | evidence |
| 2762 | 29:$A3B4 | 238532 | 41 | `sub_1D_A3B4` | provenance, evidence |
| 3088 | 30:$C4BC | 246988 | 253 | `sub_1E_C4BC` | confidence, evidence |
| 3092 | 30:$C68A | 247450 | 271 | `sub_1E_C68A` | evidence |
| 3110 | 30:$CA5D | 248429 | 30 | `sub_1E_CA5D` | evidence |

## For the commentary worker
- `commentary/` was not touched and still follows pass-003. `commentary/baseline.json`, `phase1-state.json` and `source/mapping.json` hold the old labels and region 3182.
- Merge `Data_StaleZeros` (30:$DFD5) into `Data_StaleScreenMap`: 438 bytes, the complete end of the live map. The note in `commentary/notes/bank_30.txt` says 432 bytes.
- Open leads: RD-006 to RD-012, and the commentary parts of RD-001 and RD-003.
- For RD-005, keep "never written memory" as an inference in comments too. The lead's addresses use $8000 as the base of banks 5 and 8; the map and commentary use $A000, so 8:$8DEC is $ADEC and 5:$9713 is $B713.

## Unresolved
Nothing new. Origin of the noise blocks and entry points of routines without a caller stay open (`analysis/investigation.md`).

## Toolkit
No toolkit issues found in this pass. Earlier entries TK-001 to TK-003 in `analysis/toolkit-issues.md` stand; none blocks work.

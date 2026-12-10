# Round 4 disassembly handoff (pass-004)

- Input pass-003 + ready leads L-019..L-021. Checkpoint pass-004 -> maps/pass-004.json
  (sha256 534c5b6769665eda...33d6 = maps/current.json), generated/pass-004,
  analysis/pass-004-verification.json ok=true, byte_identical=true. map.validate ok, state saved,
  server stopped, ROM unchanged. No new toolkit issues (analysis/toolkit-issues.md).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 55,462 (Obs 37,378 / Static 18,084), Data 69,980; 1,710 regions. Only kind change: 0x16E72+60 Data->Code.
Map labels left null (names in region comments as "Proposed name"), as before.

## Changed physical ranges (file offsets, end exclusive; all others unchanged from pass-003)
| Old region | New range | Kind / prov / conf | Proposed name |
|---|---|---|---|
| 1469 0x16E72+60 Data | 0x16E72-0x16EAE ($AE62, ctx [10,11,14,15]) | Code Static 0.85 | LoadBatterLook_SpecialPick_Unref |
| 1404 0x6FB1+2858, 1587 0x7ADB+9, 1405 0x7AE4+1141 | 0x6FB1-0x721F | Data (generic, old evidence) | (DrawBatteryData head) |
|  | 0x721F-0x72AB ($B20F, bank 3) | Data Static 0.9 | PitcherSpriteTable |
|  | 0x72AB-0x7F59 ($B29B-$BF48) | Data Static 0.85 | PitcherSpriteData |
| 1375 0x2FDC+601, 1585 0x3235+37, 1376 0x325A+3321 | 0x2FDC-0x3013 | Data (generic, old evidence) | (DraftPlayerData) |
|  | 0x3013-0x3413 ($B003, bank 1) | Data Static 0.9 | FieldSelectNametable |
|  | 0x3413-0x3813 ($B403) | Data Static 0.9 | DraftNametable |
|  | 0x3813-0x3F53 | Data (generic, old evidence) | (BuildBattingViewScreen data) |

## Lead outcomes
- L-019, L-020, L-021 verified/applied (details analysis/investigation.md "Round 4"; tool analysis/pass-004/apply.py;
  stats analysis/pass-004/stats.txt; audit analysis/pass-004/audit.txt clean).

## For commentary
Convert the $AE62 .incbin note into commented code (all exits go to $AE9E, not "$AEA2"); DrawBattery operand
DrawBatteryData+622 -> PitcherSpriteTable; replace the two "reader not known" notes ($B24A, $BAD4).

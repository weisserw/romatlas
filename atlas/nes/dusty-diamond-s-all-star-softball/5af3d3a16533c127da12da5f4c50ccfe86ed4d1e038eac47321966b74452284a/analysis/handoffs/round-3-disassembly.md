# Round 3 disassembly handoff (pass-003)

- Input pass-002 + ready leads L-015..L-017. Checkpoint pass-003 -> maps/pass-003.json
  (sha256 c8aaa6cc14c552b4...ab28 = maps/current.json), generated/pass-003,
  analysis/pass-003-verification.json ok=true, byte_identical=true. map.validate ok, state saved,
  server stopped, ROM unchanged. No new toolkit issues (analysis/toolkit-issues.md).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 55,402 (Obs 37,378 / Static 18,024), Data 70,040; 1,709 regions. Only kind change: 0x1D790 Data->Code.
Map labels left null (names in region comments as "Proposed name"), as in pass-002.

## Changed physical ranges (all others carried unchanged from pass-002)
| Old region | New ranges (file offsets, end exclusive) | Kind / prov / conf | Proposed name |
|---|---|---|---|
| 1498 0x1D770+33 Data | 0x1D770-0x1D790 | Data Static 0.9 | SceneFrameTable |
|  | 0x1D790-0x1D791 ($D780, [_,_,14,15]) | Code Static 0.9 | SceneFrame_None (RTS) |
| 1385 0x4C09+57, 1581 0x4C42+12, 1386 0x4C4E+123 | 0x4C09-0x4C39 | Data Static 0.9 | HitPowerTable |
|  | 0x4C39-0x4C49 | Data Static 0.9 | HitPowerRowPtrs |
|  | 0x4C49-0x4CC9 | Data Static 0.9 | HitPowerRows |
| 1464 0x1454F+1036 | 0x1454F-0x145E2 | Data (generic, old evidence) | (BatterSpriteDataA start) |
|  | 0x145E2-0x14612 | Data Static 0.85 | BatterPoseTables |
|  | 0x14612-0x14792 | Data Static 0.85 | BatterPoseSwingPtrs |
|  | 0x14792-0x1495B | Data (generic) | - |
| 1467 0x1587E+1938 | 0x1587E-0x15F96 | Data (generic) | (BatterSpriteDataB start) |
|  | 0x15F96-0x15FC2 | Data Static 0.85 | BatterLookTable |
|  | 0x15FC2-0x16010 | Data Static 0.85 | BatterLookSwingPtrs (part 1) |
| 1468 0x16010+3521 | 0x16010-0x16122 | Data Static 0.85 | BatterLookSwingPtrs part 2 |
|  | 0x16122-0x161CB | Data (generic) | (BatterSpriteDataC start) |
|  | 0x161CB-0x16257 | Data Static 0.85 | SpecialBatterTable |
|  | 0x16257-0x16DD1 | Data (generic) | - |

## Lead outcomes
- L-015 verified/applied (structural Static; artificial e2 fetch noted separately; natural reachability unknown).
- L-016 verified/applied. L-017 verified/applied (B_L1 22 = BatterLook domain 0..21 from player records;
  C_L1 70 = PlayerRecordPtrs count). L-018 rejection kept.
- Details: analysis/investigation.md "Round 3"; tool analysis/pass-003/apply.py; stats analysis/pass-003/stats.txt.

## For commentary
Carry names/comments by physical identity; update region markers for the ranges above (old notes
"tail ... exact end not established" for HitPowerTable and the "RTS inside data" note for
SceneFrame_None are now resolved). Commentary references such as BatterSpriteDataB+1816 /
BatterSpriteDataC+443 / HitPowerTable+48 now coincide with new region starts.

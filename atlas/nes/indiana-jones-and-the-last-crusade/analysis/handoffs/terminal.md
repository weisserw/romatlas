# Indiana Jones and the Last Crusade — terminal incomplete

ROM classification: 99.99% (262146 / 262160 bytes classified; 14 bytes unknown).

The pass-003 map has 2,423 evidence-bearing annotations for 68,960 code bytes and 193,186 non-code bytes, including the 16-byte header. The configured release binary validated both the store and portable map. The checkpoint rebuilt byte for byte. The frozen commentary baseline matches the current map and state. Map SHA-256 is 1cc8c70b3d2ee46207574c84db7899493e408e3a26b8b9d17dc26e9e28b7746e.

## Residuals

Physical hexadecimal file offsets include the header. All entries are single bytes except the three consecutive returns at C104 through C106 inclusive. Bank numbers are decimal physical 8 KiB pages.

| Bank | Physical positions | Ambiguity |
|---|---|---|
| 6 | C010, C104–C106, C399, C5E4, CC64 | 60 may be an independent return or a separator. Neighboring returns have both code and data counterparts. |
| 12 | 1801F | 40 may align video setup or represent a displaced interrupt return. |
| 12 | 190EC, 19E33 | 60 lies just outside the indexed planes or packed prediction base. |
| 14 | 1D171 | 60 between a return and gauge logic lacks a distinct entry contract. |
| 14 | 1D28A, 1D297 | EA precedes a selected NOP in each case. Extra instruction space and separation both fit. |
| 31 | 3FB83 | 60 before the split setup has no discriminating stack contract. |

[Rejection review](../redirect/r3-seams/review.md) and [coordinator decision](../progress.md) explain the scope of the comparisons. Resume only if a changed inference or evidence can discriminate a remaining boundary. No ready leads remain.

## Lead outcomes and reachability

All six proposals were accepted as static. [Round 1](../redirect/r1-contracts/review.md) supplied R1-frame-hook at E1C0, R1-motion at EEA8–EEA9 and R1-delay at 3FC49–3FC61. The delay has an observed alternate entry at CPU $FC52. [Round 2](../redirect/r2-scene/review.md) supplied R2-irq-fixed, R2-irq-copies and R2-scene-pair. The sixteen IRQ returns require the high mapping for each page. Ship and tank returns at 1462A and 1C5AD are inferred from their position and stack contract. No direct invocation was established.

[Scenarios](../scenarios.json) yielded 5,671 distinct ordinary opcode starts and 11,726 total with artificial routes, spanning 25,374 instruction bytes. Observed annotations account for 21,303 bytes. Ordinary play reached the ship. Edited scenarios included the Venice puzzle, castle, tank, motorcycle, temple grid, Grail and sunset. The leap and natural ending route remain unverified. No toolkit issues found.

See [investigation](../investigation.md), [commentary](../../commentary/progress.md) and [uncertainties](../../commentary/uncertainties.md). Historical line references refer to the source for that round. Checkpoints, raw traces and scripts are local evidence. Structural status remains incomplete independently of editorial acceptance.

[Final editorial acceptance](round3-editorial.md) passed with 2,435 regions and 3,095 units. The [audit](../../commentary/audit.json) confirms a byte-identical rebuild of the reviewed source. The quest and movie resource prefix has been added to the reading copy.

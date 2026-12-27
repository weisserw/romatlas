# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly pass 001 — incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Code 34220, data including text and header 227932. 1047 regions with evidence. Observed 5423 unique opcode starts (11503 instruction bytes), including 3251 starts in natural windows. No editorial review yet.

Unresolved single bytes (file hex, 16 KiB pair and CPU address) $280CC (A:$80BC), $387A8 (E:$8798), $3A363 (E:$A353), $3A36F (E:$A35F), $3B7C2 (E:$B7B2), $3BCB0 (E:$BCA0), $3BFA5 (E:$BF95), $3C094 (F:$C084).

| Physical 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 64 | 8128 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 64 | 8128 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 64 | 8128 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 613 | 7579 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 64 | 8128 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 64 | 8128 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 64 | 8128 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 64 | 8128 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 64 | 8128 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 64 | 8128 | 8192 | 0 |
| 20 | 3647 | 4544 | 8191 | 1 |
| 21 | 64 | 8128 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 64 | 8128 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 64 | 8128 | 8192 | 0 |
| 26 | 1531 | 6661 | 8192 | 0 |
| 27 | 2816 | 5376 | 8192 | 0 |
| 28 | 3527 | 4664 | 8191 | 1 |
| 29 | 6959 | 1228 | 8187 | 5 |
| 30 | 7752 | 439 | 8191 | 1 |
| 31 | 6607 | 1585 | 8192 | 0 |

[Pass 001 evidence, remaining tests and handoff](d1/handoff.md). No incoming leads. Verified vectors, dispatch tables, static paths, generic records and broad gameplay including artificial ending, duel and battle. Initial title input and password blink failures superseded by successful tests in [scenarios](scenarios.json). Unresolved isolated RTS/RTI roles require structural review. [Internal state](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-001.json) and [byte-identical verification](pass-001-verification.json) saved. [Toolkit issues](toolkit-issues.md) records one confirmed input diagnostic bug, NES-01, with workaround. No blocker.

## Disassembly pass 002 — incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Internal map has 1054 regions with evidence, 34227 code and 227932 data bytes including header and text. [Independent review](d2/handoff.md) verified R1-01 through R1-05 as seven Static RTS suffixes using routine bounds, stack contracts and comparative layout. R1-06 still blocked at file $3C094, resident $C084, ambiguous interrupt stub or residue. No further connected gaps. [Scenarios](scenarios.json) reused through wedding, battle and duel. Unchanged execution coverage of 5423 opcode starts (11503 bytes), including 3251 natural starts. Commentary refresh pending.

| Physical 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 64 | 8128 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 64 | 8128 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 64 | 8128 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 613 | 7579 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 64 | 8128 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 64 | 8128 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 64 | 8128 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 64 | 8128 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 64 | 8128 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 64 | 8128 | 8192 | 0 |
| 20 | 3648 | 4544 | 8192 | 0 |
| 21 | 64 | 8128 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 64 | 8128 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 64 | 8128 | 8192 | 0 |
| 26 | 1531 | 6661 | 8192 | 0 |
| 27 | 2816 | 5376 | 8192 | 0 |
| 28 | 3528 | 4664 | 8192 | 0 |
| 29 | 6964 | 1228 | 8192 | 0 |
| 30 | 7752 | 439 | 8191 | 1 |
| 31 | 6607 | 1585 | 8192 | 0 |

Loaded and validated the [internal map](state.json) with seven additions, saved and [exported](../maps/current.json). [Pass-002 checkpoint](../maps/pass-002.json) matches both. [Byte-identical verification](pass-002-verification.json) passed. [Toolkit report](toolkit-issues.md) unchanged, one confirmed diagnostic bug NES-01 with workaround, no blocker.

## Round 3 disassembly — pass-003 with one authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user's batch exception to structural proof covers only the exact pass-002 complement `[[245908,1]]` (decimal file offset and length), physical [$3C094,$3C095) including the iNES header. Before writing, state and export matched pass-002. Unique coverage left one byte, within the ten-byte limit. In PRG bank 30 this is resident $C084 with effective slots [unknown, unknown, 30, 31]. Region 1055 records generic Data of unknown meaning via map.annotate, Manual confidence 0. The [R1-06 rejection review](redirect/r2/handoff.md) stands. The RTS at $C083 and called entry at $C085 fix the bounds, but $40 could be a spare RTI or incidental residue. No new structural or execution evidence. The exception accounts for one byte of the total. The other 262159 retain their original evidence.

All 1054 earlier regions are unchanged. Totals are 34227 code and 227933 other bytes including header and text. [Scenarios](scenarios.json) unchanged, 5423 observed opcode starts including 3251 natural starts. Loaded and validated [state](state.json) before and after annotation. Saved state, [export](../maps/current.json) and [pass-003](../maps/pass-003.json) match SHA-256 c25d0782ba9ae1bb16560882ac2353da2ca6d2fd0cafc974194db3ffd1910dae. Checkpoint validation and [byte-identical verification](pass-003-verification.json) passed against unchanged input. [Toolkit report](toolkit-issues.md) unchanged, NES-01 has a workaround. Next phase is commentary refresh for pass-003.

| Physical 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 64 | 8128 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 64 | 8128 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 64 | 8128 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 613 | 7579 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 64 | 8128 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 64 | 8128 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 64 | 8128 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 64 | 8128 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 64 | 8128 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 64 | 8128 | 8192 | 0 |
| 20 | 3648 | 4544 | 8192 | 0 |
| 21 | 64 | 8128 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 64 | 8128 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 64 | 8128 | 8192 | 0 |
| 26 | 1531 | 6661 | 8192 | 0 |
| 27 | 2816 | 5376 | 8192 | 0 |
| 28 | 3528 | 4664 | 8192 | 0 |
| 29 | 6964 | 1228 | 8192 | 0 |
| 30 | 7752 | 440 | 8192 | 0 |
| 31 | 6607 | 1585 | 8192 | 0 |

[Disassembly handoff](d3/handoff.md)

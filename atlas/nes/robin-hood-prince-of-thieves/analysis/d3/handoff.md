# Round 3 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user's batch exception to structural proof covers only the exact pass-002 complement `[[245908,1]]` (decimal file offset and length), physical [$3C094,$3C095) including the iNES header. Before writing, state and export matched pass-002. Unique coverage left one byte, within the ten-byte limit. In PRG bank 30 this is resident $C084 with effective slots [unknown, unknown, 30, 31]. Region 1055 records generic Data of unknown meaning via map.annotate, Manual confidence 0. The [R1-06 rejection review](../redirect/r2/handoff.md) stands. The RTS at $C083 and called entry at $C085 fix the bounds, but $40 could be a spare RTI or incidental residue. No new structural or execution evidence. The exception accounts for one byte of the total. The other 262159 retain their original evidence.

All 1054 earlier regions are unchanged. Totals are 34227 code and 227933 other bytes including header and text. [Scenarios](../scenarios.json) unchanged, 5423 observed opcode starts including 3251 natural starts. Loaded and validated [state](../state.json) before and after annotation. Saved state, [export](../../maps/current.json) and [pass-003](../../maps/pass-003.json) match SHA-256 c25d0782ba9ae1bb16560882ac2353da2ca6d2fd0cafc974194db3ffd1910dae. Checkpoint validation and [byte-identical verification](../pass-003-verification.json) passed against unchanged input. [Toolkit report](../toolkit-issues.md) unchanged, NES-01 has a workaround. Next phase is commentary refresh for pass-003.

[Per-bank counts](../investigation.md) reflect one new data byte in bank 30.

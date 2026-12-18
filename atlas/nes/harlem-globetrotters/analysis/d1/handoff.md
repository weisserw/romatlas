## Pass 001 · disassembly handoff

[Validated map](../../maps/pass-001.json) and [verification](../pass-001-verification.json) confirm a byte-identical rebuild under [generated/pass-001](../../generated/pass-001/game.asm). Internal map.validate passed before save/export. [Raw baseline](../baseline-verification.json) verified separately. Input e3c57874 unchanged. No incoming redirect leads. **No toolkit issues found** in this pass, see [report](../toolkit-issues.md).

Start commentary with analysis/state.json. [Flow](flow.json) gives per-start 16 KiB page, CPU address, length, predecessors, data references and inline barriers. [Replay](../scenarios.json) and [gameplay](../gameplay.md) list natural and patched routes. Code views use four effective 8 KiB slots. Fixed paths often omit switchable slots when immaterial to instruction identity. Do not infer the switchable bank from the 16 KiB page field alone for shared fixed code. Five isolated RTS bytes and one CLI remain ambiguous. See [ledger](../investigation.md) before redirect.
ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

Incomplete. 25860 code bytes and 236294 non-code bytes in 748 evidence-bearing regions. 2720 distinct traced ROM instruction starts spanning 5669 bytes. 5230 of these bytes have natural fetch evidence. Detail capacity intentionally zero. No aggregate loss or budget stops in retained captures. Source editorial review remains separate.

| Physical area | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 |
| PRG 01 | 54 | 8138 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 54 | 8138 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 54 | 8138 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 54 | 8138 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 54 | 8138 | 8192 | 0 |
| PRG 10 | 2622 | 5568 | 8190 | 2 |
| PRG 11 | 1355 | 6836 | 8191 | 1 |
| PRG 12 | 4136 | 4056 | 8192 | 0 |
| PRG 13 | 6107 | 2084 | 8191 | 1 |
| PRG 14 | 7565 | 625 | 8190 | 2 |
| PRG 15 | 3805 | 4387 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 2 disassembly · pass-002 · complete under batch exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The restored store, current map and pass-001 matched before editing. Each physical complement was exactly [[26206,1]], within the ten-byte limit. The only change via map.annotate is region 432, file [26206,26207) = [$665E,$665F), PRG3 +$064E, CPU [$E64E,$E64F) with MMC1 [0,1,2,3]. User-authorized generic Data, Manual confidence 0, meaning unknown. The other 65,551 bytes retain structural support across 431 unchanged regions.

D1-E64E remains ambiguous. The tail JMP at $E64B goes to $E6F1 and returns at $E714. The call from $E625 fixes the next entry at $E64F. These bounds leave $60, possibly a spare RTS or a literal. Prior comparisons, references and sampled bypasses do not decide between them. The exception closes the map gap only. No new gameplay, research, execution or dead-code claim. Retain the round 1 blocked hypothesis.

Bank | Code | Supported data | Manual data | Unknown
---|---:|---:|---:|---:
Header |0|16|0|0
PRG0 |5244|2948|0|0
PRG1 |3883|4309|0|0
PRG2 |3177|5015|0|0
PRG3 |1873|6318|1|0
CHR0–3 each 8 KiB |0|8192|0|0
Total |14177|51374|1|0

map.validate passed before and after. Saved analysis/state.json matches exported maps/current.json and maps/pass-002.json, SHA256 da5c0f585a9c10e543ed2a0f849bf09757f5e368779e2e207b6309eab82d8be4. Verified contiguous coverage and byte-identical rebuild of generated/pass-002. Input hash unchanged. Full current-source commentary next. No blockers, no toolkit issues found.

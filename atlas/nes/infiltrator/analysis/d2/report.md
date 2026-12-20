# Round 2 disassembly — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch fallback for the exact residual of up to ten bytes. Restored state and current map matched [pass-001](../../maps/pass-001.json) byte for byte. The internal complement and analysis.unknown both returned exactly [[49167,1],[114704,1]] in decimal physical offset and length, including the header. Only these map.annotate additions were made, both generic Data of unknown meaning with Manual provenance and zero confidence in an independent data role.

| Physical | Length | PRG | CPU | ID | Contrary static interpretation |
|---|---:|---:|---|---:|---|
|49167 ($C00F)|1|5|$BFFF|1187|ADC immediate opcode $69|
|114704 ($1C010)|1|14|$C000|1188|Immediate operand $01|

[Prior review](../redirect/r1/review.md) supports one ADC #$01 in [4/6/7,5,14,15] during the guard X distance calculation. [NES-01](../toolkit-issues.md) still prevents one Code view spanning these physical fragments. The exception resolves map coverage only. No independent data use or execution across the split is established. No further research or leads in this pass.

All 1,186 prior regions unchanged. Of 262,160 bytes, 18,940 are Code and 243,220 are other kinds including two fallback bytes. Header 16/16, each PRG bank 0–15 8192/8192, each CHR page 0–127 1024/1024. No unknowns in any bank. Execution sample unchanged.

map.validate passed and analysis.unknown returned zero. State, current export and [pass-002](../../maps/pass-002.json) match SHA-256 7e7a71015a9c630ed22c9e4d032836caebd7566cef4a2682dbe5c1ea3b2d206c. [Checkpoint](../pass-002-verification.json) passed and cmp confirmed the rebuilt image matches input/game.nes. Carry both caveats into commentary review of pass-002. Prior editorial acceptance covers pass-001.

## Bank counts after the exception

The [pass-001 bank table](../d1/report.md) still applies except for these two rows. Non-code totals here count the Manual entries according to their map kind. The execution column uses the same historical sample.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| 5 | 6,431 | 1,761 | 8,192 | 0 | 1,680 |
| 14 | 2,586 | 5,606 | 8,192 | 0 | 0 |

All 262,158 earlier classifications retain their original evidence. The two Manual entries account for the remaining bytes. The portable map and internal store both passed independent CLI validation.

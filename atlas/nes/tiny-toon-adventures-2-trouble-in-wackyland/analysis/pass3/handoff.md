## Round 3 disassembly — pass-003 with four user-authorized exceptions

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes four one-byte Manual Data exceptions. Structural evidence still supports 262,156 bytes. The other four have unknown meaning and remain ambiguous between an RTS and non-code. No new reachability, execution or data-use evidence. No new investigation, gameplay or changes to the historical lead decisions.

The restored state and current map each matched pass-002 exactly. Their physical complement including the header was `[[85130,1],[98432,1],[126294,1],[130530,1]]` in decimal offset and length. The user explicitly waived the structural proof requirement for these bytes only. Each contains $60. Applied map.annotate with Manual provenance, zero structural confidence and no label or execution view. Prior ambiguity from the [round 2 review](../redirect/r02-singletons/handoff.md) follows, using half-open hexadecimal file intervals and effective MMC3 slots in CPU order.

|ID and lead|Physical interval|Banks and CPU|Unresolved interpretation|
|---|---|---|---|
|1718 R1-Drop|[14C8A,14C8B)|10/11/14/15 $8C7A|Three words end here. A fourth would overlap DEC. No default return established.|
|1719 R1-AudioReturn|[18080,18081)|12/13/14/15 $8070|Both command slots already select the previous return.|
|1720 R1-VelocityReturn|[1ED56,1ED57)|*/*/14/15 $ED46|The parallel subtraction sequence supports only the preceding return.|
|1721 R1-ResetReturn|[1FDE2,1FDE3)|*/*/14/15 $FDD2|The mapper helper already returned and reset begins one byte later.|

All 1,717 earlier regions are unchanged. The 1,721 regions cover each physical byte exactly once. Code 58,589, Data 72,499, Image 131,072. Each PRG bank 0–15 and each CHR bank 0–15 has 8,192 classified and zero unknown. The header has 16 classified and zero unknown. PRG 10 gained one Data byte (678 total), PRG 12 one (4,816), PRG 15 two (1,041). Sampled code coverage remains 18,779 bytes.

map.validate passed before and after annotation. map.save, map.export and `python3 run.py checkpoint pass-003` succeeded. [Verification](../pass-003-verification.json) confirms a byte-identical rebuild. State, current map and [checkpoint](../../maps/pass-003.json) SHA-256 `0302de0650f2c5e505e006a31fb43be6610fdc71ad20e284fa8f7714d7080aab`. Unchanged input SHA-256 `116474caec50c47176fa5c729f5458a5afa0c35e85398a7a198a0da46e7c9319`. [Assembly](../../generated/pass-003/game.asm) SHA-256 `53738bbff7ffe30e7fc75d7b1f83275ce55465495b7abef8d4a6569b27d8ac49`. Current-source commentary and editorial review pending. [Toolkit report](../toolkit-issues.md) — no toolkit issues found.

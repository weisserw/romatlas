### Disassembly pass 4 — R3-storage verified

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-004](../../maps/pass-004.json) SHA-256 f0cb3d38a48bf924bbc042483ed5a45dda8f1da4eebd681560ee390d93505450. Internal and exported validation passed, [checkpoint rebuild](../pass-004-verification.json) byte-identical. All 517 regions have evidence, with no overlap or gaps. All 389 code regions and views unchanged. Structural classification complete, zero newly classified bytes.

Bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 00–03, 06–13 and CHR 00–15, each | 0 | 8192 | 8192 | 0
PRG 04 | 395 | 7797 | 8192 | 0
PRG 05 | 511 | 7681 | 8192 | 0
PRG 14 | 4562 | 3630 | 8192 | 0
PRG 15 | 6495 | 1697 | 8192 | 0
Total | 11963 | 250197 | 262160 | 0

[Independent review](../pass4/storage.py) confirms [R3-storage](../redirect/r3-review/handoff.md). [Ledger](../pass4/result.txt) lists region ID, PRG bank, conditional CPU address under [14,b,*,15], half-open PRG and CHR file ranges, and starting byte within tile. Nine spans match at +131072 over 41863 bytes. Five begin inside tiles. Keep the original neighboring record and bank bounds because equality can extend across them. Neither transmission direction nor active graphics use follows.

Three LDY/JSR pairs select Y=0,5,10 for pickup, deployment and hit at $EBD4, the actual routine entry in bank 15. $EC4B start and size words partition nominal storage in [14,*,13,15] at 106512, 107156, 110372 and 114453. A 251-byte zero suffix follows through 114704. The shifted registers predict overlaps of 1 and 17 bytes and omit 20 final nonzero bytes. Actual playback and suffix purpose unresolved. All refinements Static. [Lead history](../leads.json) records reopening criteria.

Reused [scenarios](../scenarios.json) through stairs, pursuit, trap controls, status and both artificial endings. No separate stages or boss identified. Replay would not distinguish nominal storage from DMA. Observed code remains 6114 bytes (5706 natural, 408 additional artificial), 5849 static. [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Hand off [pass-004 source](../../generated/pass-004/game.asm) for full commentary and audit. Refresh nine pattern explanations, SampleDirectory and the four regions replacing DeltaSamples. Preserve round 3 review.

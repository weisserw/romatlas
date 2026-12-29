# Pass-003 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is map coverage under the user's Round 3 exception. Evidence supports 262156 bytes (39850 code and 222306 non-code). The remaining 4 bytes count only by authorization. The user allowed generic Data of unknown meaning for the exact physical complement of pass-002, capped at ten bytes. A set difference and a sorted interval scan independently confirmed exactly `[[54566,1],[110067,1],[127772,2]]` in decimal offset/length pairs including the header. Applied map.annotate with Manual provenance, confidence 0.0, no labels or execution views.

| Region | Physical hex inclusive | CPU alias | MMC1 PRG slots | Prior ambiguity |
|---|---|---|---|---|
| 948 | 0D526 | $9516 | 6,7,14,15 | No separate queued target after the first writer table |
| 949 | 1ADF3 | $ADE3 | 12,13,14,15 | Four reward outcomes return before this position |
| 950 | 1F31C–1F31D | $F30C–$F30D | 2n,2n+1,14,15 | Palette exit precedes both positions and results entry follows both |

Reused the [pass-002 rejection review](../redirect/r2-slots/review.md). Every $60 could be a return stub or residue. Neither meaning, structural role nor reachability is established by this exception. All six [leads](../leads.json) remain verified. No new research, gameplay or execution claims.

Loaded and validated pass-002, validated changes, saved state and exported current.json. All 947 existing regions compare equal. The internal state, current export and [checkpoint](../../maps/pass-003.json) match SHA-256 5aadc731d216565e0218eb95c243a6d4027d479b3ca58a6fe7227a988cc04ab9. [Verification](../pass-003-verification.json) confirms [source](../../generated/pass-003/game.asm) rebuilt byte-identically against unchanged input. [NES-01](../toolkit-issues.md) remains nonblocking. 21 GiB free, no scratch created.

| Physical storage | Proven code | Proven non-code | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 1 | 24 | 8168 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 3 | 24 | 8168 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 5 | 1206 | 6986 | 0 | 8192 | 0 |
| PRG 6 | 5178 | 3013 | 1 | 8192 | 0 |
| PRG 7 | 1174 | 7018 | 0 | 8192 | 0 |
| PRG 8 | 1495 | 6697 | 0 | 8192 | 0 |
| PRG 9 | 1528 | 6664 | 0 | 8192 | 0 |
| PRG 10 | 3307 | 4885 | 0 | 8192 | 0 |
| PRG 11 | 339 | 7853 | 0 | 8192 | 0 |
| PRG 12 | 4331 | 3861 | 0 | 8192 | 0 |
| PRG 13 | 7466 | 725 | 1 | 8192 | 0 |
| PRG 14 | 7335 | 857 | 0 | 8192 | 0 |
| PRG 15 | 6443 | 1747 | 2 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 | 8192 | 0 |

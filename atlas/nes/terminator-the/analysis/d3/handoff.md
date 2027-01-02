## D3 • pass-003 • complete under the single user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

262,159 bytes retain structural evidence. The user explicitly waived structural proof only for the exact remaining decimal offset and length `[[80322,1]]`. A physical byte tally and sorted interval check over pass-002 independently confirmed that single gap, within the ten-byte limit, with no overlaps. The state, current map and pass-002 matched SHA-256 `a797639e469afd40497785d2804bdae96fda6ca186e03fd06fd5c6f6156be6ef` before editing.

R1-A remains unresolved. File [$139C2,$139C3), PRG bank 9, CPU $B9B2 in [8,9,14,15] contains $60. The preceding jump to StopActor supplies no return to this byte. PickupCoordinates begins at $B9B3 and its unsigned index cannot reach backward. The [R2 review](../redirect/r2-seams/review.md) and [boundary scan](../redirect/r2-seams/results.txt) leave a retained RTS and non-code residue plausible. The user's instruction alone authorizes generic Data of unknown meaning here. Via `map.annotate` added region 719, Manual provenance, confidence 0, no label or execution view. No claim of reachability or actual data use. All 718 earlier regions compare unchanged. No new research, gameplay, trace merge or lead retest.

27,256 code bytes and 234,904 other classified bytes including the one fallback. PRG 9 now has 2,738 code and 5,454 other bytes, zero unknown. Every other bank retains its D2 counts. All 719 regions have explanations and 82 have labels. Observed coverage remains 12,157 instruction bytes at 5,531 starts.

Internal `map.validate` passed before and after annotation. Saved state and current export match [pass-003](../../maps/pass-003.json) SHA-256 `25243ea2fdf1c364d067777b23a6dcbdead1cc0960f89fedcf85efdbe11e98d8`. Checkpoint map validation passed and [generated assembly](../../generated/pass-003/game.asm) [rebuilt byte-identically](../pass-003-verification.json) to the unchanged ROM SHA-256 `acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f`. [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Editorial review remains separate.

| Bank | Code | Other classified | Total classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 756 | 7436 | 8192 | 0 |
| PRG 1 | 1956 | 6236 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 641 | 7551 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 562 | 7630 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 174 | 8018 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 2738 | 5454 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 67 | 8125 | 8192 | 0 |
| PRG 12 | 1345 | 6847 | 8192 | 0 |
| PRG 13 | 3316 | 4876 | 8192 | 0 |
| PRG 14 | 7871 | 321 | 8192 | 0 |
| PRG 15 | 7830 | 362 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

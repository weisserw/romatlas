## Pass 003 · round 3 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

**Authorization.** The user explicitly authorized this batch of six residual bytes as generic Data of unknown meaning. The physical complement of pass-002 d51a4c2c matched exactly `[[31786,4],[45584,1],[57533,1]]` before editing, within the ten-byte limit. Three map.annotate calls added unlabeled Manual regions 1033–1035 with confidence 0.0. All 1,032 prior regions survived unchanged.

**Evidence limits.** The [round 2 review](../redirect/r2-islands/handoff.md) still leaves code versus data unresolved for these six bytes. The authorization supplies their classification. Independent structural evidence covers the other 262,154 bytes. Prior [lead outcomes](../leads.json) stand. No new research, gameplay, execution or reachability claims. The [routes](../scenarios.json) previously sampled 4,583 distinct physical instruction starts.

| Lead | Physical file range inclusive | CPU and effective PRG banks | Prior ambiguity |
|---|---|---|---|
| R1-flag | $07C2A–07C2D | $FC1A–FC1D [0,1,2,3] | Possible skipped test has no distinct effect or proven timing role. Literal bytes remain possible. |
| R1-wheel | $0B210 | $B200 [4,5,6,7] | A return lacks a selecting guard. No data layout established. |
| R1-color | $0E0BD | $E0AD [4,5,6,7] | The preceding color triple ends before this byte. Neither a spacer nor a return is established. |

All 1035 regions annotated. 44,721 code bytes (35,213 Static and 9,508 Observed), 217,439 non-code bytes including the six Manual bytes.

| PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 4663 | 3529 | 8192 | 0 |
| 1 | 8056 | 136 | 8192 | 0 |
| 2 | 6101 | 2091 | 8192 | 0 |
| 3 | 4894 | 3298 | 8192 | 0 |
| 4 | 3319 | 4873 | 8192 | 0 |
| 5 | 6326 | 1866 | 8192 | 0 |
| 6 | 3017 | 5175 | 8192 | 0 |
| 7 | 3273 | 4919 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 12 | 8180 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 12 | 8180 | 8192 | 0 |
| 12 | 1784 | 6408 | 8192 | 0 |
| 13 | 12 | 8180 | 8192 | 0 |
| 14 | 3240 | 4952 | 8192 | 0 |
| 15 | 12 | 8180 | 8192 | 0 |
| Header | 0 | 16 | 16 | 0 |
| CHR 0–15 each | 0 | 8192 | 8192 | 0 |

map.validate, save and export succeeded. Both saved maps passed CLI validation. State, current and [pass-003](../../maps/pass-003.json) share SHA-256 beb76a834f1343b94f159ff268ccb1fe158c6b58b4434497c4320519ff90dfb2. [Rebuild](../pass-003-verification.json) byte-identical, ROM hash unchanged. [Generated source](../../generated/pass-003/game.asm) awaits commentary and final editorial review. [Toolkit report](../toolkit-issues.md) — no toolkit issues found.

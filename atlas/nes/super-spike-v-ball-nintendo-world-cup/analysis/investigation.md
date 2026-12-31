# Investigation ledger

All eleven round 1 proposals were verified in pass-002. The [integrated redirect review](redirect/r2-edges/notes.md) found no remaining structural conflict.

## Round 1 disassembly → commentary, incomplete

ROM classification: 93.15% (488391 / 524304 bytes classified; 35913 bytes unknown).

Input initialized workspace with empty state. No incoming or produced lead IDs. [Baseline verified](baseline-verification.json). Internal map.validate, save and export succeeded. [pass-001](../maps/pass-001.json) validated and [verified byte-identical](pass-001-verification.json) for SHA-256 dbd8f793bd841cf967d499f80fd042b7abd40f7a6567db479ff081ccb984af4c. Map SHA-256 6598f854c784883c13688444d24983716c9a2200cf66c9b702dfa9b55a484060. [Generated assembly](../generated/pass-001/game.asm). All 1605 regions carry structural evidence, 71807 code and 416584 non-code bytes. Observed coverage distinct from classification includes 23500 instruction bytes at 11175 unique physical opcode offsets across natural and edited branches. [Exact 305 physical gaps](pass-001-gaps.json) as decimal half-open intervals. No editorial review yet. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

[Handoff and evidence](pass-001-notes.md) covers both games, static dispatch, mapper contracts, artificial endings, remaining ambiguity and stopping rationale. [Scenarios](scenarios.json) preserve routes and gains.

| Physical PRG bank | Code | Other classified | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 2195 | 5982 | 8177 | 15 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 1050 | 6873 | 7923 | 269 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 2730 | 5104 | 7834 | 358 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 6732 | 271 | 7003 | 1189 |
| 9 | 203 | 7989 | 8192 | 0 |
| 10 | 1990 | 5973 | 7963 | 229 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 5021 | 170 | 5191 | 3001 |
| 13 | 2542 | 1038 | 3580 | 4612 |
| 14 | 5865 | 38 | 5903 | 2289 |
| 15 | 4728 | 292 | 5020 | 3172 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 0 | 8192 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 0 | 8192 | 8192 | 0 |
| 20 | 2804 | 142 | 2946 | 5246 |
| 21 | 1481 | 6028 | 7509 | 683 |
| 22 | 4546 | 47 | 4593 | 3599 |
| 23 | 2061 | 4160 | 6221 | 1971 |
| 24 | 12 | 8180 | 8192 | 0 |
| 25 | 1833 | 5389 | 7222 | 970 |
| 26 | 2195 | 5982 | 8177 | 15 |
| 27 | 0 | 8192 | 8192 | 0 |
| 28 | 7238 | 134 | 7372 | 820 |
| 29 | 5567 | 371 | 5938 | 2254 |
| 30 | 5323 | 8 | 5331 | 2861 |
| 31 | 5691 | 141 | 5832 | 2360 |

Header 16 classified, 0 unknown. Each physical CHR bank 0–31 at 8 KiB has 8192 classified, 0 unknown.

## Round 1 redirect • r1-contracts

[Plan](redirect/r1-contracts/plan.md), [results and limits](redirect/r1-contracts/notes.md), [ledger](redirect/r1-contracts/ledger.json), [leads](leads.json). No prior rejected redirect leads. Extended direct-flow discovery by testing staged returns, caller-provided register and stack contracts, bounded transfer streams, displaced record selectors and equivalent routines across both halves. Every one of the 305 pass-001 gaps has a disposition, 35913 unknown bytes unchanged. 35912 ordinary proposed bytes plus a conditional one-byte dual-entry guard. Treat the lower FF-service calls and actual RAM copy origin as described in V3/X1. Independent review follows. No terminal claim.

## Round 2 disassembly → commentary, structural coverage complete, editorial work pending

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

[pass-001](../maps/pass-001.json) → [pass-002](../maps/pass-002.json). Internal map validated and saved, export equals state, [checkpoint verified byte-identical](pass-002-verification.json), [assembly](../generated/pass-002/game.asm). ROM SHA-256 dbd8f793bd841cf967d499f80fd042b7abd40f7a6567db479ff081ccb984af4c, map SHA-256 e53ba26bafe32adfac8ea18758e4c415198b5ecdef34905e28db466230186caa. All 1997 intervals contiguous with evidence. 83120 code, 178057 Data, 983 Text and 262144 Image. New structural coverage 11313 code and 24600 non-code. [Scenarios](scenarios.json) reused with no new runtime assertions. 11175 observed opcode offsets and 23500 observed instruction bytes including the interior TAY. [Toolkit report](toolkit-issues.md) NES-01 overlapping entry limitation retained. No new issues. [Handoff and checks](pass-002-notes.md), [lead history](leads.json), [evidence by group](redirect/r1-contracts/notes.md). No new IDs. All claims Static, no retry absent conflicting evidence. Review new intervals and changed boundaries before acceptance.

| Verified lead | Gain | Basis |
|---|---:|---|
| R1-V1 | 657 | Duplicated driver variants, screen and state flow, bounded 16-word list. |
| R1-V2 | 1418 | Side and band predicates agree with six thresholds and four-byte point records. |
| R1-V3 | 7613 | Pose and contact continuations, signed axis math and partner dispatch. Lower FF callees unverified. |
| R1-V4 | 5331 | Eight option slots, timed stage dispatch and staff character rows. |
| R1-X1 | 218 | Matching switch payloads copied into RAM and matching signature pairs. |
| R1-S1 | 5929 | Eight caption commands, 88 pointers and five seven-word class rows. |
| R1-S2 | 5570 | 32 exact transfer frames and twelve password strides. |
| R1-S3 | 970 | Six interaction words and eleven action words including the shared RTS. |
| R1-S4 | 3074 | 29 triples, synthetic return, field wrapper and signed arithmetic. |
| R1-S5 | 5132 | 32 nonzero plane pairs, screen streams, IRQ tables and five bank wrappers. |
| R1-S6 | 1 | Both branch outcomes and both decodings verified, Observed TAY retained explicitly within Static primary view. |

| Physical PRG bank | Code | Other classified | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 2210 | 5982 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 1211 | 6981 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 2898 | 5294 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 7224 | 968 | 8192 | 0 |
| 9 | 203 | 7989 | 8192 | 0 |
| 10 | 1990 | 6202 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 6944 | 1248 | 8192 | 0 |
| 13 | 6055 | 2137 | 8192 | 0 |
| 14 | 6389 | 1803 | 8192 | 0 |
| 15 | 5244 | 2948 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 0 | 8192 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 0 | 8192 | 8192 | 0 |
| 20 | 3285 | 4907 | 8192 | 0 |
| 21 | 2086 | 6106 | 8192 | 0 |
| 22 | 4691 | 3501 | 8192 | 0 |
| 23 | 2100 | 6092 | 8192 | 0 |
| 24 | 12 | 8180 | 8192 | 0 |
| 25 | 2215 | 5977 | 8192 | 0 |
| 26 | 2210 | 5982 | 8192 | 0 |
| 27 | 0 | 8192 | 8192 | 0 |
| 28 | 7289 | 903 | 8192 | 0 |
| 29 | 7014 | 1178 | 8192 | 0 |
| 30 | 5434 | 2758 | 8192 | 0 |
| 31 | 6416 | 1776 | 8192 | 0 |

Header 16 classified, zero code or unknown. CHR banks 0–31 each 8192 Image, zero code or unknown. Free 20 GiB, scratch 228 KiB.

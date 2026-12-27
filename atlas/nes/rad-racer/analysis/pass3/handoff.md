## Round 3 disassembly • pass-003 • complete under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

**Authorization.** The user explicitly authorized generic Data of unknown meaning for this batch of at most ten remaining bytes. A physical coverage scan including the header confirmed the exact pass-002 complement `[[115280,1],[115466,1]]`. Only those two one-byte ranges changed via map.annotate, both Manual with confidence 0 in fixed bank 14 [*,*,14,15].

| Lead | File inclusive | CPU | Region |
|---|---|---|---|
| RET1a | $1C250–$1C250 | $C240 | 456 |
| RET1b | $1C30A–$1C30A | $C2FA | 457 |

**Evidence.** The [prior review](../terminal.md) could not distinguish a spare RTS from a spacing byte in either case. Both hypotheses remain unresolved. The exception adds two accounting assignments and no structural proof. Evidence-backed coverage remains 131086 / 131088. All 455 prior regions match pass-002 exactly, including INTRO1. No research, gameplay or new reachability claims. Sampled instruction coverage remains 5,943 bytes, including 512 from artificial scenarios.

| 8 KiB bank | Code | Other classified | Total classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 135 | 8057 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 330 | 7862 | 8192 | 0 |
| 10 | 595 | 7597 | 8192 | 0 |
| 11 | 314 | 7878 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 6436 | 1756 | 8192 | 0 |
| 15 | 2208 | 5984 | 8192 | 0 |
| Total | 10018 | 121070 | 131088 | 0 |

Internal validation, export validation and [checkpoint](../../maps/pass-003.json) validation passed. State, current export and checkpoint share SHA-256 `e10760fe5a048f692ad248da3bc0344634dcf8fcd0405273d05cd7f49150ea77`. The [fresh rebuild](../pass-003-verification.json) matched the unchanged input byte for byte. [Toolkit issue NES-01](../toolkit-issues.md) remains unrelated to the exception. Commentary pending.

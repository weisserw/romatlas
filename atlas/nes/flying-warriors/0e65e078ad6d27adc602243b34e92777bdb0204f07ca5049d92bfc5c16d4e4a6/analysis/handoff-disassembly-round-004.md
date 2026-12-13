# Round004 disassembly handoff

## Round004 disassembly — independently accepted corrected batch
ROM classification: 99.36% (260481 / 262160 bytes classified; 1679 bytes unknown).
Accepted 2939 new unique bytes: 402 Code (220 instruction records), 2537 Data (190 intervals). Independent configured-release fresh decode matched every proposal instruction; all physical bank slots, complete instruction bounds, Unknown-only overlap, accepted consumer mappings and ordinary successor closure checked. Exact positive patterns/current readable source and finite wrapper/stack contracts inspected. Corrected packet error: B7DE is 0D, not FF; retain that byte Unknown, classify only B7DF..B7E3 five FF bytes bounded by 0D/00. Historical packet unchanged; correction analysis/disassembly-round-004/accepted-data.json.
Static structural claims do not establish natural use. Null BRK/JMP wrappers do not classify or execute address0000; BRK inline pairs remain Data. NMI F50F entry follows synthetic F50E stack return. Unchanged artificial progression evidence reused (no fresh gameplay needed; both retained scenarios had zero Unknown fetches). All prior regions/metadata preserved identically, maintained commentary source SHA f648a17cda80f3e0cc95e1e2421310184da4f98abe33902f33562cd37a4961c2 unchanged. No source editorial claim for new map.
| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3900 | 4179 | 0 | 113 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5492 | 2697 | 0 | 3 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7674 | 510 | 0 | 8 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7511 | 675 | 0 | 6 |
| prg 13 | 5481 | 2705 | 0 | 6 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6117 | 2059 | 0 | 16 |
| chr 0 | 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 0 | 8192 | 0 |
| chr 2 | 0 | 0 | 8192 | 0 |
| chr 3 | 0 | 0 | 8192 | 0 |
| chr 4 | 0 | 0 | 8192 | 0 |
| chr 5 | 0 | 0 | 8192 | 0 |
| chr 6 | 0 | 0 | 8192 | 0 |
| chr 7 | 0 | 0 | 8192 | 0 |
| chr 8 | 0 | 0 | 8192 | 0 |
| chr 9 | 0 | 0 | 8192 | 0 |
| chr 10 | 0 | 0 | 8192 | 0 |
| chr 11 | 0 | 0 | 8192 | 0 |
| chr 12 | 0 | 7615 | 0 | 577 |
| chr 13 | 0 | 7554 | 0 | 638 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete: 464 PRG +1215 CHR Unknown, exact complement analysis/disassembly-round-004/unknown-ranges.json. PRG residuals inherit localized unresolved contracts in round003 ledger, plus B7DE; no Data inferred from absence of execution. CHR executable origin evidence retained; NES-001 remains unsupported uploaded views. Not terminal exhaustion. Fresh map.validate ok; checkpoint maps/round-004-disassembly.json SHA256 9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5; generated/round-004-disassembly rebuild byte-identical, analysis/round-004-disassembly-verification.json.
Toolkit: no new toolkit issues found; zero confirmed/suspected bugs, one existing missing feature NES-001 (analysis/toolkit-issues.md), no blocker to this batch. No toolkit/source/history cleanup or publication performed. Next full current-source commentary; first preserve ENTIRE commentary under unique history and prepare fresh canonical current-map baseline per analysis/coordinator-preparation.md; carry source and physical review credit, reverify. Do not overwrite original frozen files in history or modify toolkit.

Review artifacts: analysis/disassembly-round-004/{fresh-code-review,consumer-checks,successor-review,accepted-data,counts,unknown-ranges,identities,map-validation}.json. Per-instruction evidence includes explicit effective context; no ordinary unresolved successor except deliberately scoped null/BRK semantics. Reuse round003 exact source/consumer/family packet for commentary. Broad progression history and artificial scene evidence remain in analysis/scenarios.json; no repeat of unchanged gameplay.

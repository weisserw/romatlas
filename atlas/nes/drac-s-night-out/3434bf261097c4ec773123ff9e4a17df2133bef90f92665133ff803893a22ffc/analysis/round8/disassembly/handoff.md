# Round8 disassembly handoff

## Round8 disassembly complete — ROM incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

Exactly one pass; R7-001 and R7-002 verified,11 new Static Code bytes/two regions. All1540 prior regions preserved verbatim; no execution/natural-entry, diagnostic meaning or deadness claim. Independent evidence: analysis/round8/disassembly/review.md, inspected-decodes.json and audio-consumer-exact.json. Exact residual complement physical AAF9+1,1002B+3,14018+8,1C84F+3. Code/data decisions remain materially ambiguous as localized in attempt007/residual-review.md; no forced orphan classification.

| Bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 8180 | 8192 | 0 |
| PRG 1 | 1087 | 7105 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 7704 | 488 | 8192 | 0 |
| PRG 5 | 2942 | 5249 | 8191 | 1 |
| PRG 6 | 7315 | 877 | 8192 | 0 |
| PRG 7 | 3058 | 5134 | 8192 | 0 |
| PRG 8 | 1479 | 6710 | 8189 | 3 |
| PRG 9 | 598 | 7594 | 8192 | 0 |
| PRG 10 | 2718 | 5466 | 8184 | 8 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 1619 | 6573 | 8192 | 0 |
| PRG 13 | 720 | 7472 | 8192 | 0 |
| PRG 14 | 7690 | 499 | 8189 | 3 |
| PRG 15 | 3076 | 5116 | 8192 | 0 |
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

State saved/exported and map.validate passed. Fresh maps/pass-008-complete.json equals current; SHA 4568997ecc752bd8d324802ccb9cb9cdf84bf8e807d41e7ba371ab511009ace5; analysis/pass-008-complete-verification.json confirms byte_identical=true. ROM/commentary source unchanged. Prior full-source commentary analysis/round7/commentary/handoff.md preserved; next full current-source commentary must integrate additions without prepare overwrite, then redirect. Editorial audit pending. Existing later-game/ending/transformation evidence reused without unchanged gameplay replay. Closed halt self-edge and accepted actor-tail continuation leave no uninspected connected child. Ordinary easy-gain handoff, not terminal exhaustion. No new toolkit issues found; existing NES-001 retained in analysis/toolkit-issues.md. No toolkit edits, archive execution, cleanup/deletion or publication; no live server/writers. Evidence local.

Next full-source commentary review covers1542 regions,1262 Code fragments and four unknown spans. Preserve existing source and history. Review.md clarifies physical audio label183B3 maps CPU83A3. Only disassembly completed in this phase.

# Round008 disassembly handoff

## Round008 disassembly — embedded upload Data accepted
ROM classification: 99.39% (260562 / 262160 bytes classified; 1598 bytes unknown).
Accepted R007-UPLOAD-EMBEDDED-DATA: 24 unique new Static Data bytes, zero Code. Physical CHR bank13 offsets239457..239468 (3A761..3A76C) are six little-endian transfer-work pointers;239599..239610 (3A7EF..3A7FA) are twelve literal command indexes. Independent primary review: analysis/redirect/r007-embedded-upload-data/{decisions.md,origin-contract-reference.json,consumer-source.json,secondary-control-listing.txt,residual-primary.json}, and r002-residual-contracts/transfer-descriptor-contracts.json. Encoded descriptor117514 establishes physical239120->RAM0500 length768. CPU RAM addresses describe that copy contract, not ROM aliases or uploaded map views. Retained effective bank context[4,5,14,15] applies to external ROM calls; no execution or natural secondary selection claim.

Fresh configured analysis.decode independently reproduced all260 graph instructions (538 unique bytes) with exact instruction lengths, operands and context. Full graph and operands are disjoint from both islands; exact562byte graph complement is24bytes. Fresh evidence: analysis/disassembly-round-008/fresh-graph-review.json. Positive finite consumers, rather than graph absence, establish Data:063E reads paired0651+Y/0652+Y; initialized10 and comparison05 select five words through071A, explicitY0A at06C2 selects sixth0143. The sixth points to generated0143 command buffer from065D; first five point to already classified records076F/077A/0785/0790/079B. RTS0650 and direct-call entry065D independently delimit all12bytes. 06C7 initializes15=0B, reloadsX15, reads06DF+X, ORs14, calls065D, decrements15 and loopsBPL; all12indices consumed. 065D preserves15. RTS06DE and independently called06EB delimit this second12byte array. Accidental legal decode of pointer/literal bytes supplies no competing supported entry/stack contract. Exact ROM hash, origin arithmetic, Unknown-only placement, nonoverlap with previous classifications and unchanged prior regions were checked. Data annotations have no execution views.

Connected pointer/index writers, command composition, special buffer, downstream records, input, delay, OAM and scroll routines were followed in the coherent graph. Remaining538secondary executable bytes retain Unknown under NES-001, rather than being mislabeled Data. Main/third upload primary and independent PRG residual analyses in redirect decisions/residual-primary were reviewed: known main20byte records and third48byte parameters are already classified; instruction operands cannot become new independent Data islands. BF grid, EA NOP-versus-fill,253byte block, malformed fragments and tiny boundaries retain actual role/extent ambiguity. No narrower supported new role follows from accepting these finite-consumer arrays; no productive connected continuation withheld. Retained scenarios cover stages1–4, distinct mechanics, late command combat/arena14, ending and scrolling credits. No changed runtime prospect justifies repetitive gameplay. This is one completed pass, not terminal exhaustion.

| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3921 | 4193 | 0 | 78 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5495 | 2697 | 0 | 0 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7676 | 512 | 0 | 4 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7515 | 677 | 0 | 0 |
| prg 13 | 5487 | 2705 | 0 | 0 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6120 | 2059 | 0 | 13 |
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
| chr 13 | 0 | 7578 | 0 | 614 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete:407PRG+1191CHRUnknown across30 exact intervals (analysis/disassembly-round-008/unknown-ranges.json). Fresh map.validate passes; maps/current.json, analysis/state.json and maps/round-008-disassembly.json are byte-identical SHA256 7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22. Fresh generated/round-008-disassembly rebuild is byte-identical; analysis/round-008-disassembly-verification.json. Input-map2114row/3090unit readability credit does not cover this changed map; fresh full commentary required. Final editorial audit pending. Commentary source/symbols preserved unchanged. No new toolkit issues found; existing NES-001 retained in analysis/toolkit-issues.md; no toolkit edit. ROM/history preserved; no archive/deletion/publication. Disk26GiBfree, scratch0payloadbytes.

Exact resumable frontier: coordinator preserves ENTIRE commentary history and freshly prepares canonical source for separate full current-source commentary, then redirect against this exact residual complement. No terminal assessment is made by this pass.

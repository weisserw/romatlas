# Round006 disassembly handoff

## Round006 disassembly complete — incomplete ROM

ROM classification: 98.53% (129165 / 131088 bytes classified; 1923 bytes unknown).

| Physical8KiBbank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 3561 | 4617 | 14 |
| 7 | 526 | 7650 | 16 |
| 8 | 7133 | 1047 | 12 |
| 9 | 3609 | 4370 | 213 |
| 10 | 475 | 7715 | 2 |
| 11 | 2335 | 5750 | 107 |
| 12 | 7081 | 263 | 848 |
| 13 | 3814 | 4262 | 116 |
| 14 | 7000 | 760 | 432 |
| 15 | 2655 | 5374 | 163 |

Header16Data separately. 38189Code+90976Data;3139gain=2555Code+584Data;46newannotations;all2993regions have evidence and all prior regions unchanged. Three R5 leads verified. Fresh1266new/17463existing instruction starts and584Data immutable bytes independently reviewed: zero issues, exactly two supported existing-Code secondary entries. Static only; no new fetches or natural reachability. See [independent review](../round-006/independent-review.md), [audit](../round-006/instruction-audit.json), [counts](../round-006/classification-report.json), [unknown complement](../round-006/unknown-complement.json).

Synchronous46annotations/map.validate/save/export succeeded before fresh checkpoint round-006-disassembly, byte_identical=true. Map/stateSHA256 e6f421a15957a0eb5570d2025783fc02604b198b9b02369dbd1f53076f268592; unchanged inputSHA256 3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2. [Verification](../round-006-disassembly-verification.json). Full current-source commentary required next; prior source preserved/unchanged, final editorial pending. C0EF secondary LDX/13INCBE/882ARTS and B4FC TSX/latch/RTS must be explained without rewriting primary layout. B821 Y23 is a health-clamp witness, not universal incoming Y. BCB5 actually clears for middle08..F7 band and uses indirect pointer advance; preserve exact semantics.

No unchanged gameplay replay: artificial7/13 and both terminal narratives visited;3/17 unsuccessful routes preserved. Actor script graph offers no distinct player initializer. Residual1923bytes need localized redirect after commentary: BC40 uncorroborated BRK/DCP role, B2E5/B313 conflicting Data targets, custom-stack/PLP seams, unselected headers, bank5opcode4/E220 and mixed boundaries. One substantial easy-gain pass, not terminal exhaustion. No toolkit issues found:0confirmed/suspected bugs/grounded missing features;no blocker;[toolkit report](../toolkit-issues.md). No toolkit/ROM/source edits, publishing, archive, deletion or cleanup. Disk free26GiB; evidence local.

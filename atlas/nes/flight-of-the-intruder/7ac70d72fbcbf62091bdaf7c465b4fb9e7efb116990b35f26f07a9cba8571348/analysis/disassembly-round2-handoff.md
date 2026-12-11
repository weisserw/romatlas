# Round2 disassembly handoff

ROM classification: 99.63% (130603 / 131088 bytes classified; 485 bytes unknown).

Checkpoint pass-002-reviewed validated and byte-identical. New unique gain78,162:11,100 Code (4,718 artificial Observed/6,382 Static),66,775 Data,287 Text; lead gains overlap. R1-ASSETS/R1-PROGRESSION/R1-STATIC-CALLS verified; original wrong-context R1-NMI-CONTEXT remains rejected. Full review reasoning: analysis/pass-002/independent-review.md; decisive independent decodes and exhaustive instruction/context checks in pass-002/. Every baseline region preserved exactly.

Current internal state analysis/state.json; portable maps/current.json and frozen maps/pass-002-reviewed.json; new source generated/pass-002-reviewed/game.asm; report analysis/pass-002-reviewed-verification.json. Existing commentary/source and review history untouched; require a new full current-source commentary gate before redirect. Do not treat the prior batch016 gate as reviewing this new material.

Retain EC12 BIT/EC13 LDY intentional dual entry (canonical BIT plus explicit alternate evidence), B9B6 JMP operand, selected-bank mapper intermediate views, AD35 asynchronous resume and qualified CCEA/D97F ordinary-arm contracts. Artificial fetch does not establish natural reachability. No unchanged experiments repeated, no toolkit/input/archive/publication/deletion changes. No toolkit issues found (analysis/toolkit-issues.md).

Exact485 residual bytes and per-bank counts: pass-002/unknown-ranges.json and counts.json. Frozen redirect residual-dispositions.json provides neighbors/missing contracts, not a terminal decision. Ending victory and later flight already visited artificially; landing unproved. After separate commentary, redirect should inspect supported residual entry/control/stack/bank/indirect facts and local code-vs-data ambiguity; no blanket unknown-to-data claim. This single pass stops at connected easy-gain exhaustion, not whole-goal completion.

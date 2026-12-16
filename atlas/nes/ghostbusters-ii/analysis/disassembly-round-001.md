# Disassembly round 001 handoff

Incomplete. ROM classification: 72.87% (191043 / 262160 bytes classified; 71117 bytes unknown).

Scope: one startup/static/gameplay disassembly pass. Configured release binary only; ROM/toolkit unchanged. Baseline verified once, intermediate checkpoints preserved. Final verified checkpoint: [map](../maps/pass-001-final.json), [source](../generated/pass-001-final/game.asm), [verification](pass-001-final-verification.json); state.json/current.json match checkpoint.

Findings: validated vector/trampoline/direct-call graph; explicit safe RAM-store continuations and ordinary-RTS static contracts; 19915 code bytes. Thirteen palette+1024byte nametable records from bank/pointer tables and NMI copy count; scene flags/substate tables and dispatch pointers; iNES header/CHR graphics; inspected uniform non-code runs. Actual physical instruction fetches remain separate from static calling contracts and natural reachability. Provenance audited against exact saved contexts.

Reproducible progression and selected captures: [scenarios](scenarios.json). Natural title; artificial running10, car12, Statue23, later museum31, Vigo portrait40 and newspaper ending37. Museum35 attempted, same code/no byte gain; full combat activation unresolved. Credits39 external exit143 retries incomplete. Restore clean move-snapshot.json and reassert buttons before scene RAM edits ($2D=scene,8; $31=scene,8; $18=4). Do not reuse failed0510/05 wait patches.

Verification/counts: [metrics](round-001/metrics.json), [unknown complement](round-001/unknown-ranges.json), [ledger](investigation.md). All classified bytes have structural evidence. Execution coverage: {'unique_rom_opcode_offsets': 4794, 'unique_rom_instruction_bytes': 11345, 'durable_natural_opcode_offsets': 0, 'durable_artificial_opcode_offsets': 4794}; readability/editorial work is pending commentary.

Next: finish commentary across current classified source, then redirect R001 secondary indirect-dispatch domains/connected handlers; R002 bank4 audio/resource and bank5 patterned records; R003 remaining graphics/fixed-bank data slices; R004 targeted credits/boss contract if useful. Exact missing facts and bounded recipes are in [leads](leads.json). Final static graph reached closure and only467additional bytes; representative final-museum play added no fetched offsets. This is not a terminal exhaustion claim.

No toolkit issues found: [report](toolkit-issues.md). Local evidence in round-001 retained; no publication/archive/cleanup performed.

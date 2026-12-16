# Round 002 disassembly handoff

ROM classification: 76.31% (200049 / 262160 bytes classified; 62111 bytes unknown).

Exactly one disassembly pass, incomplete. Input pass-001:163,698 classified/98,462 unknown. Output fresh verified pass-002:200,049 classified/62,111 unknown. Gain36,351 bytes =4,808 Code +31,543 Data. No terminal exhaustion claim.

Current internal state: analysis/state.json; map: maps/current.json, byte-for-byte equal maps/pass-002.json. Fresh generated/pass-002 rebuild verified byte-identical by configured binary, analysis/pass-002-verification.json. Exact per-bank counts and residual physical ranges: analysis/round-002/metrics.json and unknown-complement.json. All prior state regions remained exactly equal; ROM and preserved commentary source/symbol hashes unchanged, analysis/round-002/verification.json.

Independent review: analysis/round-002/review.md. All2,036 proposed instructions decoded independently with raw byte listing, lengths and physical-bank/view checks; this consistency check was combined with consumer/control/stack/bank contracts. Complete sprite directory/frame/count-array ownership independently reconstructed from ROM. Sound, dispatch, dialogue, actor and AI data reviewed with exact primary consumers and corrected boundaries; generic payloads remain generic, natural selection unclaimed. Historical redirect files untouched.

Localized corrections beyond redirect corrections:
- PRG12$8695 false BRK follows impossible BNE fallthrough. Four numeric SBC consumers and following routine8709 bound116 data bytes [8695,8709).
- PRG3$BB4B false JSR$1516 actually encodes three nonzero state selectors20,16,15 read by LDA$BB4B,Y. Three data bytes before separately rooted BB4E.
- Result graph roots(15) had arbitrary lower banks14/15. Fixed code survives, but30 new region views corrected to [null,null,14,15]. Do not propagate bank-local BD95/A815/BDE7 calls without supported context. context-correction.json.

After accepted batch, followed14 concrete pair-restoring sound/bank-call continuations and independently inspected54 new instructions/128 bytes. Exact contracts/graphs/audit in continuation-*.json. Inline F4AD excluded because it consumes JSR return address. Static mapper-write boundaries retained. Every new instruction is Static; no observed/natural reachability inflation.

Leads R001-PRG-DATA, R001-DISPATCH and R001-SEASON are verified for supported structural subclaims, histories preserved. New R002-RETURN-CONTEXT is redirect-needed: inspect return/bank-preservation contracts C0B4/C033/C0AE at saved continuation call barriers; use actual saved result context to establish lower slots before local result targets. No arbitrary whole-gap continuation was accepted. This is a concrete connected frontier, not terminal exhaustion.

Gameplay evidence reused: all five Practice events natural; initialized town/result/ending/terminal artificial routes and limitations in scenarios.json /redirect/r001-a/outcomes.md. No repeated startup, new natural season victory, interior, intermediate scoreboard or staff-roll claim. Current-source commentary gate must now be reconciled against new pass-002 map. Preserve commentary/source and frozen references; use fresh generated/pass-002 as new structural input without overwriting historical commentary.

No toolkit issues found; analysis/toolkit-issues.md preserved. No toolkit edits, cleanup/deletion, archive, publication or commits. All ROM, state, evidence and assets stay local.

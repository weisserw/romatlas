# Round003 redirect questions

Current-source commentary is complete; whole-ROM classification remains incomplete by one byte. This is a nonterminal phase handoff, not a finding of exhausted inference.

## R3-B8D3-ROLE

Physical0178E3..0178E4, CPU B8D3, physical bank11 under[10,11,14,15], byte60. The ending handler directory's index0 points there, but DispatchEndingActors skips type0. The next byte B8D4 independently starts InitializeEndingActors. Source preserves the byte as Unknown and explains both unused null-handler return and stored Data alternatives.

Review the exact directory/dispatcher and accepted typed no-op handler contracts together under ../evidence-policy.md. Determine whether a narrower supported static entry/role argument distinguishes this byte from an arbitrary isolated RTS. A live caller or natural selector is not a universal prerequisite, but pointer value plus legal decoding alone is insufficient. Reuse prior sound evidence; do not repeat unchanged gameplay. If the argument remains insufficient, record the specific competing interpretation and a compact rejection review before recommending terminal exhaustion.

Primary anchors: ../analysis/round-003/review.md, ../analysis/round-003/unknown-complement.json, ../analysis/redirect/r002-source-contracts-20261212/residual-byte-review.md. Source symbols: DispatchEndingActors, InitializeEndingActors, ActorTypedNoOp; physical byte note immediately precedes InitializeEndingActors. Full current bank contexts are in baseline.json.

Other unresolved names (sound identities, exact actor/story roles, generic packed fields) are documented mechanically in source and uncertainties.md; they do not create extra Unknown bytes or block this commentary phase.

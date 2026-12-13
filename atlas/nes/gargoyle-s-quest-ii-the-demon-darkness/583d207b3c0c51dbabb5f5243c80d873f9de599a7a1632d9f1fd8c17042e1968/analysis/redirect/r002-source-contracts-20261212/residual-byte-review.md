# One-byte provisional residual — nonterminal assessment

Claim at issue: physical `$0178E3`, CPU `$B8D3`, PRG bank11, context `[10,11,14,15]`, byte `$60`.

Primary artifacts: `commentary/source/game.asm` at `DispatchEndingActors` and `Physical_EndingActorHandlerColumns`; r001 `ending-structures.json`; current `unknown-ledger.json`. The fifteen-entry split handler directory begins B8B5/B8C4. Its index0 points to B8D3; index1 points to BB6F. B8D3 is immediately before the independently rooted B8D4 actor-list initializer. The dispatcher loads ActorType and branches around dispatch when it equals zero.

These facts rule out claiming an observed or naturally selected type0 call. They do **not** establish that the byte is dead, nor universally require a live caller for static code. The competing roles are an intentionally stored unused null-handler RTS and an unused byte before the next routine. The one-byte boundary and return encoding are exact. The remaining missing evidence is an independent role constraint beyond the excluded table entry and trivial return encoding. It is much less informative than the gameplay null-handler stub with thirteen type aliases that the dispatcher can actually select under their supported type preconditions.

Keep this byte outside the current proposal rather than infer Code merely from a return opcode. Independent disassembly can review whether the typed-directory/null-handler convention jointly supplies enough additional structural evidence; no runtime sweep or game completion is justified to distinguish the roles. This is not a terminal exhaustion recommendation. Review the large ready batch first, refresh the accepted complement, then perform the required commentary/redirect; no final editorial audit has occurred.

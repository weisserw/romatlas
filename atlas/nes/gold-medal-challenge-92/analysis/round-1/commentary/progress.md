# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001

Current-source readability complete. Reviewed 5,925 instructions (12,981 bytes), 53,833 other data bytes, 2,140 text bytes, 131,072 CHR bytes and all 219 gaps. The 1,390 original inventory entries cover 262,160 physical bytes. Review fragments for code are clipped to their scaffold ranges and point back to the enclosing explanation. All 518 distinct named units have source locations. Unclassified spans retain binary inclusion and boundary notes. No pending classified ranges. Final editorial acceptance stays pending.

The source distinguishes CPU register writes from data read at the same address, PRG-specific entry labels, parallel task fields and reused zero-page locations. Scene dispatch and interrupt vectors use symbolic words. Inline addresses remain literal when they point into an unresolved block or require the caller’s effective banks. Read FetchInlineWord, DecodeCommand, DrawTask, SendRun and TickEnvelope for the main calling and storage conventions. Cross-checked the data notes against pass-001 evidence, the sprite checks in ../analysis/r1/records.py, ../analysis/r1/finish.py and the newly read consumers. Exact screen divisions, song boundaries, some scene and player-field meanings and the purposes of uniform runs remain unresolved.

Fresh [verification](verification.json) reproduced the input SHA-256 fbc97509e900f52142360e421b0773bcab6eea423186e2528ac4540f97272acd. Refreshed [reading copy](reading-after.asm). The frozen references, map and state remain unchanged. The initial linker range error came from referencing physical data labels as CPU addresses. Explicit bank origins fixed it before verification.

[Redirect questions](uncertainties.md) cover task command dispatch, native returns and variable-length scene records. The local editing scripts in ../analysis/r1 are historical pass-001 work aids, not a regeneration workflow. Preserve the maintained assembly across rounds.

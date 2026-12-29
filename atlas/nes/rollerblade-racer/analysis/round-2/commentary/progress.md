# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 • pass-002 • current-source readability complete

[Preserved round 1](../analysis/round-1/commentary/progress.md) before preparation. Both frozen inputs match the active map and state (781971d3). Compared the two generated listings and verified every prior classified region, including execution views and evidence, was unchanged. Reused its reviewed prose and names. [Carry script](carry.py) documents this transition only. It overwrites edited files if rerun.

[Current source](source/game.asm) covers 13,553 code bytes and 248,606 non-code bytes. No classified work deferred. Added SkipWholeActorPiece and PartialIrqRestore, revised the neighboring clip and IRQ contracts, and clarified the out-of-range voice pointer and unresolved byte before SurfaceHandlers. Checked full physical coverage, unit spans, symbol usage and remapped [all 704 entries and 881 unit records](review.json) by assembler listing address, correcting stale source lines. Three unlabeled zero spans retain boundary notes. Editorial audit remains pending.

[Verification](verification.json) rebuilt byte-identically, ROM SHA-256 440114f98924abd84c82109b9ae90e26e854e1185b414a00f0e044bcc83aad99, assembly SHA-256 b1c8cdada1f3a8b7e67e64ff3355cfe3fe2bfafa930edd3f499cdd915df8407f. [Reading copy](reading-after.asm) refreshed. No new execution claims or emulator runs. [One unresolved byte](uncertainties.md) remains for redirect. [Toolkit report](../analysis/toolkit-issues.md) • no toolkit issues found.

## Final editorial handoff • pass-002

[Editorial review](editorial-audit.md) and [audit](audit.json) passed. Fresh byte-identical verification and reading refresh complete, source 8ebe2a26. All 704 entries and 881 unit records reviewed. Scene names, constants, threshold and flag comments and source references updated. File $1D8E9 remains unknown after [redirect 2](../analysis/redirect/r2-return/review.md). No deferred editorial work. Whole-ROM classification incomplete. No toolkit issues found.

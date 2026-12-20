# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 current-source review complete

Prepared from pass-001. Frozen map and state still match current files. All 376 regions reviewed, including filler and the six-byte gap. [Inventory](review.json) has 531 records after splitting at evidence boundaries, representing 342 distinct code units and 62 data units. All code lengths reconcile and locations resolve in [game.asm](source/game.asm). No deferred classified ranges. Final editorial audit pending.

Named controller edge and repeat paths, callback pairs, bank services, setup and portrait logic, board and response paths, score and wager arithmetic, PPU transfers, sound channels and text expansion. Replaced numeric service selections, dispatch words, RAM fields and established constants. PoseHandlers and DecodeTrees clarify earlier mechanical labels. [Limitations and redirect question](uncertainties.md) distinguish unproven entry from uncertain meaning.

Fresh [verification](verification.json) succeeded byte-identically against SHA-256 31b1ce74a8a786ae93307ad24b5fb1ef16f79f626ede815be874a4d55ec7f87c. [Reading copy](reading-after.asm) refreshed. The local analysis/c1 helpers are one-time working material tied to this frozen layout. Maintain the source directly on resume.

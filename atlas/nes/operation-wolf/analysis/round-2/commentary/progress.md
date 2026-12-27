# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 · pass-002

[Round 1 preserved](../analysis/round-1/commentary/progress.md) before preparing the changed checkpoint. Compared frozen assembly, physical ranges, kinds and views. Reused unaffected reviews and checked instruction lengths, mnemonic alignment, binary boundaries and source locations across the whole listing. The [inventory](review.json) covers 856 regions from header through CHR, 736 names in 1253 contiguous unit fragments. No pending readability ranges. All 262160 bytes classified separately by pass-002, none unknown. Final editorial audit pending.

[Motion](source/game.asm#L12250) now separates the opposite signed steps and preset helper from the indexed staircase. [Ambush](source/game.asm#L6837) now binds eight individual pointers. Named all seven sets and documented spawn, movement and drawing layouts, including [the nonrepeating halves](source/game.asm#L10886). Added [poll timing](source/game.asm#L15658), corrected the [odd-row branch](source/game.asm#L15797) and distinguished the extended controller signatures. See [limits](uncertainties.md) and [evidence](../analysis/redirect/r1-static/handoff.md).

[Verified](verification.json) byte-identically after the actor and motion edits and again at handoff. Source SHA-256 3504a59fe389ef8be5f6e8d85d954c11f4e6b6d8d521537f202aec9089ac97ea. [Reading copy](reading-after.asm) refreshed. Continue with redirect. No new structural discrepancy found.

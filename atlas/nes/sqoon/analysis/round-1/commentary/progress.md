# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 commentary handoff

Current classified source review complete. All 8,456 instructions and the data collections were examined in fixed PRG context [0,1,2,3]. [Review](review.json) retains 582 scaffold records and indexes 404 distinct physical units across 40,976 bytes including explanatory notes for three unknowns. No readability range deferred. Final editorial audit remains pending. The frozen baseline and state still match the current map and state.

[Source](source/game.asm) uses named registers, game fields, data references, constants, routine and branch labels. The [reading copy](reading-after.asm) includes local binary references. Read-through checks covered the NMI stack contract, title steps, elapsed-frame fuel thresholds, passenger handoff, orbit arithmetic, column commands, audio repeats and mirrored clipping. Added branch-local notes on the kind-six double negation, order of the two fixed-point corrections, column exhaustion and both sides of the sprite seam.

* [OrbitActor](reading-after.asm#L5951) derives displayed coordinates, handles high flags, snapshots both words and applies the second correction to the newly updated horizontal component.
* [Column decoder](reading-after.asm#L8981) handles command prefixes and redirects, [slot fields](reading-after.asm#L9341), zero runs, literal lists, ten-cell termination and nametable wrap.
* [Sound commands](reading-after.asm#L10471) explain parameter indexing, pass markers and reverse pair traversal. [Floor actor](reading-after.asm#L11330) clips one or both sprite columns and exchanges graphics when mirrored.

[Fresh verification](verification.json) passed byte-identically against the original SHA-256 a31def038dbf46af939474dc3ec6ec76f87fc5b9057dc8c0d240953cd88cdef5 and the reading copy was refreshed. See [uncertainties and redirect question](uncertainties.md). No added toolkit findings. [NES-01](../analysis/toolkit-issues.md) remains applicable to input experiments.

## Final editorial acceptance

The [official audit](audit.json) passed for 582 regions and 797 region-to-unit records representing 404 distinct physical units. [Verification](verification.json) was byte-identical and the refreshed [reading copy](reading-after.asm) contains the audited source. Map and state still match the frozen baseline. Source line numbers stayed unchanged.

Reused the completed review and checked the redirect evidence against the [pickup](source/game.asm#L3613), [armored fifth hit](source/game.asm#L8493), [four-target detour](source/game.asm#L9081), [resumed stream](source/game.asm#L9155) and three isolated bytes. Added slot names and clarified these effects and limits. No pending editorial gaps. [Three one-byte structural ambiguities](uncertainties.md) remain.

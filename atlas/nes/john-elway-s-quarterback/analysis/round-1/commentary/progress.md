# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 handoff

Reviewed the full current source across all 457 inventory regions, including
the explanation at unresolved file $726F. The 700 unit records split 508 named
routines, blocks and structures at inventory boundaries. All 65,551 classified
bytes are covered. No current-source readability ranges deferred. Editorial
acceptance remains pending.

[Source](source/game.asm) now names frame and object dispatch, both teams'
controls, camera and fixed-point movement, kick and pass handling, scoring,
audio scripts, tile expansion and both sprite traversals. Branches distinguish
conditions and effects. The source includes shared RAM and hardware definitions,
typed-by-use constant names and symbolic vector words. The [review](review.json)
links units to the opening explanation, including continuations across observed
and static spans. CNROM PRG slots stay fixed throughout.

[Verification](verification.json) rebuilt byte-identically against the configured
ROM SHA-256 after the final edits. [Reading copy](reading-after.asm) refreshed.
The local analysis/c1* notes and scripts were used only for this frozen pass.
Do not run the writer against subsequent work.

[Redirect](uncertainties.md) should check the fourth title-state vector and its
likely handler inside the baseline's data span, then the isolated sprite byte.
Relevant [title table](source/game.asm#L2608), [moving title object](source/game.asm#L2633)
and [sprite boundary](source/game.asm#L11086). Individual tune identities,
exact tactical intent of several coverage states and the unused or unexplained
player record byte remain uncertain. Contact and control labels express static
mechanics and do not establish natural selection of every handler.

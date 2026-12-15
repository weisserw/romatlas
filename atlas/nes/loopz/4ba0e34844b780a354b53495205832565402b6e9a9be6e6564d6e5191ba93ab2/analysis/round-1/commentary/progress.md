# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001

Reviewed all 283 scaffold entries, with 396 unit records including fragments at provenance boundaries. The [assembly](source/game.asm) names all 776 distinct direct control-flow destinations across 6,835 instructions. [Symbols](source/symbols.inc) covers indexed tables, hardware, RAM, local scratch aliases, player offsets and constants. Comments explain music commands and effect ownership, score conversion, the pause permutation, display splits, overlapping cell graphics, placement and connection tracing, bonus replay, puzzles, menu editing and records. The 6 unknown spans retain boundary notes. No classified range deferred. [Uncertainties and follow-up](uncertainties.md) distinguish new table refinements from the eight unknown bytes.

The configured verifier rebuilt the final source byte-identically, SHA-256 4ba0e34844b780a354b53495205832565402b6e9a9be6e6564d6e5191ba93ab2. See [verification](verification.json), [reading copy](reading-after.asm) and [inventory](review.json). Editorial audit remains pending. The round-one local helper scripts describe the initial transformation only and must not be run over later source edits.

# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 | pass-001b current-source review complete

The initial pending status above is superseded. Reviewed all 860 inventory entries including 14 explained unknowns. [Review](review.json) contains 1,134 physical unit records, splitting routines at region boundaries. No classified ranges or known naming/comment gaps deferred. Final editorial audit pending.

[Source](source/game.asm) and [reading copy](reading-after.asm) cover the header, all PRG windows, vector and CHR storage. The source has 534 named and explained entry points and meaningful internal blocks plus 1,287 named branch destinations. Examples include the option scroll, two screen decoders, ship footprint rejection, contour winding and fill, castle dimensions across the slot edge, shot height integration, score remainder, interrupt queue and CHR split chain. Hardware and RAM references use symbols. Overlapping actor, trace, score and menu storage has phase-specific aliases. Pointer constants identify CPU views, with bank selection explained at the consumer. Small numeric increments, sizes and raw color or pattern choices may remain literal. Original structural labels retained. No prior work to carry.

[Verification](verification.json) after final source edits passed byte_identical true. Source SHA-256 344c11e789dbf0bf2dfbe42e31d6ae8c2862dd0a646acbb2dfe09cd774259aa5. Reading copy refreshed. All classified region lengths agree with unit totals and every code unit points to its named source line. The toolkit naming check found no address-like definitions. Frozen map and internal state both match d85eae449a2bdee88d5538169fc668c391c84861ce7080e0fdd9b19141cbb563. No ROM or map edits.

[Limitations](uncertainties.md) and [redirect questions](../analysis/leads.json) remain separate from source readability. No new toolkit issues beyond [NES-1](../analysis/toolkit-issues.md). The local index, dictionaries and editing scripts in this directory describe only this initial baseline. Preserve the edited source directly across rounds. Do not replay these scripts on later baselines.

# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### Redirect question · title phase three

Check file [$18AB,$18C7), CPU [$989B,$98B7) with fixed banks [0,1,2,3].
The baseline groups this with TitleSequences. UpdateTitleObjects doubles
Behavior,X near $9878 and dispatches through the four words at $9893.
MoveTitleObject increments state 2 and resets ActionTimer on reaching X
coordinate $F6. The fourth vector $989B leads to an increment of the same
timer, comparison with $38, then either a four-way color lookup at $98B7
indexed by bits 3 and 4 into Colors+6, or reset of Behavior,X. Both paths
return. This strongly suggests code between the vectors and four palette
bytes. Redirect can validate branch targets, both exits and table extent by
static decode and optionally sample the title after the arc. Preserve
the original annotation here pending structural review.

### Isolated byte

File $726F is still ambiguous. See analysis/progress.md for the prior
predecessor and address checks. Compare the two fixed-order sprite loops
against their sorted counterparts and inspect alternative return entries.

# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

The following one-byte intervals remain Unknown. Each is a $60 after a
nonfalling tail transfer, followed by a separately supported entry. The
address shown is valid only in the specified low PRG slot.

| File | CPU | PRG | Source | Previous transfer |
| --- | --- | --- | --- | --- |
| $00746 | $8736 | 0 | [vertical movement](source/game.asm#L2005) | StartPlayerEffect |
| $04E58 | $8E48 | 2 | [defeat animation](source/game.asm#L6703) | SpecialMessage |
| $0567B | $966B | 2 | [patrol](source/game.asm#L7972) | AnimateActor |

The [investigation](../analysis/investigation.md) found no direct edge
or literal target word. Redirect can compare related handlers for a repeated
epilogue or a shared return convention. Check any candidate against the
actual stacked return address, split-vector values and slot mapping. A legal
RTS alone does not distinguish orphaned code from an isolated data byte.

Room descriptors, the paired message planes and actor state dispatch were
checked against their indexed consumers. Broad map and graphics blocks
preserve physical storage. Exact room boundaries, CHR page usage, clip
boundaries and all animation substreams are not recovered. Names for actor
roles, spell effects, resources and story events describe the local behavior
seen in code. Their precise in-game terminology is uncertain. The compact
arrays for actor limits are overlaid with defeat timers and related fields.
Similarly, the board, shop and inventory share temporary locations. A name
on an indexed base identifies its use there rather than every possible alias.
The ending and later-area trace observations retain the artificial-state
limitations recorded in the investigation.

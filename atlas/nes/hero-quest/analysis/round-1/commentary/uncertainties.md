# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

* Physical $085A2, CPU $8592 in PRG 4/5, sits between the tail jump to TickEffects and LookupTonePeriod. The five split audio entries and the ordinary voice loop bypass it. See [source](source/game.asm#L8173). A one-byte return stub and an unconsumed byte remain possible.
* Physical $1C888, CPU $C878 in fixed PRG 14/15, follows GetPalettePointers’ return and precedes ClearRuntimeRam. The immediate reset call targets the latter. See [source](source/game.asm#L10954). There is no established independent entry into the intervening byte.
* For redirect, compare those sites with the split setup and room callbacks whose separate return stubs have actual table entries. Test computed or stacked returns for the matching execution window, including the address-minus-one convention. The incidental whole-word matches in [pass 001](../analysis/investigation.md) do not establish a dispatch domain. No change to either structural claim or lead IDs.
* The [ranged probe](source/game.asm#L14643) jumps to RAM at zero on the exceptional path. No ROM target or valid normal execution there is assumed. The [accent sign test](source/game.asm#L8016) would spin for a negative result. The primary allocator decrements with an unusual wrap limit. These are descriptions of the instructions, with triggering conditions in gameplay unresolved.
* Effect names describe tested flags, indices and consumers. Exact spell and treasure names, semantics of individual quest scratch fields, song boundaries, packed graphics subdivisions and the end of the final message bank remain uncertain. The timer and effect routines use shared storage. Source labels name it locally according to the active view. Static handlers have no implied natural reachability.

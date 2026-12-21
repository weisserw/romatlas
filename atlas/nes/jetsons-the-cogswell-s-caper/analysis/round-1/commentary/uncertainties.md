# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## First redirect questions

Check physical $162F2 and $1BD8F after the calls through $C02A. The fixed handler at $1D377 pops the caller's return address and reads a little-endian word at twice A plus one. Bound the inline vectors with selector writers and first code destinations, then test each target against the live pair and fixed slots in [the instruction index](../analysis/d1/code.txt). Don't infer natural reach from the words. Check $4010 veneers separately, especially whether $4079 is a suffix of the preceding JMP array. Compare indexed loads with the room pointers at $CB38 before extending bank 2/3 data.

### Boundary checks after source review

The candidate at $162F2 in pair 10/11 begins after a return, so its entry is unresolved. Bytes match a read of DeviceState indexed by X, then the call at $162F5. Three following words from $162F8 point at $A2EE, $A303 and $A30E, with the first coinciding with the end of those words. Test against the device jump family and writes to $0729,X. [CullDevice](source/game.asm#L8629) also removes a return address on one branch, which matters for subsequent reachability. Pair 12/13 has eighteen plausible event words at $1BD92 up to $1BDB6. The lowest candidate target $BDA6 meets this endpoint. Compare with QueueEvent and its immediate arguments. These are hypotheses for redirect, separate from the mapped [dispatcher](source/game.asm#L12945). The three-byte scene jumps around $4079 already have matching stride and mapped targets. No separate need to reopen that suffix.

Names for movement, guide, devices and item classes describe behavior and slot size. Exact on-screen identities, full script vocabulary, input reachability, audio parameter meanings and compressed block formats remain uncertain. Shared working bytes have contextual aliases. OverlayEntry is a RAM CPU destination, distinct from the attribute cache at the same address in play. The six source images are CHR storage, with the observed comparisons and limitation recorded in [NES-01](../analysis/toolkit-issues.md).

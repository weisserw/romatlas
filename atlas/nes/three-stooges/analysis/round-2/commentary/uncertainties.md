# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2

[Earlier notes](../analysis/round-1/commentary/uncertainties.md) retain the static trigger contracts and interpretation limits for graphics, scene data, voice tail and audio helpers. [Redirect review](../analysis/redirect/r01-fixed/review.md) and [pass-002 decisions](../analysis/progress.md) resolve the pair at [0x1D9E1,0x1D9E3) and zero at [0x20009,0x2000A) as generic Data. No evidence of a table read or padding convention.

R1-sound remains unknown at [0x1F889,0x1F88A), bank 15, CPU $F879 in [*,*,14,15]. See reading-after.asm lines 13474–13497. The branch skips SaveMusic but must recover the saved ID. The neighboring double returns have branches to the second RTS. That comparison rules out their specific bypass idiom here. It leaves an independent return stub or a non-code byte unresolved. Reopen with an independent entry contract, data use or matching convention. No new discriminating test emerged from the instrument and list paths.

## Final editorial review

[Sound consumer walk](../analysis/redirect/r02-sound/review.md) bounds the last pattern at $F848. The remaining $78 at $F849 (physical 0x1F859) retains generic Data status. Its purpose and the 64 bytes between the referenced instruments and the first list remain unclear. See reading-after.asm lines 13436–13468. The R1-sound note now appears at lines 13521–13525. Neither the list, pattern and instrument reads nor the proposed routine spacing convention discriminates an independent RTS from a separator there.

# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-002

[Prior limitations](../analysis/round-1/commentary/uncertainties.md) remain for character identities, natural motion selectors, the shift of shared scratch, exact play routes and uses of repeated bytes. Only pages zero and one are selected by the three identified writes. Both other CHR pages are uniform. The modeled [terrain and sound extents](../analysis/r2/results.txt) leave slack, an unconfirmed sound suffix and no assignment of exclusive tracks. No directory entry establishes use of the duplicate formation.

**Redirect correction for region 412** in fixed PRG slots 0,1,2,3, physical [24336,24573). The [rotated row](../analysis/r2/results.txt) has family one at both column 19 and column zero. [ExpandTerrainCell](reading-after.asm#L5148) advances the cursor before [DrawNeighborVariant](reading-after.asm#L5233) increments again. For column 18 the lookup sees column 20. [TestRotatedRow](reading-after.asm#L4973) adds ten then subtracts twenty, reading source 10, the same family as display zero. The pass-002 inference from adjacent column 19 needs correction. The type nine conclusion and data boundaries stand. Only the [edited event gate](../analysis/scenarios.json) established the Cleopatra display, with no natural hit chain or award verified.

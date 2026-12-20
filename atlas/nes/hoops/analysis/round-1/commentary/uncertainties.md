# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 redirect questions

All intervals below use inclusive physical hex offsets. See [source](source/game.asm) and [earlier investigation](../analysis/investigation.md).

- PRG pair 6/7, 0E4EF–0E4F0. SoundCommandTargets repeatedly selects SpareControl at CPU $A4DE, which backs up the cursor. Compare the preceding BackUpCursor return with the effect of BRK plus RTI at the pair. Distinguish unsupported selectors from a supported handler. Fixed pair 14/15, 1C0F1–1C0F2. Two entry stubs point directly at 00 60. Check the interrupt return PC and caller stack before treating either pair as executable.
- Pair 12/13, 19196, 197D0, 1981A, 1A3F4, 1A4CE and 1A521. Pair 14/15, 1D6D2. Compare the isolated return-shaped bytes with conditional exits and fall-through conventions in other menu, scene, station and movement routines. A recurring byte after a tail transfer alone cannot settle a boundary.
- Pair 12/13, 1982F–19830 between RestoreShotView and AlignHorizontalScroll. Check for an indirect reference or signed scroll parameters as well as a possible dead tail. Pair 14/15, 1D63F between TryDefensivePose and GuardCarrier. Check for a biased index and compare the parallel secondary defense routine before assigning a role.
- Fixed pair 14/15, 1EBCF–1EBD1. VeerLeft and VeerRight end in FaceMotion with X still the actor. A further transfer shaped like a jump to StopMovement could use that precondition. Check whether any legal weighted choice reaches it, especially at the boundaries of ActionDispatchWords. No claim of an extra entry from decoding alone.

Player attributes and AI choices are named by consumers. The exact basketball interpretation of some flags, scene variations and rule choices remains tentative. Sparse tails, mixed art and sound pools have no proven last-used record or universal row format. No display use is asserted for individual CHR tiles.

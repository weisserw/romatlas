# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 3

- [Manual generic data by batch exception](source/game.asm#L2132) at physical 0x0FFB, page 0 [0,1,2,3], CPU $8FEB. See [R1-RET](../analysis/redirect/r2/review.md). No packing pattern establishes a data role. Local branches target the preceding return and the release path. Neither the setter nor those branches require an extra RTS. Reconsider if a distinct entry or an independently supported stub layout emerges. No field-specific reader or caller for SetFieldToEight is established.
- Category width compares still use RAM despite literal separator tests in the printer. Pose and sound identities and some response marker combinations remain tentative. Fixed output sizes do not determine compressed string boundaries.

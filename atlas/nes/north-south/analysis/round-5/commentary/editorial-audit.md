# Pass 005 editorial review

Reused the [classified source review](progress.md) and [full inventory](../analysis/c5/inventory.txt). Checked all 1,496 scaffold statuses and 2,135 unit records against current definitions. All are reviewed. Screened 4,183 definitions including numeric endings. Retained values such as Compare255 and Adc10 that name actual operands. No embedded addresses identified.

Revisited short routine descriptions and their control paths in [game.asm](source/game.asm). Both duel stop paths cancel both axes before selecting the pose. The two driver returns at DriverKeepReaction and DriverKeepMotion leave state intact. Only their alternate entries clear flags. Replaced reversed beat names with divisibility tests on BattleClock. MapCheckOverlayInput tests bit seven of new presses on either controller, corresponding to A. Named the driver button combinations and clarified pose indexing, army offsets, frame delays and projectile wrap results. Updated unit summaries and references without moving physical boundaries.

Checked the final staff card against IntroButtonSequence and the [round 5 review](../analysis/redirect/r5/handoff.md). The displayed sequence opens the sound menu. Access to the credits used an edited mask. Retained the [limits](uncertainties.md) on selection of spare records and the train and field layouts.

Physical [89102,89103) between FortReadCellPalette and FortPositionToCell remains unknown in PRG slots [10,11,14,15]. The observed return precedes it. The train comparison lacks that byte and no separate target or data role was established. Editorial review accepts the boundary and uncertainty. Structural analysis remains incomplete.

The configured commentary.py audit passed with editorial_audit true, 1,496 regions, 2,135 units and a [byte-identical rebuild](verification.json) of all 262,160 bytes. It refreshed [reading-after.asm](reading-after.asm). Final game.asm SHA256 is 42779c63d2a8c4fc157667bdb032a6c0e9f4047258fbd77928b1704c6b39d986.

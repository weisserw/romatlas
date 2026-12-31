# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## C1-return — for redirect

File [109059,109060), CPU $A9F3 with slots [12,13,14,15], between EquipItem and DiscardItem in source/game.asm. The successful equip path jumps directly to ShowNotice, whose RTS consumes the original caller's return. No fallthrough to $60. Compare other tail exits and error paths for independently constrained routine boundaries and possible redundant epilogues. Check alternate stack returns, split tables and item dispatch vectors before any inference of an isolated RTS. See analysis/investigation.md D1. This is a question only.

## C1 interpretation limits

The animation reader establishes base geometry and patch operations. Individual boundaries in the larger picture blocks and some auxiliary parameters are still uncertain. The location list starting at selector three $BA7E supplies ordinal event bits. Repeated sparse bytes later in PersistentLocations have no further assigned meaning. Audio notes describe sequence stepping and register behavior, without assigning titles to cues. Stat and effect names describe use in formulas and may differ from display terminology.

The phase-one names SpellNamePointers, MenuNavigationRecords and EncounterChoices are superseded in local source by FloorCaptions, GateRecords and FloorLoot. ShowPartyTotals prints the indexed line after the floor number, TestGate compares four coordinates or conditions and indexes GateFlags, and RollLoot samples a floor-specific list of item IDs. These refinements do not move boundaries.

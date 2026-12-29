# Commentary uncertainties

The explanations come from reading the program. Only the paths listed in `analysis/scenarios.json` were also seen running.

## Meaning not known

- The byte at 0x3C254 has the value $60, which would be RTS. Nothing found leads to it.
- State flag 64 is set for state 20 in the starting data and in the scenario table. No procedure tests it.
- `RebellionCheck` tests disaster flag 8, but no procedure sets it.
- `CartridgeInfoBytes` contains a single $0C. No code reads it.
- `UnusedStartupWordA` and `UnusedStartupWordB` are written at reset and never read. `ShipmentDestination` is written and never read. `PanelStateUnread` is saved and restored but never tested.
- The parts of the composite portraits are known by size and position. What each group shows (hair, face, clothes) was not checked by eye.
- Songs are identified by their callers. They were not listened to.

## Oddities of the original program

These are readings of the code, not errors in the decoding.

- `CmdWar` passes one argument of a number question in the wrong place.
- `SendMessenger` calculates a random guess that it does not use.
- `AiBuyWeapons` ignores whether the state has metal. `AiRewardOfficers` tests the rice but spends gold.
- `TerrainAttackerLossFactor` has no entry for mountains. Units cannot enter them, so the gap does no harm.
- The last block copy of a save has the length $81CC. The service compares only the low byte, so it copies 204 bytes.
- Long operation 40, a logical NOT, never stores its result. The game does not use it.

## Reachability

- 13 procedures have no decoded call or pointer. Their headers say so.
- The `UnreachedReturn` blocks and `PulseVoice_Unused` have no known user.
- Loading a saved game was never seen working, because the emulator maps both save RAM pages to the same memory (toolkit issue TK-1). The description of `LoadSavedGame` rests on the code alone.
- The columns of the scenario tables were derived from the procedure that reads them, not from a running scenario 2 to 5.

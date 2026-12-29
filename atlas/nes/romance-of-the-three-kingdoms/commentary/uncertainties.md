# Commentary uncertainties

The explanations come from reading the program. Only the paths listed in `analysis/scenarios.json` were also seen running.

## Meaning not known

- The byte at 0x3C254 is `UnreferencedReturn`. That it is an instruction (`RTS`) is an inference from its value and position. Nothing found leads to it, and it may be an empty routine or a second return after the routine before it.
- State flag 64 is set for state 20 in the starting data of scenarios 1 to 3. No procedure tests it.
- `RebellionCheck` tests disaster flag 8, but the procedures that write these flags store only 0, 1, 2 and 4.
- `CartridgeInfoBytes` contains a single $0C. No code reads it.
- `UnusedStartupWordA` and `UnusedStartupWordB` are written at reset and never read. `ShipmentDestination` is written and never read. `PanelStateUnread` is saved and restored but never tested.
- `ControllerMode` has a mode 1 that nothing sets.
- Songs are identified by their callers. They were not listened to.
- Most pictures are described from their size and consumer. They were not all drawn.

## Oddities of the original program

These are readings of the code, not errors in the decoding.

- `ResolveRetreat` compares without a sign, so a negative score counts as a large one and the unit escapes.
- `EvaluateVictoryConditions` checks computer masters only when bit 1 of `WatchBattles` is set. Both places that store this option keep only bit 0, so in this reading only human masters can win.
- `BattleCmdAttack` calls the menu of attack kinds with one argument too few. The leftover value does no harm.
- `CmdWar` passes one argument of a number question in the wrong place.
- `AiPickInvasionTarget` returns the garrison count of the neighbour checked before when the gold is 0.
- `AiBuyWeapons` does not check for metal. `AiMilitaryAction` does so on one of its two ways there. `AiRewardOfficers` tests the rice but spends gold.
- `SendMessenger` calculates a random guess that it does not use.
- Some arguments are passed and never read: the second one of `DrawUnitBattleSheet`, the hostility in `DiplomacyOutcomeFromScore` and the prompt and the last two of `SelectMultipleOfficers`.
- Floods raise the land value. The plague flag lasts into the winter.
- `TerrainAttackerLossFactor` has no entry for mountains. Units cannot enter them, so the gap does no harm.
- The last block copy of a save has the length $81CC. The service compares only the low byte, so it copies 204 bytes.
- `VmLongPrepareDivide` negates the divisor without `SEC`, so a negative divisor could come out one too small. The divisors seen are positive. Long operation 40, a logical NOT, never stores its result. The game does not use operation 40.
- `CountScrollDistance` is wrong for distances above 256. `ServiceSetScroll` would put bit 1 of its name table argument in the wrong control bit, but callers keep that bit clear.
- The sound driver has room for four nested loops, but the fourth looks like an empty stack. Only three work.
- `WaitFrames` is a counting loop and does not wait for the picture.

## Reachability

- 13 procedures have no decoded call or pointer. Their headers say so.
- The `UnreachedReturn` blocks and `PulseVoice_Unused` have no known user.
- Loading works from a prepared save. The switch between the two save RAM pages could not be tested, because the emulator maps both to the same memory (toolkit issue TK-1).

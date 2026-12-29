# Handoff: round 1 commentary

- **Scope:** the whole ROM. Complete, nothing left over.
- **Input:** `pass-001-final`. The map, state and classification did not change (1 unknown byte at 0x3C254).
- **Result:** [source/game.asm](../../commentary/source/game.asm) with [review.json](../../commentary/review.json) (2,822 entries reviewed, 799 code units). Details and counts: [progress.md](../../commentary/progress.md).
- **Verification:** fresh byte-identical rebuild, [verification.json](../../commentary/verification.json). `reading-after.asm` is refreshed. The archive recipe reproduces the source (`python3 analysis/r1rec.py`).
- **Final editorial audit:** not done; reserved for final acceptance.
- **Unresolved:** [uncertainties.md](../../commentary/uncertainties.md).
- **Leads for redirect:** new R1-L7 to R1-L10; R1-L1, R1-L2, R1-L3 and R1-L5 have new notes ([leads.json](../leads.json)). None needs a changed boundary.

## Corrected names

| earlier | now | reason |
|---|---|---|
| `EvaluateDefenceNeed` | `ExpectedTaxRevenue` | it estimates income |
| `AiAttackerTurn`, `AiDefenderTurn` | `AiGuardPosition`, `AiAssaultPosition` | the roles are not tied to the side |
| `AiFireAttackCheck` | `AiHoldStrongpoint` | it decides whether to stay |
| `CountCastlesHeld` | `FindCastleTarget` | it returns a position |
| `IsShipmentEscort` | `IsInvaderOfficerHere` | it tests the invading army |
| `DevelopLandGain`, `DevelopFloodGain` | exchanged | each had the other's formula |
| `FindMostExperiencedOfficer` | `FindLeastExperiencedOfficer` | it keeps the minimum |
| `MonthlyEventDriver` | `SeasonalEventDriver` | it runs once in three months |
| `PhaseHousekeeping` | `RunPhaseAndCheckVictory` | it runs a phase and tests for the end |
| `InitStateSeasonFlags`, `UpdateStateSeasonFlags` | `RollInitialPriceAndMerchant`, `RollPriceAndMerchant` | they set the price and the merchant |
| `UpdateAudioInNmi` | `RunAudioAndWaitForVblank` | it is used while NMI is off |

The map still has the earlier names (R1-L7). `analysis/r1src.py` rebuilds the source from the notes and overwrites hand edits; edit the source directly from now on.

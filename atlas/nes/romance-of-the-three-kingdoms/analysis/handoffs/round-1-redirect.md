# Handoff: round 1 redirect

- **Attempt:** `analysis/redirect/r1-a01/`. Complete; no interrupted work.
- **Checkpoint:** `pass-001-final`, unchanged. 262159 of 262160 bytes classified; 1 proposed, 0 accepted so far.
- **Results:** [findings.md](../redirect/r1-a01/findings.md). **Unknown byte:** [rejection-review.md](../redirect/r1-a01/rejection-review.md).

## For disassembly

1. **Review 0x3C254, length 1.** Proposed: Code, Static, confidence 0.8, CPU $C244, banks [-,-,30,31], label `UnreferencedReturn`, no reachability claim. Accept or reject it from the evidence in the review; do not accept it only to complete the total.
2. **Carry the source names into the map** (R1-L7). Labels only, no boundary changes. Do it after the corrections below, so that the map gets the final names. Do not use `r1map.py commit`.

## For commentary

Line numbers refer to the current `commentary/source/game.asm`.

| place | correction |
|---|---|
| 14322-14334, `FindCastleTarget` | the byte at offset 11 is read through the officer pointer: use `Officer_MasterNumber`, write `*units.Officer.MasterNumber != holder`, rename label `@TestSecondMen` to `@TestHolder` |
| 45501-45512, `BubbleSortPointers` | `held` points into a list of words, not to an officer: write `held[0]` and `held[1]`, use a plain offset 2 instead of `Officer_Intelligence`, rename `@TestAge` to `@ComparePair` |
| 28250, 28650 | replace `Masters+Master_Daughters+1` with `Masters+Master_Hostility-1` (same value) |
| 223, 1341, 18486; header 1270-1273 | `SaveImageFirstByte` holds the byte from $7000, which the block copies skip. Suggested name `SavedByte7000`; correct the sentence about the first and last bytes |
| 27343, `AiBuyWeapons`; `AiMilitaryAction` | the caller tests for metal on one of two random branches; say so in both headers |
| 3181, `RebellionCheck`; `LocustPhase` | winter keeps the plague flag from autumn, so "this season" is not exact |
| 266, `State_Flags` | 64: set for state 20 (Loyang) in scenarios 1 to 3, never tested |
| 249, `Master_Human` | the value is 5 for Cao Cao in scenarios 4 and 5; bit 2 is never tested |
| 31062-31093, 45558, portrait parts | A: head with hair or headgear, ears, collar and background; B: eyes; C: nose; D: mouth, beard and chin. Styles 0 to 3: armoured soldiers, civil officials, old men, bearded warriors |
| 50123-50150, `CompositePortraitTiles_*` | these are rows: rename `Left`, `Middle`, `Right`, `Lower` to `Eyes`, `Nose`, `MouthUpper`, `MouthLower` |
| `CmdWar` | the missing argument is read from a leftover stack word; it was not zero when tested |
| `UnexplainedByte` | adapt to the decision on 0x3C254 |

In `uncertainties.md`:

- Remove the entries on portrait parts, scenario columns and loading. Loading now works from a staged save; only the page switch is untested.
- Reword `AiBuyWeapons`.
- Add that floods raise land value, and that the plague flag lasts into winter.

## Gameplay

New: scenarios 2 to 5, two players, demo with a watched battle that ends in an attacker victory and a captured state (natural); attacker victory by a human player, load, load with a bad checksum (artificial). See [scenarios.json](../scenarios.json).

## Leads

R1-L2, L4, L6, L8, L9 and L10 are closed. R1-L1 and R1-L7 are ready for disassembly. R1-L3 is closed with corrections for commentary. R1-L5 is closed for portraits; song titles need a listener. No other avenue has a useful prospect.

# Round 1 redirect, attempt r1-a01: findings

Input `pass-001-final`. The map, source, ROM and toolkit were not changed. "Artificial" marks results that needed edited RAM.

## R1-L1: byte 0x3C254

Proposed as Code. Argument, counterargument and the case for leaving it unknown: [rejection-review.md](rejection-review.md).

## R1-L2: scenarios, multiplayer, demo (natural)

- `scen.py N` starts each scenario with controller input. [scenario-compare.txt](scenario-compare.txt) compares the live records with the tables: every column matches for all 58 states, 14 masters and 255 officers in scenarios 2 to 5. Scenario 1 equals the save image.
- A check that does not depend on the table layout: every listed governor lives in his state and serves its master (34, 35, 46 and 58 states).
- State flag 64 is set for state 20 in scenarios 1, 2 and 3 only.
- `Master_Human` is 5, not 1, for Cao Cao in scenarios 4 and 5. Nothing tests bit 2.
- Two players: player 2 answers and gives orders on controller 2 ([log](two-players.txt), [picture](../../evidence/r1-two-players.png)).
- No players: the demo ran from January to October 195 with a flood, plagues and harvest ([log](demo-year.txt), [picture](../../evidence/r1-demo-year.png)). A second demo at strength 10 reached a watched battle in February and an attacker victory ([log](demo-strong.txt)).

## R1-L6: attacker victory

**Natural.** In the strength 10 demo, Cao Cao attacked state 37 with four officers against two and won. The state changed from master 5 to master 1 and the governor became officer 1. Both sides' gold was merged (914 + 332 = 1,246), and so was the rice after the troops had eaten. Both defending officers left the state ([log](demo-strong.txt), [picture](../../evidence/r1-demo-battle.png), start of the battle in `r1-demo-battle.snap`). The announced reason was not captured.

**Artificial start, then controller input.**

`win.py` set the defender's rice in state 5 to 0 in `r1-b15.snap` and passed. At the end of the day: "Yuan Shao's rice is gone! The fight is over". The state changed from master 4 to master 1, the governor became officer 1, and gold and rice became the sum of both sides (550 + 110 = 660; 0 + 4,618). The four defenders left the state; the two attackers and two free officers stayed. Cao Cao then received orders there. [Log](attacker-win.txt), [picture](../../evidence/r1-attacker-win-artificial.png). This is loss reason 4.

## R1-L4: loading a game (artificial stage)

`load.py` waits until `LoadSavedGame` starts, then puts in cartridge RAM the bytes that `SaveGame` would have stored for `r1-p3.snap`, with a sum computed by the script. The game's own code reported "Data loaded" and continued at state 7 in January 189 with all officer, master and state records equal ([log](load-ok.txt), [picture](../../evidence/r1-load-game-artificial.png)). A sum that is wrong by one gives "Data can't be used" and returns to the menu ([log](load-bad-checksum.txt)). This confirms the block ranges, the 204-byte last block, the byte sum and the signature. The page switch itself stays untested (TK-1).

## R1-L8 and R1-L10: no references

[refscan.txt](refscan.txt) lists every occurrence of each address, and of the address minus one, in the whole PRG.

- 13 procedures: no call, pointer, callback or page call. Every match belongs to another page's address space, to a different instruction, or to image and animation data. They are unused as far as static evidence can show.
- `UnreachedReturn_*` and `PulseVoice_Unused`: the same result. No song stream selects the instrument.

## R1-L9: flags

- State flag 64: the only masks applied to this byte are 1, 4 and 128 and their complements. State 20 is Loyang, the capital, but no code confirms a meaning.
- Disaster flag 8: the writers store only 0, 1, 2 and 4. `RebellionCheck` tests a value that cannot occur.

## R1-L3 and commentary challenge

`calls.py` calls procedures in the game's interpreter with chosen arguments (artificial) and compares the result with the formula in the comment ([log](formula-calls.txt)). 50 of 50 agree: `ExpectedTaxRevenue`, `ExpectedHarvest`, `DevelopFloodGain`, `DevelopLandGain`, `TroopPriorityScore`, `CompareWarStrength`, `ComputeMobility`, `UnitCombatStrength`. Twelve `RollCasualties` results lie in the predicted range. This also confirms that the exchanged names of the two gain functions are now right.

A script compared the width of 699 field reads with the declared field. It found the wrong names listed in the handoff.

| claimed oddity | result |
|---|---|
| `CmdWar` misplaces an argument | confirmed at 2:$863C-$864C. `AskNumber` then reads a leftover stack word. It was not zero in the test, so the map button was allowed as usual ([log](war-prompt.txt)) |
| `SendMessenger` ignores its random guess | confirmed |
| `AiBuyWeapons` ignores metal | incomplete. Its caller `AiMilitaryAction` tests metal, but only on one of two random branches. A state without metal gets there half the time, one with metal three times in four |
| `AiRewardOfficers` tests rice, spends gold | confirmed |
| no terrain factor for mountains | confirmed, with no effect |
| last save block has length $81CC | confirmed by the staged load |
| long operation 40 stores no result | confirmed at $FAC4; no procedure uses it |

New oddities:

- A flood raises land value. `floodcall.py` (artificial) triggered four floods and land rose every time, for example from 20 to 29. The lower the flood control, the larger the gain.
- In winter `LocustPhase` clears only the locust bit, so a plague from autumn still counts in the winter rebellion test. In the other seasons it clears all bits.

## R1-L5: portraits and songs

The portrait parts were drawn and viewed ([picture](../../evidence/r1-redirect-composite-faces.png); the colours are arbitrary). Part A is the head: hair or headgear, ears, collar and background. B is the eyes, C the nose, D the mouth, beard and chin. The four styles are soldiers in armour, civil officials, old men and bearded warriors. Song titles stay open: they need a listener, and no code depends on them.

## R1-L7: names in the map

Recommended: carry the source names into the map. The portable map is what gets shared, and it still has wrong names such as `EvaluateDefenceNeed` and the exchanged gain functions.

## Repeating the runs

Snapshots between steps go to `analysis/scratch/` and were deleted afterwards. Run the scripts from the workspace root.

- Scenario comparison: `scen.py N` for N = 1 to 5, then `cmp.py`.
- Demo at strength 10: `scen.py 2`, then `demo.py sc2.snap demo1.snap 'a 90'`, then `demofast.py 60000`. To skip the setup, load `evidence/r1-demo-battle.snap`.
- `win.py`, `load.py`, `calls.py`, `floodcall.py` and `warprompt.py` start from `analysis/evidence/` snapshots.
- `refscan.py` and `faces.py` need no emulator.

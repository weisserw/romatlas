# Commentary uncertainties

## Round 1 (carried; still valid unless noted under Round 2)

Phase-1 ambiguities are unchanged (see analysis/investigation.md, leads L-001..L-007).
Interpretation limits recorded during commentary:

- Game meaning of many variables is tentative and named mechanically: CountdownHi/Lo ($07FE/$07FF,
  BCD-like countdown with warnings; time limit vs energy not established), PlayStyle ($9A; values 1-4 now
  established by mode, see Round 2), HeroPower ($9C..$9F; regenerating meter spent by specials, $FF =
  unlimited) vs HeroHealth ($EB..$EE; 0 = knocked out), Var7xx flags.
- Object type numbers (ObjType & $1F) are only known through their ChooseNextAnimation / touch
  handlers; which enemy/hero each type is on screen was not checked at runtime.  Hero handler names
  (ThinkHeroType1/4/6/7/8/9) follow the type numbers, not hero names.
- Sound driver envelope command names describe register values, not musical intent.
- Unresolved-context calls: 46 named via `call` notes using either an explicit bank switch right
  before the call or the contract "mode handlers run with banks 8/9; animation/script handlers run
  with banks 12/13" (MapBanks8And9 in LevelLoop, MapBanks12And13 in RunObjectAnimations).  [Round 2:
  the nine calls that targeted unclassified bytes now target classified code and are named.]
- Data label extents for the bank-5 level tables (70 entries) come from the spacing of the
  parallel tables, not from an independent bound; several of those tables straddle phase-1
  unknown gaps (see redirect questions in analysis/handoffs/round1-commentary.md).
- Static-only code (walker) is commented as code; its natural reachability is not claimed.

## Round 2 (pass-002 code)
- Game identities stay mechanical: the "type 12" object driven from bank 1 (ThinkType12) and the
  Level12Script states (Var70B $C0-$E2) are a scripted character sequence in level $12; who/what it is
  was not checked on screen.  Mode-1 "rooms" (RoomClearBits, spawn records) and interior "guards"
  (GuardSpawnsLeft, level $15 boss) are named from the code flow, not from observed gameplay.
- Item system: CollectItem effects (health/power/bonus/recruit) are read from code; Var702 behaves
  like an item-credit counter (+3 bonuses, -4 for hero items) but kept its neutral name.  Message IDs
  ($13/$14/$16/$18/$4B/$06, $35-$45) were not rendered to text.
- Var700/CheckInteriorTimer: a countdown that ends in story page $88; what it represents is open.
- Table extents named in round 2 (bank 8 room/interior tables, bank 9 map tables) come from index
  domains in the consuming code; where the extent is not independently bounded the size only drives
  operand naming (Label+k), not a classification claim.
- Bank 1 Type12ScriptDir anomaly: three range-check branches target the table itself; documented as a
  probable latent bug, not as evidence of code.
- Several "Continues X" code islands remain separated by unclassified bytes (11 places); those bytes
  are phase-1 unknowns, not commentary gaps.

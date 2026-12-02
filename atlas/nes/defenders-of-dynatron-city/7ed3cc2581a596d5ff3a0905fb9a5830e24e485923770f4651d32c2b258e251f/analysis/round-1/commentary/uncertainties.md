# Commentary uncertainties (round 1)

Phase-1 ambiguities are unchanged (see analysis/investigation.md, leads L-001..L-007).
Interpretation limits recorded during commentary:

- Game meaning of many variables is tentative and named mechanically: CountdownHi/Lo ($07FE/$07FF,
  BCD-like countdown with warnings; time limit vs energy not established), PlayStyle ($9A; only value
  1 is set by classified code), HeroPower ($9C..$9F; regenerating meter spent by specials, $FF =
  unlimited) vs HeroHealth ($EB..$EE; 0 = knocked out), Var7xx flags.
- Object type numbers (ObjType & $1F) are only known through their ChooseNextAnimation / touch
  handlers; which enemy/hero each type is on screen was not checked at runtime.  Hero handler names
  (ThinkHeroType1/4/6/7/8/9) follow the type numbers, not hero names.
- Sound driver envelope command names describe register values, not musical intent.
- Unresolved-context calls: 46 named via `call` notes using either an explicit bank switch right
  before the call or the contract "mode handlers run with banks 8/9; animation/script handlers run
  with banks 12/13" (MapBanks8And9 in LevelLoop, MapBanks12And13 in RunObjectAnimations).  Nine calls
  target unclassified bytes and stay numeric with a note (bank 13 $BF50, bank 11 $AE5B/$BA8A, bank 1
  $BEC8/$BE10).
- Data label extents for the bank-5 level tables (70 entries) come from the spacing of the
  parallel tables, not from an independent bound; several of those tables straddle phase-1
  unknown gaps (see redirect questions in analysis/handoffs/round1-commentary.md).
- Static-only code (walker) is commented as code; its natural reachability is not claimed.

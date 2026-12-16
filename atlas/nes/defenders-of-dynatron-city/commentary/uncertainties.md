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

## Round 3 (pass-003 code)
- Round-2 notes resolved by pass-003: MapLevelList is now a 20-entry block (bank 9 $A08B-$A09E);
  bank 14 $C26F-$C273, $C926 and $C93D are observed code; only 1 "Continues X ... unclassified" island
  remains (bank 13 ThinkType28 around the 2-byte unknown at $B81E).
- About 0.5 KB of new code (L-017 and L-019/L-021) has no classified caller.  Each such routine is
  commented with its mechanics and "no classified caller (reachability unknown)"; purposes such as
  PlayPauseSound (sound $62 via driver entry $8009), ApplyHitWithHurtAnim, GetSpawnSlotLimit and
  ScriptParkOffscreen are tentative readings.  CheckSpecialItemMsg_Bank5Copy is an exact copy of the
  bank-15 routine.
- Bank 13 ThinkHeroType9_BypassedTile/SnapToExit: a tile test skipped by an unconditional JMP; read
  as patched-out code, not proven.
- Corrected a round-2 defect: CheckSpecialItemMsg's head had both conditions inverted (message shows
  when ProgressFlags bit3 is clear; music/message $0A when the $C430 bit is set).  Stale "no classified
  caller" heads of SetObjFrameFromTable, SetObjFrameFromBank12A/B and StepXTowardPlayer fixed (they are
  jump targets of bank-9 touch handlers / a bank-12 script).
- 10 unknown bytes (7 runs) keep raw bytes with per-run notes (lone RTS bytes after JMPs, a possible
  CLC/LDX entry prefix, an LDA #imm stub, a CLC/RTS stub); code versus data stays undecided.
- Generic data added by L-023 (~1.2 KB, 95 ranges) has only the boundary note; no consumer known.

## Round 4 (pass-004 data extents)
- Resolved by pass-004: bank 14 $C8D1 is entry 17 of BonusMessageTable ($C8C0-$C8D1, 18 entries;
  read via PickBonusMessage_Index with A = $11 from RandomItemBonus_Credits), and bank 15 $E764-$E765
  is the tail of the 116-byte record $E6F2-$E765 (parallel to $E5F2-$E665).  The round-3 notes
  offering CLC / LDX $15,Y entry-prefix readings for these bytes were removed.
- Still undecided: the purpose/format of the two parallel bank-15 records (no consumer known).
- 7 unknown bytes (5 runs, L-026) keep raw bytes with per-run notes: b12 $98FC, b13 $B81E-$B81F,
  b14 $CA64, $D042, b15 $E7F9-$E7FA.

## Round 5 / final (pass-005 manual fallback)
- The 7 bytes of lead L-026 (b12 $98FC `60`, b13 $B81E-$B81F `A9 F4`, b14 $CA64 `60`, b14 $D042 `60`,
  b15 $E7F9-$E7FA `18 60`) are now kind Data with provenance Manual.  This is an explicit
  USER-DIRECTED FALLBACK (analysis/handoffs/final-fallback.md), not an analysis result: generic data,
  meaning unknown, not observed or statically proven.  The code-vs-data ambiguity from the L-026
  rejection review (analysis/handoffs/round3-redirect.md) is unchanged: each run may equally be an
  unreferenced RTS / "return A = $F4" / "return carry clear" stub after an unconditional transfer.
  Source notes say this; no label or meaning was invented.  The round-3/4 "unknown" notes for these
  runs were replaced, and the ThinkType28 "Continues" note now says the gap is manual-fallback data.
- Bank-14 animation tables (named this round): AnimFrameTblA/AnimFlagsTblA/AnimTimerTblA ($D8C1/$D9C1/
  $DAC1) and AnimFrameTblB/AnimFlagsTblB/AnimTimerTblB ($DDC1/$DEC1/$DFC1).  Roles follow from the
  consumers (SetPartAnimFromSetA/B, SetObjFrameFromSetA/B).  Each set is five $100-spaced tables
  ($D7C1-$DBC1, $DCC1-$E0C1); the first and last of each are read only by HeroKnockOutCheck and their
  roles are open.  Table extents (highest animation index) are not established; only base labels exist.
- ObjRecordAnim/Frame/Type/Gfx (bank 9 $AEB1-$AEC0): record 0 is the debris object of
  ReplaceWithDebris; the meaning of records 1-3 (selected by bank-8 callers) is not established.
- ClearNametable1IfWide: "levels that scroll across two screens" is a tentative reading of the
  LevelInfoTable low nibble.

# Commentary uncertainties (round 1, carried and updated in round 2)

Interpretations below are from static reading of the code; none were re-tested at runtime
in this phase.

- Player weapons: PlayerWeapon 0 is treated as a knife (melee hit object, FindEnemyInMeleeRange);
  1/2 as two gun types. Exact in-game names unknown.
- Player state names for states 15-18, 24, 27 and 31 (diagonal/upward firing, ladder top/bottom)
  are inferred from button masks and animation sets; the $A0 (Right|Down) mask in the "diagonal"
  tests is odd and may mean something else.
- GameFlags bits: bit5 = round-select cheat, bit3 = intro already shown, bit1 = player dying /
  no-damage, bit0 = cheat effect tested in PlayerState_Hurt (survive without energy?), bit4 = walk-in.
  Cheat sequences 1/2 (lead L-R1-009) not verified.
- Bosses: banks 9/10/11 contain seven fixed-screen battles (BossA = bank 9, BossB..BossG) built on
  one template; letters are arbitrary. Round-2 disassembly placed them by spawn records (round
  index 0: B; 1: C, D; 2: A; 4: F; 5: G; E via GameLoopRestartSpecial). Helper names in banks 10/11
  are assigned by analogy with the bank-9 boss.
- Object fields with mode-dependent meaning (Obj_XFrac/Obj_YSpeedId/Obj_YStep/Obj_XVel...) are
  reused differently by StepObjectLinear, ApplyVelocity and the path movers; names reflect the
  main use.
- Item types (ItemType 1/2 weapons, 3 extra life, 4 bonus) come from CheckItemPickup; graphics
  not checked.
- Data banks 3, 4, 5, 8, 13 and large generic blocks: roles inferred from pointer targets
  (sound streams in bank 3, animation sets in bank 4/5, map data in banks 8/9/13); internal
  layouts not verified.
- Structural doubts from round 1 (L-C1-001..003) were resolved by pass-002 (boundary corrections
  and classification of the former unknown ranges).

## Round 2 additions
- Static-only routines with no known caller (structure clear, reachability unresolved):
  CheckPlayerOutOfEnergy, StepBlinkSequence, DemoInputRecorder, BcdSubtract, TogglePauseOnStart,
  PrimeRowBuildAtOrigin/ScheduleRowBuildDownOnce, RetreatColumnRing, Far_PaletteEditor.
  "Leftover/development" readings are tentative (lead L-C2-001). RAM $D0 role unknown (only
  incremented by PrimeRowBuildAtOrigin).
- SndCmd_Halt ($CC) "hold" meaning inferred from the missing pointer advance (L-C2-002).
- PaletteFlashTables +48 (24 colour bytes) are not indexed by the code; purpose unknown.
- Wreck scripts (bank 9 $BA17, bank 10 $8EFC): 3-byte record format read through Obj_ScriptLo/Hi
  by the wreck state; per-record meaning not decoded.
- Generic data notes (bank 2 $9EE6, bank 6 $9117, bank 7 $ADD2/$AF02, bank 11 $A907, bank 12
  $86C0/$8B1C): format matches neighbours; owning record not identified.
- $F0F3/$F101 column-map pointer tables: 7-word extent inferred from sibling-table stride.
- Bank 2 $8E6E: the single unknown byte (RTS opcode); no discriminating evidence (L-R2-001).

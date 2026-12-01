# Commentary uncertainties (round 1)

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
- Bosses: banks 9/10/11 contain seven fixed-screen battles (Boss, BossB..BossG) built on one
  template; letters are arbitrary, their rounds were not traced, and helper names in banks 10/11
  are assigned by analogy with the bank-9 boss.
- Object fields with mode-dependent meaning (Obj_XFrac/Obj_YSpeedId/Obj_YStep/Obj_XVel...) are
  reused differently by StepObjectLinear, ApplyVelocity and the path movers; names reflect the
  main use.
- Item types (ItemType 1/2 weapons, 3 extra life, 4 bonus) come from CheckItemPickup; graphics
  not checked.
- Data banks 3, 4, 5, 8, 13 and large generic blocks: roles inferred from pointer targets
  (sound streams in bank 3, animation sets in bank 4/5, map data in banks 8/9/13); internal
  layouts not verified.
- Structural doubts (see analysis/leads.json L-C1-001..003): referenced code inside unknown
  ranges, and static code regions starting one or more bytes before the real entry
  (bank 9 $B72C, bank 10 $8C2A, bank 10 $8F27).

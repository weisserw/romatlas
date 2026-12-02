# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- Reachability (not structure) of RunPpuQueue/EnqueuePpuTask ($C016/$C056) and the
  handler table $C000: no caller/enqueue seen; handlers are also called directly.
- ScoreFieldDescs ($C00A): DrawScorePair rejects index >= 9 but only 3 descriptors
  exist; nibble values 2-7 would read code bytes. Assumed never used.
- Game-identity names (lander, mutant, humanoid, stargate, smart bomb) follow the
  Defender/Stargate design and match observed mechanics (abduction lifts a ground
  tile into FallingHumanoid; kind 3 after reaching the top; 2x2 icon that warps the
  ship). Not confirmed by external documentation.
- Roles of Obj0540, Obj05E0/Obj0600 pair, Obj0620 pair, EnemySlots2 ($0560/$0580
  wanderers, $05A0/$05C0 shooters) are mechanical only; their Defender II enemy
  names are not identified.
- ScoreAreaState ($A1) / ScoreAreaSwap: only static code sets it nonzero.
- Sound: individual effect identities (which game event each bit is) are not mapped;
  $F90A-$F918 has no identified reader; song 0 header only via unused index 0.
- Exact scanner scaling constants and several timer periods are read, not tested.
- Var34/Var36/Var37/Var39/Var3C/Var0104 and $0100=$0F written at reset are partly
  understood state-machine flags; Var_A0, Var_A8-Var_B0, Var_BA-Var_BC, Var_C4 keep
  address names.

# Commentary uncertainties

Carried from round 1 (analysis/round-1/commentary/uncertainties.md) and revised in
round 2 on checkpoint pass-002 with the redirect r1-a / round-2 real-game findings.

## Resolved or revised in round 2
- RunPpuQueue/EnqueuePpuTask ($C016/$C056), table $C000 and SubtractPoints ($C25D):
  no caller or enqueuer anywhere (redirect SF-2/SF-4); documented as unreachable in
  practice. Structure unchanged.
- ScoreFieldDescs ($C00A): extent exact (3 records); all callers pass nibbles F/0/1
  and 8 ("none", rejected). Source note updated.
- ScoreAreaState ($A1): invariantly 0 under all direct writers; ScoreAreaSwap's
  $E897-$E8CB is unreachable (probably a removed feature). Limit: indirect zero-page
  stores were not exhaustively excluded (SF-3).
- $F90A-$F919 (16 bytes, incl. $F919) has no reader; SfxSweepA/B relabelled at
  $F91A/$F926 with operands SfxSweepA-1,y / SfxSweepB-1,y (index 1..12).
- Song 0 / MusicIndex[0]: CORRECTION to redirect SF-5. MusicUpdate's `tya; bne
  @loadHeader` sends song 0 to the reset step (@song0Reset, silences triangle and
  pulse 2) which then FALLS THROUGH into @loadHeader, so song 0's header ($FE5D) is
  loaded and played. Sound $10 (requested at game start) is the game-start tune, not
  "stop". The $FD4D-$FD52 region is Observed in natural play, consistent with this.
- Sound map: every sound number is now named from its requester (PlaySound comment);
  sound 1 has no requester (its routine $F9AB-$F9FF is the never-fetched SFX).
  Sound $13 (title tune) plays at power-on and on every 5th game over (divider).
- Lives are Lives $54,x (3 at game start, one spent as the first wave starts); $3E is
  only the sound-$13 divider.
- Wave-end sequence and slow timers confirmed at runtime (one step per 11 frames).
- No ending: waves repeat, tier capped at 3; game over is the only exit (SF-6).
- Former Var names given roles: OnePlayerOut ($34), TurnEndPending ($36),
  WaveStartMode ($37), TitleSubState ($39), MenuStartLatch ($3C), MenuShown ($0104),
  and the $A9-$C4 work variables (see equates).
- Round-1 statements about "observed play" were attract-demo observations; the
  source now refers to traced real games (menu, 1P/2P, wave completion, game over).

## Still open (investigated, not resolved)
- Enemy group identities beyond Defender-style naming: landers/mutants/humanoids/
  stargate/smart bomb follow mechanics; Obj0540 looked like a saucer that hunts the
  ship (tentative "baiter"); Obj05E0/Obj0600 pair, Obj0620 pair, wanderers
  ($0560/$0580) and shooters ($05A0/$05C0) keep mechanical names. Needs sprite/CHR
  correlation; readability only.
- Sound-effect identities are inferred from requesters, not from listening.
- LanderPickup's off-screen branch (@pageDiffSign/@tryNextOffscreen): the page
  arithmetic that lets a lander in another sector take a humanoid is only partly
  understood.
- MoveFiringEnemy's in-band reversal tests the sign of the LOW velocity byte; the
  intended rule is a guess.
- MutantHoldFlag ($A9) is only ever written 0, so MutantSteerHorizontal's "zero VX"
  path is dead; IncrementField16's effect on mutants (bumps OBJ_TARGET_X) is unclear.
- Var_BC is written 1 at game start and never read. $0100=$0F at reset: purpose
  unknown (it is also the value written to APU_STATUS).
- OBJ_09 (set to 2/3 by enemy kind) role unknown.
- Scanner scaling constants and several timer periods are read, not tested.

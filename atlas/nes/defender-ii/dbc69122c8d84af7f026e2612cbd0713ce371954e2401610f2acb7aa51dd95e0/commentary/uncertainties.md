# Commentary uncertainties

Carried from round 1 (analysis/round-1/commentary/uncertainties.md) and round 2
(analysis/round-2/commentary/uncertainties.md); revised in round 3 on checkpoint
pass-003 with the redirect r2-a findings (lead L9).

## Resolved at final acceptance (lead L10, redirect r3-a)
- MoveFiringEnemy: a shooter's VY ($05A0/$05C0) is only ever $0040 or $FFC0
  (EnemySlots2WaveInit, swapped by NegateField16; no other VY writer reaches these
  records), so the low-byte sign test gives the true direction. Rule: inside the
  band ship Y-$14..+$0C a shooter heading toward ship Y+4 is reversed, i.e. pushed
  away from the ship's row (the earlier "turn back across the line" guess was
  wrong). Natural replay agrees (analysis/redirect/r3-a/shooters-natural-c0.json).
- IncrementTargetX: no code reads a mutant's OBJ_TARGET_X (readers are
  SteerRecordTowardShip, SteerPairRecord and AimAxis on other records), so the
  increment has no effect on mutants. It runs often in natural play
  (shooters-natural-c7000.json).
- MutantHoldFlag ($A9) is only ever 0 (MutantChase stores Y = OBJ_STATUS = 0), so
  MutantSteerHorizontal's "zero VX" path ($E1D4) is dead.

## Resolved or revised in round 3
- OBJ_09 is the sprite palette/priority byte, now OBJ_PALETTE: DrawMetasprite ORs
  (+9 & $23) into every OAM attribute (palette bits 0-1, priority bit 5). Values
  used: templates 0-3, AnimateEnemies 2/3 by kind, ship flash 1 (priority never
  set). The former OBJ_ATTR (+8) is now OBJ_FLIP: bit 4 -> OAM horizontal flip
  $40, bit 0 -> OAM vertical flip $80 (writers store only $00/$10, so the
  vertical-flip path at $C55A is static only). Confirmed against OAM on natural
  snapshots (redirect r2-a obj09-oam-check.txt).
- OBJ_TILES is stored high byte first: now OBJ_TILES_HI (+6) / OBJ_TILES_LO (+7).
  High byte >= $80 = ROM tile-list pointer; otherwise the low byte is the first of
  consecutive tile numbers (enemy records use $00:$A0/$BC).
- LanderPickup rule resolved: ring distance D = humanoid - camera (page 0 counted
  as page 2 while CameraXPage = 1). On-screen lander: humanoid on screen 3-6 px
  right of it (round 2 said 2-6). Off-screen lander (3-in-8 chance): the
  highest-numbered humanoid with D = 256..511 (off screen past the right edge).
  The on-screen loop omits `sec`, so after a carry-clear rejection the next
  distance is one pixel lower. Natural runtime: 16/16 off-screen abductions
  matched the prediction, the on-screen one had humanoid X = lander X + 3.
- Song 0 at game start: confirmed by trace (redirect r2-a song0-result.json);
  SF-5 "never loaded / stop" is wrong everywhere.
- Special groups: Obj0620 pair, Obj05E0/Obj0600 pair (tier 3) and Obj0540 all
  spawn in natural play; Obj0540 is drawn as a small saucer (tentative "baiter").
  SteerObj0540's bottom wrap ($D8BC) and sector 1-2 VX = -3 ($D8C8) remain
  unfetched (provenance only).
- Burst RAM renamed from stale scanner names: BurstFrac ($0380), BurstDeltas
  ($03A0). IncrementField16 renamed IncrementTargetX.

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
  stargate/smart bomb follow mechanics; Obj0540 is drawn as a small saucer that
  hunts the ship (tentative "baiter"); Obj05E0/Obj0600 pair, Obj0620 pair, wanderers
  ($0560/$0580) and shooters ($05A0/$05C0) keep mechanical names. Needs sprite/CHR
  correlation; readability only.
- Sound-effect identities are inferred from requesters, not from listening.
- Var_BC is written 1 at game start; $0100 = $0F at reset (the same value as the
  APU_STATUS write). No reader of either was found (static scan plus a sampled RAM
  watch, redirect r2-a F8); described mechanically, purpose unknown.
- Scanner scaling constants and several timer periods are read, not tested.
- Remaining Static code (about 500 B on pass-003) is a reachability/provenance
  matter only: no static route (PPU task queue, SubtractPoints, sound 1),
  invariant-guarded paths (IRQ, ScoreAreaState $A1, MutantHoldFlag) and tails
  needing rare states (analysis/redirect/r2-a/static-island-review.md). Source
  comments describe each as unreachable/unused or rare where established.

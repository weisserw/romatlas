# Commentary uncertainties

Investigated limitations after round-1 commentary (static reading only; no new runtime
experiments this phase). Mechanics in source comments are exact; the items below are
interpretations or unknown purposes.

- Game identity: the "Obake no Q-Taro" hypothesis from analysis/gameplay.md was not used
  to justify names; names come from mechanics (shot, flight, power, clock, boxes, boss).
- SceneScriptFrame/SceneStep0-5 ($AFE3-$B0C6, L-001): scripted player walk/bob/reveal sequence
  dispatched on SceneStep ($07); no caller found. Plausibly an ending or unused cut-scene
  (fits L-006, no ending observed). SceneStep is also 1 on the title and the stage-clear tally
  sets it to $FF as a "done" flag.
- Static-only helpers with no caller: ObjWanderOrJump ($982A), ObjProbeAbove ($9899),
  SfxUnusedCE81/SfxUnusedCE8C ($C9B9/$C9C6), SoundUpdateIfDemo ($CF1D) (L-002).
- ScrollStatus ($00): stores the CPU status after the scroll add; only bit0 (carry = page
  crossed) is consumed. The bonus-A death path forces it to 1; intent unclear.
- SkyPaletteAux ($6D): written per hour from HourPaletteAux; no reader identified.
- LivesEnabled ($06FF): only written at reset ($FF); a zero would give infinite lives
  (debug switch?). StatusRow2/DrawLives naming assumes tile $2D is a life icon.
- ObjectAux5F8 ($05F8-$05FF) and RandomTriplet ($0603-$0605): the last-page box selection
  uses them; exact role of the $05F8 bytes beyond "free/used" is unresolved.
- Falling below Y=$D0 on a normal stage raises EventFlags $02 (enter bonus B) - mechanically
  certain; the gameplay meaning (pit leading to a bonus area) was not runtime-tested.
- MoveProjectile uses LoopStageOffset ($5C, +8 per completed 12-stage loop) as the enemy
  projectile lifetime: later loops get longer-ranged shots (inferred difficulty scaling).
- Object handler names (ObjHandler_*) describe the helper combination only; enemy identities
  per type are unknown. Edge spawn, placements and item layouts are decoded structurally.
- Boss interpretation ($A0-$AF, BossShots $0380): stages 2/5/8/11 last page; the boss is
  stunned when ThrowItemFlags bit3 (thrown item hit) is set and an enemy touches it. Not
  confirmed by runtime observation in this phase.
- Data sub-table extents in $B8BD-$C818 and $A1C7-$A63C are bounded by the next
  consumer-referenced table start; tails of the last table in each group may include padding.
- Music identity per starter (title, clear, game over, stage, bonus) follows callers; SFX
  names (SfxAttackA/B, SfxNoiseB, etc.) are by caller context.

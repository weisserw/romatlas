# Commentary uncertainties

Round 2 (pass-002). Carried from round 1 (analysis/round-1/commentary/uncertainties.md) and
revised with the redirect r1-a1 runtime/static audits (L-008) and the round-2 last-page box
scenario (L-009, SC-17). Mechanics in source comments are exact; the items below are
interpretations, unknown purposes, or conclusions with their evidence.

## Resolved since round 1
- SceneScriptFrame/SceneStep0-5 ($AFE3-$B0C6, L-001/L-006): no reference of any form to
  $AFE2/$AFE3 (direct, LE pointer, split immediate, RTS-trick push, the six `jmp (Temp0)` tables).
  The scene is unreachable. It is not an ending: the game has none - @next_regular_stage ($8142)
  wraps StageIndex 12 -> 0 (LoopStageOffset +8) and WaitStageEvent only handles bonus A/B, clear
  and death. Its purpose (unused cut-scene) remains a guess. IntermissionScoreLine $B0C7 is live.
- Unreferenced code (L-002 corrected scope): only ObjWanderOrJump $982A-$983E (+ its callee
  ObjProbeAbove $9899-$98B2), SfxUnusedCE81/CE8C $C9B9-$C9D2 and SoundUpdateIfDemo $CF1D-$CF20.
  $983F-$986D, $C9D3, $C9E0 and $C9ED are called.
- LivesEnabled ($06FF): the only writer is TitleLoop $8053 (always $FF, every title entry). The
  zero branches ($8202 skip of the life decrement, $B2AF Y=6 intermission variant) are unreachable
  without external RAM modification. Possibly a leftover debug switch.
- Runtime-confirmed (redirect r1-a1, mostly artificial routes): boss fight on StageIndex 2 (enter,
  patrol/shots, item pickup + throw, stun, walk-off, clear countdown, tally); falling into a pit on
  a normal stage enters bonus B; bonus B clear returns to the saved stage ($8134); bonus A time-out
  fall is a death that returns to the saved stage without losing a life ($8196); attract demo from
  the title time-out with DemoInputScript, aborted by Start ($85D9); all four tally bonus kinds.
- Last-page boxes (L-009, SC-17, artificial, StageIndex 0): the item touch test (ItemTouchesPlayer)
  compares the player with the item's OAM sprite position, not the stored item X/Y. Touching slot
  i >= 10 sets LastPageItemIndex = i - 10 ($8ED3); RandomTriplet[0] -> goal (GoalData, EventFlags
  $10 then clear), [1] -> enemy in object slot 1 via the mid-operand entry EnemyBoxSlot1 ($AA02),
  [2] -> object slot 0 ($A9FF); other boxes are just erased.

## Still open
- ScrollStatus ($00): stores the CPU status after the scroll add; only bit0 (carry = page
  crossed) is consumed. The bonus-A death path forces it to 1; intent unclear.
- SkyPaletteAux ($6D): written per hour from HourPaletteAux; no reader identified.
- StatusRow2/DrawLives naming assumes tile $2D is a life icon.
- ObjectAux5F8 ($05F8-$05FF): used by PickRandomBox as free/used markers for the box choice;
  any further role is unresolved.
- MoveProjectile uses LoopStageOffset ($5C, +8 per completed 12-stage loop) as the enemy
  projectile lifetime: later loops get longer-ranged shots (inferred difficulty scaling).
- Object handler names (ObjHandler_*) describe the helper combination only; enemy identities
  per type are unknown. Edge spawn, placements and item layouts are decoded structurally.
- Bosses on StageIndex 5/8/11 use the same BossLogic with boss index 1-3; only index 0 was run.
- Data sub-table extents in $B8BD-$C818 and $A1C7-$A63C are bounded by the next
  consumer-referenced table start; tails of the last table in each group may include padding.
- Music identity per starter (title, clear, game over, stage, bonus) follows callers; SFX
  names (SfxAttackA/B, SfxNoiseB, etc.) are by caller context.
- Game identity: the "Obake no Q-Taro" hypothesis from analysis/gameplay.md was not used
  to justify names; names come from mechanics (shot, flight, power, clock, boxes, boss).

# Commentary uncertainties

Round 4 (pass-003, final acceptance): L-012 applied; each "Still open" item below has its exact
mechanics and an explicit uncertainty note in source (ScrollStatus RAM note, MoveProjectile /
ProjectileLifetime, the ObjHandler_* block header, the PlayTitleMusic starter header).

Round 3 (pass-003): carried from round 2 (analysis/round-2/commentary/uncertainties.md) and
revised with redirect r2-a1 (L-011; analysis/handoffs/round-002-redirect.md F1-F7).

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

## Resolved in round 3 (L-011, redirect r2-a1)
- SkyPaletteAux ($6D) is vestigial and write-only: HourPaletteAux ($A786) is 16 zero bytes, so
  only 0 is stored (StageRestart, SetSkyColor, DrawIntermission). No classified operand form can
  address $6D (indexed bases are bounded below it or by cpy #6), and a runtime read watch over 3
  hour roll-overs saw 0 reads (control address $6C was read). Original purpose unknown.
- Bosses 1-3 (StageIndex 5/8/11, SC-18): same BossLogic sequence as boss 0; BossY = $B8/$B8/$98 =
  BossYTable[1..3]; @start_entry ($D642) runs at every boss start.
- Data sub-table extents ($A1C7-$A63C, $B8BD-$C818; L-003/L-004): every pointer group tiles its
  block exactly with uniform record sizes, the last record is complete, so there is no padding
  (analysis/redirect/r2-a1/ptr_groups.log). LastPageData has 8 records per group because
  PickRandomBox masks with AND #7; boss stages share the empty LastPageCells $C719 / LastPageData
  $C7C9 groups; StageIndex 15/16 share the empty ObjectPlacements set $C29F.
- Bonus-B item quirk (SC-19, artificial route; bonus B itself is naturally reachable): ItemPageLists
  has 16 pointers, so StageIndex 16 uses $0201 (PaletteBuffer+1) as its page list; layout numbers are
  palette colours and the layout pointers ($0000, $9000) lie outside ItemLayoutPointers, so garbage
  item records are built from zero page / code bytes on every bonus-B entry. Documented at
  GetItemLayout and ItemPageLists; visible effect: none (see round 4).
- ObjectAux5F8 ($05F8-$05FF, renamed BoxUsedFlags in round 4): runtime shows only the PickRandomBox used markers (part-10 triplet
  5,0,1 marked entries 0, 1, 5); no other role found.
- Part-5 mid gate (E6) and part-10 box setup (E5) confirmed at runtime (artificial routes).

## Resolved in round 4 (L-012, redirect r3-a1)
- Bonus-B overflow items have no effect: @bonus_b_frame ($844F) never calls UpdateItems or
  CollectItem, so the garbage records are never drawn or touched; runtime showed 0 accesses to
  Items ($0300-$034F) over 60 bonus-B frames, item OAM slots stay $F0, and the next StageRestart
  rewrites both halves. Noted at GetItemLayout, ItemPageLists and @bonus_b_frame.
- Life icons: DrawLives draws Lives ($4F) copies of tile $2D (runtime: Lives 2 and patched 4
  gave 2 and 4 icons); Lives drops per death and the game ends below 0, so they are spare lives.

## Still open
- ScrollStatus ($00): stores the CPU status after the scroll add; only bit0 (carry = page
  crossed) is consumed. The bonus-A death path forces it to 1; intent unclear.
- MoveProjectile uses ProjectileLifetime ($5C; named LoopStageOffset before round 4; starts at
  12 from InitPlayerVarsTemplate, +8 per completed 12-stage loop) as the enemy projectile
  lifetime: later loops get longer-ranged shots (inferred difficulty scaling).
- Object handler names (ObjHandler_*) describe the helper combination only; enemy identities
  per type are unknown. Edge spawn, placements and item layouts are decoded structurally.
- Music identity per starter (title, clear, game over, stage, bonus) follows callers; SFX
  names (SfxAttackA/B, SfxNoiseB, etc.) are by caller context.
- Game identity: the "Obake no Q-Taro" hypothesis from analysis/gameplay.md was not used
  to justify names; names come from mechanics (shot, flight, power, clock, boxes, boss).

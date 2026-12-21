# Cave (banks 10/11) commentary notes — worker "cave"

Status (round 2, map pass-002): bank10.asm and bank11.asm complete to the standard; all
"[r2 carry]" spans rewritten; build.py --own OK byte-identical; check.py TOTAL 0.
Physical offsets are file offsets.

Round-2 changes:
- Handler lists labelled (19 lists): Cave_BlankHandlers, Cave_PlayerHandlers,
  Cave_PushBossHandlers, Cave_CameraHandlers, Cave_FallerHandlers, Cave_DropHandlers,
  Cave_CarrierHandlers, Cave_BobberHandlers, Cave_DiverHandlers (type 8),
  Cave_DiverRespawnHandlers (type 15), Cave_WalkerHandlers, Cave_DasherHandlers,
  Cave_PickupHandlers (11-14), Cave_FlyerHandlers, Cave_FinalBossHandlers,
  Cave_BossShotHandlers, Cave_PlayerShotHandlers, Cave_RumbleHandlers, and the
  unreferenced Cave_UnusedHandlers ($8C33).
- Player states reached only via Cave_PlayerHandlers named: Cave_PlayerHurt, _Knockback,
  _Damage, _Fell, _Respawn, _FallMove (state 9), _Dying, _EndingWalkIn, _EndingStop,
  _EndingWait; Cave_StartPlayerDeathHop. Constants CAVE_PLAYER_CONTROL/KNOCKBACK added.
- Unreferenced code named (static-only, possibly unused): Cave_RestorePalette,
  Cave_AdvanceModeStep, Cave_SetArenaStep, Cave_ReloadSpawnPosition, Cave_StartMusicStream0,
  Cave_PlayRumbleStep3, Cave_CopyCameraVelToBossAccel, Cave_RandomTopPosition,
  Cave_ObjRestartTimer, Cave_TurnTowardPlayerY, Cave_ShowRoomInScore (debug-like),
  Cave_ClearRowBuffer, Cave_SetAltSprite0 (+ Cave_AltSprite0Entry), Cave_DrawScrollRow,
  Cave_ClearAttrShadow.
- Data labels: Cave_BlankSpriteLayout, Cave_StreamStop, Cave_BossStreamA/B,
  Cave_EndingStreamCopies (entries 4-6 = byte copies of fixed streams 1-3),
  Cave_SpriteLayouts, Cave_BlockTileMaps; Cave_FirstRoomPlacement is now a label in
  bank11 (was an equate in bank10).
- Applied corrections: 30 room spawn pointers; $A600-$A60B is code and the old observed
  reads were page-cross dummy reads (L015); HUD list starts at 91676; Cave_PaletteSets+1
  pad byte explained; lone RTS residuals 84400/84426/84437/86326/88593 noted as unreachable.

## Structure questions for redirect
- Correction to CAVE-83 (r1-a proposals stay immutable; this is the correction record):
  two of its "unreferenced" sprite layouts are loaded by split immediates: $AAF6 by
  Cave_FlyerDescend (phys 84724/84729) and $AAE3 by the burst sprite code (phys
  87572/87577). 11 records remain unreferenced (listed in the Cave_SpriteLayouts comment).
- Lone RTS residuals (84400, 84426, 84437, 86326, 88593) await the ROM-wide JMP+RTS
  decision; commentary already treats them as unreachable code bytes.

## Unresolved meanings / quirks
- cavePushDelay starts at 0 (page-2 clear); the 8-unit nudge in Cave_PushBossHit first
  happens on the 256th strike, after which the delay is reloaded with 1 so every later
  strike nudges. The defeat is the post-strike slide: past world X $C0 the boss falls
  (state 9) and is gone (state 11); seen at runtime after a forced strike (r2-a,
  $0233=8). A natural, unedited strike has not been observed.
- Push boss state 5 (Cave_PushBossAttackA) and state 7 are never set by any code found;
  player state 9 (Cave_PlayerFallMove) likewise.
- Cave_CheckPlayerStrikesBoss reads Cave_PlayerPoseHitPoints for pose 5 past the table
  (bytes $CD,$89 of Cave_PushBossHandlers).
- Cave_SetPlayerShotFrame indexes Cave_PlayerShotFrameTimers with 2*objWorkC (reads into
  Cave_PlayerHandlers for index 2).
- Cave_BossShotWait: the random X offset from Cave_ObjStartFall is overwritten by
  Cave_PlaceAtBossMuzzle.
- Cave_AddRides: 99 + 1 gives 90 (tens capped, ones still wrap).
- Room exit rows 31/32 (prev/next 26/32 and 27/1) look odd; probably unreachable.
- $A475 record [$A47D, $204A, 0, 0] + "battle",0 (91269..91284): probably a leftover
  text record; $204A as a nametable address is tentative.
- Type names (faller, drop, carrier, bobber, diver, walker, dasher, pickup, flyer) are
  behavioural, not game meanings.
- Resolved by pass-002: handler lists, motion templates, bank-11 table layout, music
  streams, the "Data; Observed" chunks over code at 91664..91675.

# Cave (banks 10/11) commentary notes — worker "cave"

Status: bank10.asm and bank11.asm complete to the standard; build.py --own OK byte-identical;
check.py TOTAL 0. Physical offsets are file offsets. Changes this pass: headers for all
remaining routines, notes on all chunks, constants CAVE_GRAVITY, CAVE_TYPE_PUSH_BOSS,
CAVE_PB_* (push boss states), MUSIC_* / NMI_* / MMC1_CTRL_DEFAULT / CAVE_* in operands,
#<Label pointer immediates (Cave_BossShotTemplate, Cave_BlockDefs, Cave_PaletteSets,
Cave_HudPlacementList, Cave_FirstRoomPlacement, Cave_BgChrTiles+1).
Rename: Cave_LoadCaveBgChr -> Cave_LoadSpriteChrBlocks (it loads pattern table 0 = sprites).

## Structure / classification questions for redirect
- Object handler lists are classified Unknown but are 2-byte handler lists read through
  Cave_TypeHandlerLists by Cave_RunObjectHandler: type 2 86720..86744 ($92B0), type 3
  87321..87327 ($9509), type 18 87408..87420 ($9560), type 4 87645..87655 ($964D),
  type 5 87799..87817 ($96E7), type 6 87957..87975 ($9785), type 7 88115..88133 ($9823),
  type 15 88215..88233 ($9887), type 8 88233..88251 ($9899), type 9 88367..88385 ($991F),
  type 10 88466..88476 ($9982), types 11-14 88551..88569 ($99D7). (Types 0/1/16/17/19/20
  were noted earlier in the file.)
- Motion templates (19 bytes, Cave_ApplyMotionTemplate format): 87626..87645 ($963A,
  Cave_BossShotTemplate, read via immediates); unreferenced ones at 87780..87799 ($96D4)
  and 88096..88115 ($9810).
- Unreferenced code inside Unknown blocks (no caller found): 86326 (RTS), 87009..87022
  ($93D1 copy camera X vel to slot 2 X accel), 87756..87780 ($96BC random X / Y=0 helper),
  88325..88339 ($98F5 timer -> state 1), 88593 (RTS), 88747..88784 ($9A9B vertical twin of
  Cave_TurnTowardPlayer); bank 11: 91301..91312 ($A495 clear rowBuffer), 91284..91301
  ($A484 debug: spawnGroup hex in scoreDigits+6/+5), 91505..91517 ($A561 alt sprite-0
  setup, entry $A56D at 91517..91521), 91644..91675 ($A5EC row twin of
  Cave_DrawScrollColumn, $A601 clear attrShadow). Note 91664..91698 contains "Data;
  Observed" chunks over this code and the HUD list; which code reads $A600-$A60B as data
  is unknown (worth a bounded trace check).
- 88528..88536 ($99C0): exact copy of Cave_SlotRespawnDelays, unreferenced.
- 88460..88466: Cave_WalkerFrames third word $B106 is unreachable by the index.
- Music: Cave_LocalStreamTable 89059..89073 ($9BD3, 7 words); streams 89074..91269
  ($9BE2-$A474, crossing into bank 11) could be classified as music streams (lead L001
  format). Only entries 1-3 are read; entry 0 -> lone $FF; entries 4-6 ($A178/$A284/$A390)
  unread in this pair. Square 1 and triangle play the same stream ($9BE2).
- 91269..91277 ($A475) [$A47D, $204A, 0, 0] + ASCII "battle",0 at 91277..91284: probably a
  leftover text record; unreferenced.
- Bank 11 data layout (all classified Unknown/Data-chunked): HUD placement 91676..91698,
  exit table 91701..91833 (33 x 4), placement list pointers 91833..91919 (43 words),
  placement lists 91919..92469 (list at $A8D9, 92393..92425, is not referenced),
  block defs 92469..92525 (14 x 4), colour sets 92526..92541 ($A95E-$A96C),
  sprite layouts 92753..94784 (49 chained records), block tile maps 94784..95340 (13 maps;
  the last, $B459 at 95337..95340, unreferenced), Cave_BgChrTiles 95340..96269
  (58 tiles), $FF fill 96269..98288.

## Unresolved meanings / quirks
- cavePushDelay starts at 0 (page-2 clear) and is only decremented, so the 8-unit push in
  Cave_PushBossHit needs 256 hits; probably effectively dead.
- Push boss state 5 (Cave_PushBossAttackA) and state 7 are never set by any code found.
- Cave_CheckPlayerStrikesBoss reads Cave_PlayerPoseHitPoints for pose 5 past the table
  (bytes $CD,$89 of the type 2 handler list).
- Cave_BossShotWait: the random X offset from Cave_ObjStartFall is overwritten by
  Cave_PlaceAtBossMuzzle.
- Cave_AddRides: 99 + 1 gives 90 (tens capped, ones still wrap).
- Room exit rows 31/32 (prev/next 26/32 and 27/1) look odd; probably unreachable.
- "Data; Observed" chunks over code bytes at 91664..91675 (see above).
- Type names (faller, drop, carrier, bobber, diver, walker, dasher, pickup) are behavioural,
  not game meanings.

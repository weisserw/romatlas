# Car stage (banks 4/5) commentary notes — worker "car"

Status: bank04.asm / bank05.asm complete for this pass (build OK, check.py TOTAL 0).
Constants CAR_FADE_STEP/CAR_FADE_BLACK renamed CAR_FADING_INCREMENT/CAR_FADING_LEVEL_BLACK
(the suggested CAR_FADE_* names still trip check.py because "FADE" is hex).

## Redirect / classification questions (physical file offsets; CPU = phys - 32784 + $8000)
- 37065..37119 ($90B9-$90EE) is CODE inside the Unknown chunk 37033..37149: the goal-reached
  handler (type 16 state 4, reached only via the state list at $90A9). Sets keysCollected bit 1,
  SilenceSoundEffects, starts goal music (StartMusicChannel Y=$30/$34/$32 + DMC, tempo 8),
  carGoalTimer=$FF, modeStep=CAR_STEP_GOAL (the only writer of step 5). Should be classified code.
- Per-type state-handler lists sit inside Unknown chunks (all bounded by the 17-word
  Car_TypeStateLists at 34658..34692): $8372 (33666..33672), $8825 (34869..34883), $8B93
  (35747..35761), $91DB (37355..37361), $8DFB (36363..36375), $8DBA (36298..36314), $8C71
  (35969..35985), $8D4C (36188..36200, 6 entries only), $8E3E (36430..36446), $8FA0
  (36784..36800), $8E9D (36525..36541), $8F56 (36710..36726), $8D0F (36127..36143), $8FB4
  (36804..36820), $902D (36925..36941), $90A9 (37049..37065). Could be classified as word tables.
- Unreferenced code fragments inside Unknown chunks (decode cleanly, no caller found):
  33078..33090 (restore palette from backup), 33656..33666 (stale AlignToScroll tail),
  33724..33743 (old RunObjectSlots loop), 33778..33796 and 33882..33997 (old 1-byte-per-slot
  spawn scheme using $8774/$877C/$8784), 34080..34131, 34592..34650 (old type-0 handlers + list),
  34970..34980, 35614..35654 (+ its tables to 35670), 36405..36430, 36504..36525,
  36661..36694 (start music stream 0), 37137..37149 + stale 9-word list 37119..37137 ($90EF), 40504..40511,
  40540..40568, 40761..40773 (alt sprite-0 setup), 40803..40836.
- 1-byte Unknown chunks 34553, 34579, 34590, 36183, 36386, 36403, 36803, 36871, 36900, 36977,
  37220, 37285 are all stray $60 (RTS) bytes between code fragments.
- 32793..32796 ($8009) decodes as a 4th entry stub JMP $800C; no reference.
- Static code with no caller: Car_MissFrameOrRestart ($81B7), Car_SpawnAllSlots ($8284),
  Car_StateInitOnly ($9117), Car_DrawScrollRow ($9FB4), Car_ClearAttrShadow ($9FC9),
  Car_Entry0/Entry2. Rival handlers ($8BA1..$8C4B) and Car_PlaceAtGroupStart are only reachable
  if a spawn record used type 2; none does (checked all 25 spawn tables $9948-$9B9F).
- Bank 5: 41162..42438 = sprite layouts $A0BA-$A5B5 (chain of [count, 2 unused,
  count x 4] records verified end to end); 42438..42914 = block maps [h, w, tiles] for
  blocks 0-7 ($A5B6-$A791); could be typed as data. 45767..49136 is $FF fill.
- 37653..38877: Car_MusicStreamPtrs + three music streams (3-byte events, $FE loop) that end
  exactly at $97CC; the Data/Unknown split inside is arbitrary.

## Quirks documented in place
- Car_SetRivalHeadingSprite reads sprite "pointers" from the code bytes of
  Car_SetRivalHeadingVel ($8C27) - harmless only because the rival is never spawned.
- Type 7 list has 6 entries; CAR_STATE_OFFSCREEN (6) would jump through code bytes ($16AE).
- Car_RivalBumpTimes has 6 entries (slots 0-5); Car_GroupStartX/Y hold group 0 only.
- Car_UpdateMissSequence and Car_CheckPowerOut contain `lda #$00 / cmp #$02` dead tests
  (probably disabled cheat/difficulty switches).
- Car_CheckOverlap uses the hit size of the object with the smaller coordinate.
- Spawn records are [type, Y/4, X/4] in this stage's code (ram.inc says [type, x/4, y/4]
  for spawnTablePtr; worth reconciling with the fixed-bank SpawnObjectFromTable).

## Unresolved meanings
- Object type names (bumper, pickup, hazard, barrier, gate, bonus, goal) are inferred from
  handlers only; types 4, 5, 7 left generic.
- Pointer immediates into unlabelled data ($8392, $8438, $927F, $9FED, $A00E, $9FD4, $A36B,
  $A37E) kept numeric with comments: targets sit inside .incbin chunks without labels.
- carStageFlag5 (stageVar5) still has no reader in banks 4/5.
- nmiFlags bits 4/5 ($10/$20) have no shared NMI_* name.

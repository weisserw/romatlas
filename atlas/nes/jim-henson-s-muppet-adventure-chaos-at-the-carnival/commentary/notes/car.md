# Car stage (banks 4/5) commentary notes

Status (round 2, map pass-002): bank04.asm / bank05.asm fully named and commented; build
OK byte-identical, check.py 0. Physical offsets below are file offsets (CPU = phys - 32784 + $8000).

Resolved by pass-002 / redirect r1-a (round-1 questions removed): goal handler
37065..37124 (Car_StateGoalReached + Car_StartGoalMusic), the 16 per-type state lists
(now labelled Car_*States), unreferenced fragments (now Car_Old*/Car_Stale* labels), stray
RTS bytes, entry stub Car_Entry3, the stale list Car_StaleStateList at 37124..37142,
the complete 12-record alternate placement list Car_AltPlayfieldPlacement at $9DEA,
bank 5 sprite layouts / block maps, music streams (Car_Music*Stream).

## Open structural questions (redirect)
- High spawn pointer table extent (Car_SpawnTablePtrsHigh, 26 words) rests on the
  CAR_LAST_PAGE ($99) domain argument; 39195..39256 ($990B-$9947) and 39133..39143
  ($98CD) stay generic. Bounded check: drive/edit spawnGroup to $99 and confirm the
  camera stops (no read of $990B+).
- Layout records $A45A and $A5AF (bank 5) have no known reference.

## Quirks documented in place
- Car_SetRivalHeadingSprite reads sprite "pointers" from the code bytes of
  Car_SetRivalHeadingVel ($8C27) - harmless only because the rival is never spawned.
- Type 7 list has 6 entries; CAR_STATE_OFFSCREEN (6) would jump through code bytes.
- Car_RivalBumpTimes has 6 entries (slots 0-5); Car_GroupStartX/Y hold group 0 only.
- Car_UpdateMissSequence and Car_CheckPowerOut contain `lda #$00 / cmp #$02` dead tests
  (probably disabled cheat/difficulty switches).
- Car_CheckOverlap uses the hit size of the object with the smaller coordinate.
- Spawn records are [type, Y/4, X/4] in this stage's code (ram.inc says [type, x/4, y/4]
  for spawnTablePtr; worth reconciling with the fixed-bank SpawnObjectFromTable).
- Unreferenced code fragment at $888A sits inside Car_PlayerStateOutOfPower's local
  scope, so it carries only a cheap-local label (@unusedRefillPower).

## Unresolved meanings (tentative)
- Object type names (bumper, pickup, hazard, barrier, gate, bonus, goal) are inferred from
  handlers only; types 4, 5, 7 left generic (Car_Type4States etc.).
- Car_StaleStateList is probably an older goal-type list (same shape as Car_GoalStates).
- Car_OldGroupRemap (8 bytes, read by unreferenced Car_OldRemapGroup) role unknown.
- Pointer immediates into the middle of the layout chain ($A36B, $A37E) kept numeric
  with comments.
- carUnreadStartFlag (stageVar5) still has no reader in banks 4/5.
- nmiFlags bits 4/5 ($10/$20) have no shared NMI_* name and no reader (redirect r2-a).
- Goal music uses MusicStreamTable ids 24/26/25 (short $FF-terminated jingles), the same
  calls as River_StartKeyJingle.

# Redirect r02-a gameplay experiments (final boss, last boss, ending)

Driver: tools/common.py + tools/run.py (segments), tools/walk.py, tools/goto.py,
tools/a2.py..a5.py (python3 run.py serve via tools/emu.py; <=300-frame step calls,
max_operations 50,000,000). Inputs use the NES `buttons` array (TK-001). All patches are
emulator.memory.write to CPU RAM; ROM untouched. Effective banks during every run below:
prg_banks [28, 29, 30, 31] (pair $0E + fixed) at the sampled frames. Snapshots and frames
are in scratch/ (disposable except the ones listed under "kept").

## Corrected premise of r01-a E5/E6 (decisive)
r01-a scratch/froom_end.bin (final room, entry $A8, area $83) has PauseFlag $017C = 1.
HandlePauseButton (28:$82EF) toggles PauseFlag on Start; nothing else in that room sets it.
It is the ordinary user pause and not an event gate. In r01-a E6, A presses and walking
were sent while the game was paused, so nothing could happen. UpdateEnemies (24:$8060)
returns early while PauseFlag != 0, and it is the only caller of AreaA8ExitCheck.

## Static contract: final-room boss start (entry $A8)
- AreaA8ExitCheck (24:$817B, called from UpdateEnemies when GameState 1, ScreenSeqState 0,
  PauseFlag 0, ExitFreeze bit 0 clear): when $0159 = 0 and AreaEntryId = $A8, a player
  with Obj_WorldXHi = 6 and Obj_WorldX >= $3A (PlayerPastA8Gate) sets ActivePlayersBits
  $E5 and BossPhase = 1. PushPlayerThroughGate covers the two-player case.
- RunBossForStage (22:$8003): StageNumber 7 + AreaEntryId $A8 -> FinalBossUpdate
  (22:$9AA8): phase 1 -> FinalBossInit (BossPhase 3, HP BossVars+1 = ScaleBossHp($48)),
  then FinalBossPlace puts slot $40 at page 6 X $80 Y $50, and the phase becomes 5.
- Defeat (FinalBossDamage 22:$9B01): BossPhase $F0, $0159 = 1, $015C = 1.
  Stage8EntryEvents (28:$9805) consumes $015C: in Var82 != $14 it spawns event actor
  $19 at ($80,$60) and draws the stage-8 marker (a key; CheckPickupMarker 28:$9C00).

## Static contract: last boss (Boss8) and ending
- Area kind 7 (AreaMusicOrKind low nibble, area table pair $0C $8030 -> $BCE7): areas
  $2D, $3C, $51, $88 (+$E0). For StageNumber 7 AreaEnterKind7 (17:$B855) selects event
  script $0A, or $0B when SeqTimer ($0157) bit 4 is set. It does not reset the page or
  start the script itself. CheckStageEventAreas (17:$B7CB) starts it because $88 is in the
  first StageEventAreas list (17:$B821).
- Stage-8 event scripts (pair 8, script table $A9EB = word 20 of the $8000 table; selected
  via ObjectPairTable 31:$ECB5 entry 7): script $0A = ChainScript($07) + $DE; script $0B =
  ChainScript($0D) + $DE. EvtCmd_DE_Set06AC (28) sets BossPhase 1 -> Boss8Update (22:$98D4).
- First visit ($0A): dialogue ("ARE YOU THE SHERIFFS I HEARD ... FLESH!"). The script then
  drops the player through a pitfall to area $B5, and from there to area $86 (Var82 $14,
  entry $BC). Second visit with SeqTimer bit 4 ($0B): "DARN! YOU TURNED OFF THE PITFALL"
  and the fight starts. Static candidate writer of SeqTimer = $10: EvtCmd_F9 bytes at
  pair-8 $AA6E inside event script 9. Not yet tied to its natural trigger (the locked-door
  entry $B9 / Kind8 path is a candidate).
- Boss8 defeat: Boss8Damage -> StartBossDefeat (BossPhase $FE) -> CheckBossReset ($FF) ->
  RunBossForStage -> BossFightCleared (23:$A746). With StageNumber 7 it sets AreaEntryMode 1,
  GameState 5 and AreaEntryId $FE. Entry $FE gives area $41. EntrySpecialSetup_EntryFE
  sets script 3 with object-data index 0, and the ending scene follows (area $AC, entry $FC).
- Natural route to $88: entry $BA (Var82 $12, area $88). The exit record with flags $3A
  and cells $30/$30 is in the Var82 $10/$11 exit lists. Entry $BB (Var82 8) and $D4 also
  map to area $88.
- Doors: exit records per page (StageEntryTablePtr $9D -> Var82*4+2 -> per-page lists).
  Flag bit 7 = locked, needs a key. ItemCount ($06A2) is consumed by JV_TakeItemLevel,
  and a refused locked door plays sound $26.
  Doors open when the player stands on the door cell and presses Up (observed: corridor
  page 3 cells $29/$2A -> entry $AA).

## Experiments (A = artificial patch; N = no patch after the stated start)
| id | start | patch / input | result |
|---|---|---|---|
| A2 | r01 froom_end.bin | N: Start 4f (unpause), Right ~840f | BossPhase 0->5 naturally at P1 page 6 X $3A; final boss placed, HP $48 (a2_after.png); snapshot a2_end.bin |
| A3 | a2_end | N: 1200f tapping B toward boss | no damage (BossVulnerableToShots needs MoveScript < 4; never aligned); player survived |
| A4 | a2_end | A: $0700=1, $0479=$F0 | FinalBossDamage path: BossPhase $F0, $0159=1, $015C consumed; key item spawned (a4_39.png) |
| A5 | a4_end | N: steer P1 to page 6 X $80 Y $60 | key picked up (HUD key icon, a5_29.png) |
| A6 | a5_end | N: Up 120f | locked door "3" opened -> entry $A9, area $8E (Var82 9) corridor (a6_3.png) |
| W1-W3 | a6_end | A: health $0698=8 refill each 20f; walk | corridor pages 0-5 with enemies; no exit while walking (exits need standing + Up) |
| G2 | g1_end (page 3 X $96 Y $30) | N: Up/left taps | door -> entry $AA, area $8D (Var82 $0A) |
| WB | w1_end | A: $E6=$3A $E9=$BA $E5=1 $81=4 (door-transition contract) | area $88, script $0A dialogue, Boss8 placed (BossPhase 4) (wb_m.png); A presses -> pitfall -> area $B5 -> area $86 Var82 $14 entry $BC (wc_m.png) |
| WD | w1_end | A: as WB + SeqTimer $0157=$10 | "DARN! YOU TURNED OFF THE PITFALL", Boss8 fight (shots) (wd_m.png) |
| WE | wd_end | A: $06FE=1, $0479=$F0, $0491=1 | BossPhase $FE -> GameState 5 Seq $40 -> entry $FE area $41 -> entry $FC area $AC: ending scene + credits ("GRAPHICS BY ...", "PROGRAMMERS ...") -> "the END / PRESENTED BY ROMSTAR" |
| B8 | w1_end (wrong room) | A: BossPhase=1, then defeat patch | same ending chain (b8b_montage.png); credits finish on a static "the END" screen at ~2100f and remain to 9000f (cr_m.png); no return to title seen |
| RB2 | r01 st2_town.bin | A: $E6=0 $E9=$3D $E5=1 $81=4 | hung in GameState 4, black screen (entry-point id/transition context wrong); real stage-2 boss room not reached |

Kept: scratch/a2_end.bin (final boss active, natural start from unpaused r01 room),
scratch/w1_end.bin (stage-8 corridor, start point for door warps),
scratch/wd_end.bin (Boss8 fight, second visit). Frames listed above.

## Coverage replay (tools/covrun2.py; trace aggregates, capacity 0) and Q4
The runs were R1 (natural final-room start), R2 (fight), R3/R3b (defeat, key, door), R4
(corridor door), R5 (Boss8 first visit), R6 (second visit, defeat, ending 1500f) and
R7 (time-up). Together they executed 13458 unique ROM offsets, 8849 of them new compared
with r01-a. None of these offsets is outside a Code region. Nothing executed in the
confidence-0.6 stubs (30:$CB82, 17:$B3A8, 17:$B9BD). 219 Static-provenance code regions
now have observed (artificial-scenario) execution (scratch/cov2.json).
Q4 (R7): from w1_end, StageTimerDigits $06A8-$06AB = 0,0,0,1. CheckStageTimeUp $F17C
and $8075 in bank 28 each executed once. The title screen appeared within 400 frames
(scratch/cov_R7.png), which confirms time-up -> JT_GameOver (artificial timer value).
Note: the a5_end/g1_end snapshots used by R3/R4 were removed in cleanup. Recreate them
from a2_end.bin with the A4/A5 and goto.py recipes above.

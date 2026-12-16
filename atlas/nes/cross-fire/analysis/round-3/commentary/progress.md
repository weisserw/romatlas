# Commentary progress

## Round 3 (2026-11-30) - checkpoint pass-003
Status: complete for current-source readability (editorial audit not run; reserved for final acceptance).

Baseline: maps/current.json == maps/pass-003.json == analysis/state.json (sha256 236e9f85...9fba) differed
from the round-2 frozen baseline (pass-002, 2c4a12c2...7de6). The change is provenance only (74 code
regions Static->Observed; no kind/boundary change), but the frozen baseline differs, so the entire round-2
commentary directory was moved intact to analysis/round-2/commentary/ (9.7 MB) and `commentary.py prepare`
produced a fresh baseline (1349-entry scaffold, identical offsets/lengths/kinds to round 2).

Carry-over: tools/ and annotations/ copied from round 2; the first rebuild differed from the round-2 source
only in the regenerated provenance header lines (Static -> Observed). review.py now carries credit from
analysis/round-2/commentary/review.json by identical (offset, length, kind) and marks entries whose own
annotation records changed against the round-2 overlay as review_round 3 (103 entries; 1187 keep round 1,
59 keep round 2). 1349/1349 reviewed, 855 units.

### Changed (L-RD2-002 and new redirect/disassembly findings)
- Boss life cycle (concrete defect in rounds 1-2, all seven bosses): DispatchByObjType indexes by
  Obj_Type-1, so the init's Obj_Type 2 runs table entry 1 first. The "wreck"/"sink" states are the battle
  start; "controller script" is the defeat explosion script set by the part-destroyed routine. Renamed:
  BossState_Controller* -> BossState_Defeat*, BossState_Wreck* -> BossState_DrawBody*, BossState_Wreck_Sink
  -> BossState_StartBattle, BossState_Sink* -> BossState_Battle*, BossWreckData -> BossBattleData,
  BossSinkTiles -> BossAnimTiles, *_MuzzleFlash -> *_PartDeathFlash (destroyed gun parts, Obj_Type $11);
  per boss: BossX_Controller -> BossX_Defeat, *_Wreck -> *_WaitArena or *_DrawBody, *_WreckSound/_WreckEnd
  -> *_StartBattle, *_Sink -> *_Battle, BossF_State3/4 -> BossF_EndBattle/BossF_DrawBody, BossG_State3 ->
  BossG_DrawBody, BossB_PartA/B/C -> BossB_Enter/Patrol/Chase (controller states, not parts),
  BossC_SinkCheck -> BossC_ScrollBody; new labels BossB_StartBattle, BossB/C/F_Return. All state tables
  document index -> Obj_Type -> state. The template comments in zy_boss_comments.txt were rewritten
  (several sat on the wrong routine, e.g. "State 15 gun part" on BossPartDestroyed_Gun, "boss template
  helper" on EnemyShot_Return).
- Boss spawn/defeat contract: ScanNewColumn target = map column + 16 exactly, pointer advanced before the row
  test (row window [map row, + column length)), sorted-list skip/stop rules; boss A row test on layer 1
  ($78 = $0A in the redirect test); F/G wait for Layer0_MapCol >= $100 (FixedScreenMode 5/6); boss G body
  (kind $28, 130 HP) killed through the slot<21 path, BossPartsAlive not updated.
- Round-end exit: ProgressFlags+0 set to 1 by every boss battle end except boss C; AtRightScreenEdge gate and
  GameLoop_CheckExit documented.
- Round index 3 brake trigger at $94A0 and AutoScroll_Decelerate ($95AF -> EnterFadeToArea, boss E).
- Sound: any byte $C0-$FF is a command (low nibble); data uses $F0-$FA/$FF; $xB-$xE unused;
  SndCmd_Halt RTS leaves SoundUpdate, channel parked until the note timer wraps (256 frames).
- GameFlags bit0 = survive a hurt landing at energy 0 (PlayerState_Hurt/_NoEnergy, CheckPlayerOutOfEnergy,
  title cheat note, round-select dead code note, RAM comment).
- Phase-1 map notes still calling the bank 9/10 scripts "wreck object script" are annotated in place.

### Verification
commentary.py verify: byte_identical=true, source sha256 a41de548308831ff61818d93abc94b75d2d9ffae0bf4b7dd84f7907062b792d9 (commentary/verification.json).
Reading copy refreshed: commentary/reading-after.asm.

### Remaining / deferred
No current-source readability backlog. Only unknown byte: bank 2 $8E6E (explained, L-R2-001).

## Round 2 (2026-11-30) - checkpoint pass-002
Status: complete for current-source readability (editorial audit not run; reserved for final acceptance).

Baseline: maps/current.json == maps/pass-002.json == analysis/state.json (sha256 2c4a12c2...7de6) differed
from the round-1 frozen baseline (005fd5d4...571c), so the entire round-1 commentary directory was moved
intact to analysis/round-1/commentary/ and `commentary.py prepare` produced a fresh baseline
(before/, reading-before.asm, 1349-entry review scaffold).

Carry-over method: tools/ and annotations/ copied from round 1. The overlay (tools/annot.py) is keyed by
physical bank + CPU address, so names/comments carry by physical range; annotation build warnings
listed every record that no longer matched an item start (4 labels, 5 comments, all at the
pass-002 boundary corrections) and those were rewritten. review.json is refilled by tools/review.py,
which now carries review credit only for entries whose (offset, length, kind) is identical to a
reviewed round-1 entry (review_round=1: 1275 entries) and marks the others round 2 (74 entries).

Rebuild sequence (unchanged):
  python3 commentary/tools/annot.py farmap; python3 commentary/tools/annot.py build
  python3 commentary/tools/review.py
  python3 /root/romatlas/scripts/commentary.py verify <ws>; ... read <ws>

### Newly written (former unknown ranges and corrected boundaries)
Bank 0: PlayerStateReturnAddr, PaletteFlashTables (layout), FallAnimByWeapon, JumpAnimByWeapon,
CheckPlayerOutOfEnergy, StepBlinkSequence + BlinkDurationTable, ItemAnimByRound, ShotHandler_Impact
(type 3), ShotImpact_ByKind, EnemyHandlerReturnLow. Bank 1: AimedThrowTable, EnemyAiScriptTables
(layout), WallTrapScript. Bank 2: RoundSelectScreen_SelectCheat (dead code), SpawnReturnAddr,
SoundCommandTable, SndCmd_Halt, stream bytes $9EE6, unknown-byte note $8E6E. Bank 5: PalEditCursorPos,
PaletteEditor_ShowValues. Bank 6: FlightPaletteCycleTables (layout), screen bytes $9117. Bank 7: screen bytes
$ADD2/$AF02, DemoInputRecorder (+ RAM DemoRecordPtr $073F). Bank 9: Bank9Data extent, BossA_Init (renamed
from BossInit), BossA_FlashSprites, BossA_ExplosionDelays, wreck script $BA17-$BA71 explained.
Bank 10: EnemyShotHandlers (8 entries), EnemyShot_Bullet moved to $8A80 (type 7), EnemyShot_Waypoint (type 4),
EnemyShotImpactAnim, BossB_Init at $8C2B, BossB/C flash sprite tables, BossB_Data_8EF6 (colours + wreck
script), BossB_PartAScript, BossC_MoveScript, BossC_PartList, BossD_Init, explosion-delay tables.
Bank 11: BossE/F/G flash sprite tables, BossF_Init, BossG_Init, part-mask leftovers, tile rows $A907,
explosion-delay tables. Bank 12: path data notes. Bank 14: BcdSubtract, TogglePauseOnStart, dead JMP/Start
check notes. Bank 15: PrimeRowBuildAtOrigin, ScheduleRowBuildDownOnce, ScheduleRowUpdate_DownBody,
RetreatColumnRing, round table $F0F3 note, Far_PaletteEditor, symbolic far targets at $FAF7/$FE01.

### Revised carried material (concrete defects / changed evidence)
- ObjCmd_* command codes corrected ($80 Delay ... $90 Move, $92 SetX, $93 SetY; round 1 had SetX/SetY as
  $80/$81). ObjScriptCommandTable indexing documented.
- EnemyInit_Kind16 renamed EnemyInit_Kind00 (KindInitTable entry 0); all bank-1 initialisers list their kinds.
- Far boss stubs: KindInitTable kinds documented; Far_BossInit/Far_BossHandler renamed Far_BossA_Init/_Handler.
- BossC_PartKind re-described (spawns parts from BossC_PartList; not "gun behaviour").
- PaletteEditor, SpawnBossParts, BossC_Init, KindInitTable, bank-11 banner (boss rounds) updated.

### Verification
commentary.py verify: byte_identical=true, source sha256 f30c3b4a5c3ec77087138af616571857ecfe9bc829ac2c70245d2451bf9cb092 (commentary/verification.json).
Reading copy refreshed: commentary/reading-after.asm.

### Remaining / deferred
No current-source readability backlog. Only unknown byte: bank 2 $8E6E (explained, L-R2-001).

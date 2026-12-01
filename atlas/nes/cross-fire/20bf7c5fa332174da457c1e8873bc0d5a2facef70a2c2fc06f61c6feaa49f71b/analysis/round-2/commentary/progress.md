# Commentary progress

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

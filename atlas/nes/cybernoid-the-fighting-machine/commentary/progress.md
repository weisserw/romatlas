# Commentary progress

Round-1 progress (pass-001 baseline) is preserved at analysis/round-1/commentary/progress.md together
with the whole round-1 commentary tree (analysis/round-1/commentary/).

## Round 2 (pass-002 baseline) - COMPLETE for current-source readability

Map changed (pass-001 4add4452... -> pass-002 7f2a4df6...), so round-1 commentary was moved intact to
analysis/round-1/commentary/ and `commentary.py prepare` built a fresh frozen baseline (before/,
baseline.json, phase1-state.json, 500-entry scaffold). The new before/game.asm differs from the old
one only in the five pass-002 regions, so the round-1 commented source was carried over and those
blocks rewritten by hand. Do not re-run analysis/scripts/round-01-commentary over source/.

Scope: all classified source, whole iNES file (header, PRG $8000-$FFFF, CHR image).

Changes:
- New code: PrintMusicLabel $F2A7, PrintSoundEffectsLabel $F2AD (constants TEXT_MUSIC/TEXT_SOUND_EFFECTS);
  OrphanRts_92E0, OrphanRts_9E88, OrphanRts_FC1E (replace the old Unknown .incbin notes).
- L006: RoomPlacementLists continuation note corrected ($D418-$D46C = body of list 32); stray ROM store
  now uses StrayRomStore_D418.
- L007: QuitToTitleRequest / MainLoop_QuitCheck notes (inert, observed artificially); RoomExitDir extent
  (74 entries, RoomNumber 75-77 read RoomObjPtrLo); shared level-end list $D658 with the open off-by-one.
- All 113 generic @skip/@loop/@next labels (plus 4 @loopNextIndex delay loops) renamed by scope
  (analysis/scripts/round-02-commentary/generic-labels.map, applied with labels.py). 0 generic remain.
- All 26 raw RAM operand uses (18 addresses) now use WriteOnly_XXXX symbols with a block note.
- 13 one-line comments added at mid-routine entry labels (MainLoop_UpdateSound, Nmi_SpriteDma,
  ShieldFlashCheck, HazardDrawObjects, PairsSetAttr, BonusEnd, ...).
- review.json: 495 records carried by physical range (source lines remapped by line alignment,
  analysis/scripts/round-02-commentary/carry_review.py), 5 new records; region $D418 and MainLoop_QuitCheck
  summaries refreshed. 500/500 reviewed, 599 units. editorial_audit pending (final acceptance only).

Verification: `commentary.py verify .` byte_identical true, source game.asm sha256
d0b2d2bfdcf8922315a9965b52e8a6775faaceef24fe9da96fcb953c8420b255. Reading copy refreshed.
Deferred: none for readability. Open semantic questions: see uncertainties.md (L002, L003, L006 $FFB7, L007).

## Round 3 (final acceptance, pass-002 baseline unchanged) - commentary edits applied

Map/state unchanged since round 2 (pass-002), so source/ was resumed as-is (no prepare).
Edits (analysis/scripts/round-03-commentary/edits.py, edits2.py; review remap update_review.py):
- C2 renames (all uses, labels and local labels): ShipDeathTimer -> LevelWarpTimer,
  ShipDestroyedFlag -> LevelTallyFlag, ShipDeathEnd -> LevelWarpArrived, ShipDeathRespawnPos ->
  LevelWarpEnterEndRoom, ShipRespawn -> StartNextLevel, ShipDeath_ContinueMove -> LevelWarp_ContinueMove,
  SfxDeathNoise -> SfxWarpNoise, RespawnIndex -> LevelIndex, RespawnX/Y -> NextLevelStartX/Y,
  @shipDying -> @levelWarpActive, @checkRespawnTime -> @checkWarpStage, @setExplosionTiles -> @setWarpShipTiles.
  Headers rewritten: UpdateShipMovement, LevelWarpArrived (A gated by LevelEndRoomFlag),
  LevelWarpEnterEndRoom (+ frame-parity double flip), StartNextLevel, MainLoop_PostLogic, BankCargo,
  UpdateTimer (tally), FlashWarningColour, UpdateMaceSparkles, SfxWarpNoise, Nmi_SpriteFinish,
  MainLoop_SpecialWeapon, MainLoop_Fire, InitRoom; RAM symbol comments for $19, $06AB, $06AC, $0735.
- C1: entry N-1 = visible room N stated at DrawRoomStep, RoomPtrLo, RoomObjPtrLo, InitRoom, RoomExitDir and
  the $D418 region note (stale "off-by-one not resolved (L007)" removed); room 16 exit = left.
- C3: TriggerLevelEnd names block 52 (teleporter, tiles $D0-$D3, rooms 15/39/74); block 67 text noted.
- C4: LevelEndQuadOffset only index 0 effective. C5: TilePaletteBits split into 256 entries + new label
  Block70Header ($C6DC, 2 bytes; review unit added). C6: block-format overwrite/contiguity note.
  C7: room-1 layout note at StartNewGame/DrawRoomStep.
review.json: 70 scaffold entries' records refreshed (names/summaries), source lines remapped; 1 unit added.

# Round 3 final acceptance - commentary phase handoff

**Status: COMPLETE.** Pre-check clean, C1-C7 applied, `commentary.py audit` passed (fresh
byte-identical rebuild, reading copy refreshed, editorial_audit reviewed). Classification unchanged.

## Input
- Checkpoint pass-002, unchanged: analysis/state.json = maps/current.json sha256 7f2a4df6...
  (re-checked after this session); input/game.nes sha256 5e80795c... unchanged. ROM classification
  100.00% (65552/65552, 0 unknown) - a separate gate, not re-asserted by the audit.
- No re-prepare: commentary/source resumed as left by round 2.

## 1. Pre-check (executed PCs vs map): no conflict
- analysis/redirect/r02-a01-followup/ (README.md, pcheck.py, precheck-result.json).
- Replayed S01 title, S02 difficulty, S03 game start, S05 weapons, S04 room 1->2, and S15 level-3
  teleporter (RAM warp) -> rooms 75/76 -> A -> ending (S07). Traced windows used Instruction tracing
  with capacity 0. The scratch server and state copy have been deleted.
- 4132 distinct executed PRG opcode addresses. 0 land in Data/Image/Padding regions and 0 land
  mid-instruction.
- No new lead, so the status is not BLOCKED-FOR-DISASSEMBLY.

## 2. Commentary edits (commentary/source/game.asm)
Scripts: analysis/scripts/round-03-commentary/edits.py, edits2.py and update_review.py.
- **C2:** renames, applied consistently to every use:
  - ShipDeathTimer → LevelWarpTimer
  - ShipDestroyedFlag → LevelTallyFlag
  - ShipDeathEnd → LevelWarpArrived
  - ShipDeathRespawnPos → LevelWarpEnterEndRoom
  - ShipRespawn → StartNextLevel
  - ShipDeath_ContinueMove → LevelWarp_ContinueMove
  - SfxDeathNoise → SfxWarpNoise
  - RespawnIndex → LevelIndex
  - RespawnX/Y → NextLevelStartX/Y
  - local labels @levelWarpActive, @checkWarpStage and @setWarpShipTiles
- **Headers rewritten:** UpdateShipMovement, LevelWarpArrived (A is gated by LevelEndRoomFlag),
  LevelWarpEnterEndRoom (with the frame-parity double-flip note), StartNextLevel, MainLoop_PostLogic,
  BankCargo, UpdateTimer (tally), MainLoop_Fire/SpecialWeapon, FlashWarningColour, UpdateMaceSparkles,
  SfxWarpNoise, Nmi_SpriteFinish and InitRoom. Also the RAM comments for $19, $06AB, $06AC and $0735.
- **C1:** the rule that visible room N uses entry N-1 is now stated at DrawRoomStep, RoomPtrLo,
  RoomObjPtrLo, InitRoom, RoomExitDir and the $D418 note. The stale "off-by-one unresolved (L007)" text
  was removed, and room 16 is recorded as exiting left.
- **C3:** TriggerLevelEnd now describes the teleporter (block 52, tiles $D0-$D3, rooms 15/39/74).
- **C4:** LevelEndQuadOffset documents that only index 0 is effective.
- **C5:** TilePaletteBits now covers 256 entries, and a new label Block70Header marks $C6DC.
- **C6:** the block-format note covers overwrites, contiguity, block 67's text and the unplaced ids.
- **C7:** the room-1 layout note was added at StartNewGame.
- **commentary/review.json:** the records of 70 scaffold entries were refreshed (names and summaries).
  Source lines were remapped by alignment, and 1 unit (Block70Header) was added. Totals: 500 regions,
  600 units, all reviewed.
- **Other files updated:** commentary/uncertainties.md (the L007 entry is now resolved, plus new
  block-data and L008 notes) and commentary/progress.md.

## 3. Verification and audit
- `commentary.py verify`: byte_identical true. game.asm sha256 adb63d51326490a6...
- `commentary.py audit`: ok. Results are 500 reviewed regions, 600 reviewed units, editorial_audit
  true and byte_identical true. Outputs are commentary/audit.json and a refreshed
  commentary/reading-after.asm.
- The editorial review is recorded in commentary/editorial-audit.md and in review.json
  `editorial_audit` (status reviewed, with notes and findings).

## Residual uncertainty
- All level-end runtime evidence comes from RAM-warped states.
- The 40->41 transition was not replayed.
- Block gaps/overlaps and the BlockRedrawId domain remain open (L002).
- Also still open: the orphan rts stubs (conf 0.6), $FFB7-$FFBA, the music stream format (L003) and
  the roles of write-only RAM.
- L008 (map provenance refresh) remains deferred and optional; it is outside commentary.
- The audit cannot judge prose quality.

## Toolkit
TK-004 has been added to analysis/toolkit-issues.md. It is a documentation mismatch about the
emulator.step max_operations limit; a workaround is in use. No toolkit edits were made.

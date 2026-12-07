# Round 2 commentary handoff - COMPLETE (current-source readability)

- Checkpoint: pass-003 (maps/current.json == maps/pass-003.json, map sha256 b9306eca...).
  Classification unchanged: 262159/262160 bytes classified; $C7D0 (file 0x1C7E0) unknown.
- Rebase: prior commentary preserved in full at analysis/round-1/commentary/ (identical extra
  copy scratch/r2-commentary-preprepare/); `commentary.py prepare` produced a fresh byte-identical
  baseline from pass-003; annotation database + progress/uncertainties carried over.  Round-1
  review credit carried by physical range (layout byte-identical; all 796 units still valid).
- Build: commentary/annotation/run.sh regenerates source/game.asm from before/ + database
  (names.py -> names_fixed/banks/body/r2), checks duplicate symbols, refreshes review.json, verifies.
  game.asm is generated only - edit the database.
- Verification: commentary.py verify -> ok, byte_identical true, game.asm sha256
  e22c862c7928e35878b2005ca04ffc9b3aee5ecfe98121e957d69c11952e7147. Reading copy refreshed (commentary/reading-after.asm).
  input/game.nes unchanged; toolkit untouched.

## Covered this round
- New code: IrqHandler ($C2E4), UnusedLevelCellPointer ($EF32, L1-001: ScriptPtr =
  LevelScriptBase + TmpB*LevelSize + TmpA*LevelRowBytes + Tmp9*16 + Tmp8/2, no caller, sole
  LevelSize reader), SndNoiseSkipArgs/SndCmdSkip1 (bank 6, L1-004, unused), 27 unreachable jmp
  slivers + AltRoomUpdateDeadRts (L1-003; slivers stay inside their routine's local scope).
- Unknown $C7D0: boundary note (unreferenced $60; rts or padding).
- New/old data: bank-2 level data (level 0 = floor 4, level 7 = roof) with fragment notes;
  LvlN* block labels for all 8 levels (banks 0-2) and a layout note per level; corrected
  LevelHeaders note; text stream 23, SplitSprites, music stream parts, bank-7 fill.
- Backlog fixes in older material: notes for previously uncommented generic blocks (bank-3
  enemy route data with Lvl0..7Routes/RouteRects; OverlayScriptTable format + OverlayRecords;
  MusicStreamData/SfxStreamData; SfxHoldTimes; bank-tail fill; vector pad bytes), stale
  Far_Sub2_99CF reference, stale IRQ note, LevelWidth/LevelHeight descriptions.
- R1-010 / L1-008: LevelIndex floor mapping (file header + RAM), MainState values, PlayerHealth,
  EnemiesLeft, EventStage confirmations; uncertainties.md updated.
- review.json: 1056/1056 scaffold rows reviewed; 860 units (796 carried + 64 new: new routines,
  56 level blocks, route/overlay/stream data); editorial_audit pending.
- Scan: no address-only global labels (L/Sub/DataN_XXXX) remain; every data block carries a
  note or is covered by its section note.

## Unresolved (see commentary/uncertainties.md)
$C7D0 role; purpose of UnusedLevelCellPointer and the two unused sound handlers; bank-2
$8B70-$8B8F; inner tile-script/trigger-list formats; story-flag bit meanings; "fill" regions
inferred from bit patterns.

## Next
Redirect only if $C7D0 is to be pursued (needs a reference or observed fetch); otherwise final
cleanup/audit.  No toolkit issues added this round.

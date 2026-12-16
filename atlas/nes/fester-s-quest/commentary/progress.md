# Commentary progress

## Round 1 (2026-12-14) - baseline pass-002 - FINISHED
Prepared with scripts/commentary.py prepare (baseline byte-identical, 674 scaffold rows).

Method: commentary/source/game.asm is rendered by tools/cmt_apply.py from the frozen
commentary/before/game.asm plus note files commentary/notes/*.txt (labels, RAM/constant symbols,
header/block/end-of-line comments, .word tables, incbin splits at labelled tables). Bytes never
change; every render is checked with commentary.py verify. Edit the notes, not game.asm, then
re-render; tools/cmt_review.py refills review.json; tools/cmt_listing.py writes reading listings
with xrefs to commentary/work/. Notes carry by CPU address + bank, so they survive later rounds
(re-render against a new before/ and fix dangling-note warnings).

Scope: all classified source (22,732 code bytes, 10,327 instructions; all data, padding, CHR) and
all 45 unknown pieces (honest notes only). Note files: 00-core (shared kernel symbols), 01-ram
(231 RAM symbols, constants), 10-b3 (sound driver/music, banks 0-2, bank tails), 20-b7a/21-b7b
(fixed bank), 30-b4a/31-b4b (bank 4 bosses, title/menus/text), 40-b5 (building maze, hallway
view, scenes), 50-b6a/51-b6b (objects/enemies, boss view, title).

Result: 1,082 code labels (0 mechanical fallback labels), 200 routines (F), 1,076 data
structure labels (T), 0 numeric RAM operands (object slots render as Field+n*OBJ_SLOT_SIZE),
1 numeric ROM operand ($CE99,y into unknown piece $CE9A, lead L-009). review.json: 674/674 rows
reviewed, 1,276 units; editorial_audit left pending (final acceptance only).

Merge fixes: renamed HallwayModeFlag->BossViewFlag, HallwayIndex->BossIndex,
Var_04C8->LockOnState, ShotSlotOffset->ShotSlotIndex, Var_04D1->DelayedPaletteTimer; bank-6
copies of the per-boss tables renamed BossScrollYBaseB6/BossScrollXBaseB6/BossChrSetsB6;
duplicate Temp1C entry merged.

Verification: commentary.py verify -> byte_identical true (commentary/verification.json,
game.asm sha256 fc0d480c...ce6c). Reading copy refreshed: commentary/reading-after.asm.
Deferred: none for readability. Final editorial audit not run (reserved).

## Round 2 (2026-12-15) - baseline pass-003 - FINISHED
Map changed (pass-002 -> pass-003), so the whole round-1 commentary directory was preserved
unchanged at analysis/round-1/commentary/ (diff-checked) and commentary/ was prepared fresh with
scripts/commentary.py prepare (baseline byte-identical, 607 scaffold rows). Round-1 note files were
carried (they are keyed by bank + CPU address and pass-003 changed only previously unknown bytes),
re-rendered against the new before/ listing: 0 dangling notes, 0 duplicate labels, verify ok before
any edit. Only records touching the 44 newly classified pieces and their dependants were edited.

New code commented (all fallback labels named, 0 remaining):
- bank 4 $8631 Boss1UnusedPartAndDrop + $9272 Boss1UnusedSpawnDrop (unreferenced, L-001).
- bank 6 return continuations after GetMapMetatileAt (L-002): Obj09_Projectile tile check,
  Obj0A_TileSensing_Sense (solid-tile sequence), Obj0B_WallBouncer bounce/move, Obj0F move,
  Obj10_SpreadShot move/draw, MoveObjDir X half; new entries MoveObjDirNoClip1 ($9A11) and
  MoveObjDirNoClip2 ($9A20) (round 1 had guessed $9A13/$9A21).
- fixed $C00D ReadJoypadsOnce (L-004), $C0F1 DelayLoopY (L-005).
Data notes rewritten from "unknown" to their round-2 roles: 22 bank-3 stream/DMC-record pieces
(L-003); bank 4 frame/nametable tails (L-012); bank 6 boss images (HouseBoss1Tiles/HouseBoss4Tiles
labels, HouseBossTilePtrs rendered as .word) and title nametable (L-008); PlayerFramesGun now a
12-word .word table, Palette20/21, DmcSampleF800 (L-010); WhipSwingSounds (L-009, the former
numeric $CE99 operand now renders as WhipSwingSounds-1). New data labels Obj09Sprites,
Obj0ADirFrames, Obj0AStepFrames, Obj0BSprites (former "no known reader" block $A4AD).
Bank 5 $8244 keeps an honest unknown note (only unknown byte).

Defects fixed in previously reviewed material: directions 1,3,5,7 are straight (left/up/down/
right), not diagonal (DirStep*/AimAtPlayer layout): Obj0B_DiagonalBouncer -> Obj0B_WallBouncer and
the Obj0B/0C/0D/0F and BouncerProbe texts corrected. New constant SFX_BOUNCE ($2A).
Backlog consistency: notes/60-ptr-immediates.txt renders 45 more `lda #<Label/#>Label` pointer
pairs symbolically (frame tables, strings); 8 FFxx immediate pairs are not pointers and stay numeric.

Result: 1,113 code labels (0 fallback), 206 routines, 0 numeric RAM operands, 0 numeric ROM
operands; review.json 607/607 rows reviewed, 1,288 units (refilled by tools/cmt_review.py);
editorial_audit pending (final acceptance only).
Verification: commentary.py verify -> byte_identical true (game.asm sha256 7fff1395...0d2f).
Reading copy refreshed: commentary/reading-after.asm. Deferred: none for readability.

## Final acceptance (pass-004) (2026-12-15) - FINISHED, editorial audit passed
Map changed (pass-003 -> pass-004: only phys 0x14254 / bank 5 $8244, Unknown -> region 607 Data,
Manual provenance, label b5_ManualFallbackByte_8244, a user-directed manual fallback). The whole
round-2 commentary directory was preserved unchanged at analysis/round-2/commentary/ (diff -r
identical), the working copy moved to scratch/commentary-pass003-carry/, and commentary/ was
prepared fresh with scripts/commentary.py prepare (607 rows, baseline byte-identical). Carried
notes/, work/, progress.md and uncertainties.md; the carried render differed from round 2 only at
$8244 and verified byte-identical before edits. review.json differed only in row region-607.

Edits (details in commentary/editorial-audit.md):
- $8244: note/label/unit say generic data of unknown meaning, Data only by user-directed manual
  fallback (not evidence); would decode as RTS after the loop-closing JMP and may be an
  unreachable routine end; no reference (L-013).
- New notes file notes/70-final-audit.txt (symbolic immediates) and new constants in 01-ram.txt:
  SND_TITLE/INTRO/STREET/BOSS/NOOSE_SCENE/BUILDING, SFX_HEALTH_UP/MAZE_STEP/PAUSE/LOCK_ON/
  SPLITTER_HIT/PHASED_HIT/KEY_USED, PAL_TITLE_FLASH, PAL_LIT_SEWER, MODE_*, AREA_STREET,
  AREA_LIT_SEWER; existing constants applied to stale numeric aliases (SFX_ITEM_USED, ITEM_COUNT,
  SHOT_POWER_BURST, OBJ_SLOT_SIZE/OBJ_SLOTS_END, SHOT_SLOT_SIZE/SHOT_SLOTS_END).
- Renamed PAL_COPYRIGHT -> PAL_TITLE, PAL_TITLE_MENU -> PAL_MENU.
- File header, operand-restating comments, area-entry music comments, Boss5Update header and
  defeat-path comments fixed; 195 address-only cross references now name their label.
- 453 bank-3 data units received inventory summaries (they had none, so units were pending).

Result: 1,113 code labels (0 fallback), 0 numeric RAM operands; review.json 607/607 rows and
1,594/1,594 units reviewed; editorial_audit reviewed.
Verification: commentary.py audit -> ok, byte_identical true, reviewed_regions 607,
reviewed_units 1594 (commentary/audit.json); commentary.py verify -> byte_identical true
(game.asm sha256 ab3eb4e9...9732). Reading copy refreshed: commentary/reading-after.asm.

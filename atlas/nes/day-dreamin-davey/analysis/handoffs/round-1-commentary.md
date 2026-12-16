# Round 1 commentary handoff

- Status: **completed** (current-source readability scope).  ROM classification unchanged
  and still INCOMPLETE (50.41%, 198244/393232 bytes; pass-002).
- Checkpoint used: pass-002 (maps/pass-002.json = maps/current.json, analysis/state.json).
- Verification: `python3 /root/romatlas/scripts/commentary.py verify <ws>` -> ok, byte_identical
  (commentary/verification.json; source/game.asm sha256 7734c044...).  Reading copy:
  commentary/reading-after.asm (refreshed).  editorial_audit pending (final acceptance only).
- Scope: all 29,151 classified code bytes (855 regions) in fixed banks 30/31 and 16K banks
  1, 6, $0A, $0C, $0D, $0E plus the 16 reset stubs; every data/padding/CHR region and every
  unclassified gap has a boundary/role note.  review.json: 1338/1338 scaffold entries
  reviewed with source lines, 1780 units.
- How to continue: edit commentary/notes/*.txt and run `python3 tools/cm.py emit`, then
  `tools/cmreview.py`, verify and read (see commentary/progress.md).  Do not regenerate
  source/ with the toolkit.

## Readability assessment
- Engine (fixed banks) documented in depth: NMI architecture, scroll streaming, area
  loading/map lookup, collision, player control, objects/spawning/drawing, sprite flicker,
  event-script interpreter, command dispatch, music driver, PCM sample player, MMC1 helpers.
- Banked services documented at routine level: sound effects (bank 6), still screens and
  text ($0A, $0C), password screen, HUD, joypad/demo input, hazards/triggers/doors, item
  screen, attack/projectile collisions (bank $0E).
- ~200 RAM symbols and ~60 ROM-table equates used consistently in operands; remaining raw
  operands are mostly single-use variables/tables whose role is not established.
- Examples: GameplayNmi, RunFrameTasks (24-step round robin), FillRowBuffer/UploadRow,
  ProbeMoveCollision, ScriptStep (event script opcodes), AreaEventTick (event rectangles),
  MusicReadStream/MusicDriverTick, PlaySample, ReadJoypad.

## Unresolved meanings / structural questions for redirect
1. Bank $0D object behaviour table $946A: 28 handler addresses; most targets (e.g. $9E00,
   $9ED8, $A005, $A348, $A1CA, $A441, $A783, $A6BC, $A804, $A716, $A7DA, $A8CC) lie in
   unclassified bytes.  Table extent is bounded by ObjState values; decoding these with
   bank context 13 is a concrete code gain (relates to L002).
2. Bank $0A $B4CC slot (called by CallB0A_B4CC from Cmd07/Cmd77/PlayState0E) - the
   3 bytes after the bank-$0A jump table at $B4C0 are not classified; likely another JMP.
3. Data tables referenced with known consumers and formats (could be typed instead of
   generic): EntranceTable $D98D (5-byte records), StoryScreenTable $DE77 (4-byte
   records), message pointer tables bank $0C $803C/$813C, password table $B108 (12x5),
   area header pointers bank 8 $BD16, spawn lists ($A508/$A8AC/$AC0E/$AED3 bank $0E),
   event/hazard rectangle lists ($8403 bank $0E, $8CAD bank $0D).  Following the pointer
   tables would bound large parts of banks 2-23 (L004).
4. Script data: StartScript tables bank $0C $B462/$B562 and once-only limits $BD55/$BDB5.
5. Area map data in banks 2-23 is read through LoadAreaHeader/GetMapCell with
   MapDataBank ($057B); a Read-trace or static walk of the header records would classify it.
6. Unvisited behaviours (special scene PlayState 4, mini-game $07BF, boss music path in
   ProcessObjectSpawn) could be reached by patching AreaIndex/entrances (GoToEntrance).

## Remaining gaps
- None in classified-source readability.  Unclassified ranges (194,988 bytes) carry notes
  only; classification remains for redirect/disassembly.
- Toolkit: no new toolkit issues found this phase (analysis/toolkit-issues.md unchanged).

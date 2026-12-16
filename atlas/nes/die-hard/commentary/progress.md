# Commentary progress

## Round 1 commentary (2026-12-06) - status: INCOMPLETE

Baseline: prepared from maps/current.json == maps/pass-002.json (phase-1 checkpoint
pass-002); before/ and baseline.json are frozen.

### How the source is produced
commentary/source/game.asm is authored through a workspace-local generator:
`python3 commentary/annotation/annotate.py` reads the frozen before/game.asm plus the
symbol/comment database (annotation/names.py, names_fixed.py, names_banks.py) and
writes source/game.asm; `review_units.py` then refreshes review.json units.  All
edits of this pass live in the database, so regenerating is equivalent to editing.
If a later worker edits source/game.asm by hand, stop using annotate.py (or port the
edits into the database first) - it would overwrite them.  It never touches before/.
Every operand keeps its z:/a: prefix, so symbol substitution cannot change encodings.

### Scope covered this pass (all classified source)
- Symbols: hardware/APU/MMC1 registers; ~230 RAM symbols incl. arrays rendered as
  Name+offset (object table $04B8.., shot slots $05B5.., enemy slots $065B-$06CB,
  VRAM queue $80.., level header $0485..); NMI flag constants NMIV_*/NMIT_*.
- Labels: every JSR/JMP/branch target labelled (748 routine entries, global and local
  branch labels); all bank-context calls resolved (fixed->switchable via constant
  `lda #n; jsr SetPrgBank`, plus 4 NMI calls set explicitly).  Jump tables emitted as
  `.word Label` lists; 209 referenced data addresses labelled (split .incbin), index-0
  table tricks written as Table-2/Table+1.
- Routine headers: all 748 entries have hand-written headers (0 mechanical-only).
  Fixed bank 7 (268 units): reviewed - reset/NMI, mapper helpers, math, joypad, sound
  interface, PPU upload queue, map streaming/redraw, overlay animation, level header
  loader, three tile-script interpreters and their 60 opcode handlers, collision
  probes, shots, gameplay frame, clock, object helpers.
  Banks 2-6 (480 units): first-pass headers (purpose + tentative notes) - sound driver
  (6), transitions/death/ending states (6), screens/text (4), player control, sprite
  drawing, level handlers (5), enemy AI (3), level setup, exits, pickups, story events (2).
- Unknown ranges: every unknown block carries a boundary note (3-byte jmp/jsr slivers
  decoded in the note, not reclassified).
- Data: 141 referenced tables carry consumer notes; jump tables documented.

### Remaining backlog (exact)
Readability is NOT complete for:
1. Banks 2-6 routine bodies: inner control-flow comments, field/constant symbols for
   remaining raw RAM ($40-$45, $58-$5F, $A6, $A9/$AA, $04AF-$04B5, $0700-$0725,
   $0771, $077A-$077E, $0781-$0798, enemy array $0669 ...) and verification of the
   tentative names.  Physical ranges: bank 2 0x08010-0x0C00F, bank 3 0x0C010-0x1000F,
   bank 4 0x10010-0x1400F, bank 5 0x14010-0x1800F, bank 6 0x18010-0x1C00F
   (code units listed with status "pending" in review.json).
2. Data-table formats in banks 0-7 (level headers beyond field list, map/metatile
   format, enemy records Data2_9C26 (9-byte), sound streams, screen descriptors,
   metasprites Data5_9F29) - generic data with consumer notes only.
3. Fixed bank: branch-level comments inside long routines are sparse (headers
   reviewed); constants for sound/sfx ids and MainState values not yet named.

### Verification (actual)
`commentary.py verify`: ok, byte_identical true, game.asm sha256
8f309b56c299624dead30ee90bfde6f3aa1c23ef5bb6fd9f1631e592e57c88dd (see verification.json).
Reading copy refreshed: commentary/reading-after.asm.

## Round 1 commentary part 2 (2026-12-06) - status: COMPLETE (readability gate)
Body review database: annotation/names_body.py (imported last by names.py; BODY_* dicts
override earlier names; BODY_APPEND adds "Flow:" lines to headers).  `annotation/run.sh`
regenerates source/game.asm, checks duplicate symbols (dupcheck.py), refreshes review.json
units (review_units.py) and verifies.  annotate.py gained two small generator features
(TABLE_RENAME for jump-table labels, "field of the table above" notes); before/ untouched.

Done in part 2:
- Banks 2-6: every global label descriptive (0 LN_/SubN_ left; 480 L-labels renamed),
  inline notes on deciding branches (~640 non-empty new notes), "Flow:" summaries for decision chains,
  headers corrected where the body review changed the reading (weapons, B-actions, door
  sequences, pickups, status screen, item drops).
- Fixed bank: 125 remaining L7_ labels renamed; WeaponMode routines renamed.
- RAM: all operands symbolic (no raw RAM operand left in any bank); new symbols incl.
  SeqTimer/SeqWork1-5 ($40-$45), Overlay* ($58-$5F), RecordHealth/Reserve*/Saved* arrays,
  squad levels $0722-$0725, ammunition/items $077A-$077E, text args $0781-$0784, FootDamage,
  difficulty values $07C0-$07C5, alternate-room and transition variables.
- Constants: SFX_*, MUS_*, MS_* (211 immediate operands rendered symbolically).
- Data: all DataN_XXXX labels replaced by descriptive names; format notes for level
  headers, enemy records/routes/spawns, object tables, screen descriptors/text, metasprites,
  HUD, sound tables/streams, difficulty and movement tables.  Only unreferenced bytes stay
  generic .incbin; bank 0/1 bodies documented at block level.
- review.json: all 1055 scaffold rows reviewed with summaries/sources; 748 routine units and
  48 data-structure units, all reviewed.  editorial_audit stays pending (final cleanup).

Remaining (not blocking this gate): local @LXXXX branch targets keep address names (the
deciding branch carries the note); open meanings are in uncertainties.md; whole-ROM
classification and the final editorial audit are separate gates.

## Round 2 commentary (2026-12-06, checkpoint pass-003) - status: COMPLETE (readability gate)
Rebase: maps/current.json/analysis/state.json changed (pass-002 -> pass-003), so the whole round-1
commentary directory was preserved at analysis/round-1/commentary/ (plus an identical copy in
scratch/r2-commentary-preprepare/) and `commentary.py prepare` built a fresh verified baseline
(before/, baseline.json, phase1-state.json, review.json scaffold of 1056 rows) from pass-003.
The annotation database, progress.md and uncertainties.md were carried over; source/game.asm was
regenerated from the new before/ (all labels/comments are keyed by bank+CPU address or physical
offset, and pass-003 is byte-identical, so every round-1 name/comment applies unchanged).
New database file: annotation/names_r2.py (imported last by names.py).  annotate.py gained
DEAD_SLIVERS (unreachable slivers do not split local-label scope); review_units.py gained
ROW_SUMMARIES/EXTRA_UNITS.  Rebuild: commentary/annotation/run.sh.  Never hand-edit game.asm.

Changed/new regions covered:
- IrqHandler ($C2E4 rti), UnusedLevelCellPointer ($EF32, L1-001; formula + unused status),
  SndNoiseSkipArgs ($845B) / SndCmdSkip1 ($879B) (L1-004, unused handlers), 27 dead jmp slivers
  (unlabelled, "unreachable" note; 9 cross-scope targets given names) + AltRoomUpdateDeadRts ($BC85).
- $C7D0 unknown byte: boundary note (rts-or-padding).
- Data: bank-2 level data section + per-fragment notes (L1-002); LvlN{Map,Zones,Attr,Palette,
  Scripts,Lists,MetaTiles} labels for all 8 levels in banks 0-2 with a layout note per level;
  LevelHeaders note corrected (width/height in screens, +2 attributes, +16 zone map);
  text stream 23 part, SplitSprites records, music stream parts, bank-7 tail fill.
- Older backlog found and fixed: uncommented generic blocks now carry notes - per-level enemy
  route data (Lvl0..7Routes/RouteRects, bank 3 $9CD6-$BFEF), OverlayScriptTable word format and
  OverlayRecords ($D386), MusicStreamData/SfxStreamData (bank 6), SfxHoldTimes, bank-tail fill,
  pad bytes before the vectors; stale "Far_Sub2_99CF" and stale IRQ/unknown notes removed;
  LevelWidth/LevelHeight descriptions corrected.
- Confirmed RAM facts (R1-010/L1-008): LevelIndex floors, MainState values, PlayerHealth,
  EnemiesLeft, EventStage; floor mapping added to the file header.
review.json: 1056/1056 rows reviewed (changed rows have specific summaries), 860 units reviewed
(796 carried + 64 new); editorial_audit pending (final cleanup).
Verification (actual): commentary.py verify ok, byte_identical true, game.asm sha256
e22c862c7928e35878b2005ca04ffc9b3aee5ecfe98121e957d69c11952e7147; reading copy refreshed (commentary.py read).  input/game.nes unchanged.
Remaining (non-blocking): local @LXXXX targets keep address names; open meanings in
uncertainties.md; $C7D0 classification and the final editorial audit are separate gates.
- Round 3 (pass-004): $C7D0 note updated (L2-001 rejected); elevator $0788/$0789 semantics folded in; verify ok, reading copy refreshed.

## Final commentary / editorial acceptance (2026-12-06, checkpoint pass-005)
Rebase: map changed (pass-004 -> pass-005: only region 1056, physical 116704 = $C7D0, 1 byte, Data,
Manual = user-directed fallback). Whole round-3 commentary preserved at analysis/round-3/commentary/
(plus the moved original at scratch/r4-commentary-preprepare/). `commentary.py prepare` built a fresh
verified baseline from pass-005; annotation database, progress.md and uncertainties.md carried over;
review.json carried row-by-row by (offset, length, kind, id): 1055 rows carried, 1 invalidated
(unknown-01c7e0 -> region-1056, re-reviewed). parse.py now skips generated region comment lines.
Changes: $C7D0 note rewritten as generic Data by user-authorized manual fallback (round-3 evidence
kept, no meaning invented); file header updated; banked power-on stubs use MMC1_CONTROL/Reset like
bank 7; structural local labels @Loop/@Return (551 labels) replace @LXXXX for loop heads and shared
exits (1645 @LXXXX forward targets remain, documented in the header); review_units.py now recomputes
every row's source location from its block header (all 1056 were stale line numbers) and gives each
Code row without its own routine a reviewed "part" unit naming the enclosing routine (power-on stubs
get their own units). editorial_audit set to reviewed with findings. Verify/audit results in
analysis/handoffs/final-commentary.md.

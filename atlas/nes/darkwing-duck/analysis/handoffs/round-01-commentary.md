# Round 1 - commentary handoff

Status: INCOMPLETE after pass B (all address-only labels replaced; in-body comments done for the
fixed bank and banks 4/5 only; banks 1, 2, 3 and 6 still lack in-body comments).

## Scope covered
- Prepared commentary/ from pass-001 (`commentary.py prepare`, baseline verified).
- commentary/source/game.asm is rendered from the frozen before/game.asm by
  commentary/tools/asmtool.py + hand database commentary/tools/notes.py (edit notes.py, then
  `cd commentary/tools && python3 asmtool.py review`; this rebuilds source and review.json).
- All 913 review.json scaffold entries and 548 routine/structure units are reviewed
  (editorial_audit pending, by design). Every entry point in all banks has a purpose comment
  (tentative wording where inferred) plus auto "Behaviour/Mechanics" lines; RAM, object fields,
  hardware/MMC1 registers, PlayerState (PS_*) and button (BTN_*) constants, ROM tables named.
- Data regions carry their phase-1 role; 89 unknown ranges carry boundary notes + lead ids.

## Readability assessment
- Good: engine (NMI, task scheduler, bank switching, VRAM buffers, camera/scroll drawers,
  collision/movement helpers, player state machine, stage/section loading), scenes/text,
  stage select, pause, spawner, renderer, sound driver entry layer, all object types
  (bank 6 types < $47; bank 1 $47-$7F = bosses $49/$4A/$51/$54/$57/$5A/$5F/$62, boss doors
  $70-$7D, lifts/hooks).
- Weak: ~1,500 local branch labels remain mechanical (@loop_/@skip_/@rts_ + address) and 341
  continuation labels are <Routine>_cont/_loop/_rts_<addr>; long routines have few in-body
  comments; sound-driver command handlers only described per group; ~276 ROM table operands
  remain raw addresses.

## Remaining gaps (exact)
- Descriptive branch naming/in-body comments: all Code regions of review.json (42,652 bytes)
  except NmiHandler $C000-$C114, GameLoop $C9AC-$CAE6 and Reset/TaskScheduler/SetPrgBank
  $FE00-$FFDF (fixed bank, physical 114704..114981, 117180..117495, 130576..131056).
- Classification unchanged: 8,000 bytes unknown (honest notes only).

## Verification / reading copy
- `commentary.py verify`: byte_identical=true (commentary/verification.json, fresh at handoff).
- Reading copy: commentary/reading-after.asm (refreshed).

## Unresolved meanings / structural questions for redirect (commentary/uncertainties.md)
- Q1 bank-4 $A4EE observed "code" = unofficial opcodes in a data bank (likely runaway from
  artificial warps) - reclassification candidate.
- Q2 sound driver writes $8000/$8001 (MMC3-style) in SndReadByte - contradicts "no mapper
  writes outside fixed bank"; check data pointers >= $C000.
- Q3/Q4 fixed-bank unknown islands after PlayerSt14_DoorTransition / stage-clear handlers
  (L-002): likely boss-warp/ending code; static follow is an easy gain.
- Q5 boss door table $970C/$971A/$9728 (section, pending section, BossFlag) gives direct
  warp inputs to reach bosses (L-001).
- Tentative names: player states 2/3/4/$0A/$0D/$0E, collision classes, HUD layout, gas types.

## Deferred work
- Descriptive branch labels and in-body comments (resume commentary on these first).
- Final editorial audit (`commentary.py audit`) at archive time only.
No server was started in this phase. Scratch removed. Toolkit not modified; no new toolkit issues.

## Pass B (round 1 continuation)

### Coverage
- New local tooling: commentary/tools/autolabel.py (called from render.py) names every branch
  label not hand-named in notes.LOCALS/DERIVED from the condition that reaches it, using the
  rendered operand symbols (@ObjAnimIs14, @ObjTimerNonzero, @ObjDirBit0Clear, @PressedA,
  @NoFreeSlot for documented carry contracts, @...Loop after the body's first call/store,
  @Done for shared RTS exits, @Store/@Goto... for joins).  Continuation globals become
  <Routine>_<description>.  Convention documented in the source file header.
- Result: 0 address-only labels remain (was 1,563 @loop_/@skip_/@rts_ + 341 _cont/_loop/_rts_).
- Hand names + block comments (notes.py "Pass B" sections, keys checked at build: render.py
  warns on keys that are not instruction starts / not labels; duplicate hand locals abort):
  fixed bank $C115-$FC3F (engine helpers, attract/title program, all player states, camera,
  scroll, stage/section loading, column/row drawers, metatile decoding, tile collision, stage
  screen effects, palette animation, movement/gravity, contact tests, damage/HUD health),
  bank 4 (spawner, pause screen) and bank 5 (sprite renderer).  411 hand locals, 157 hand
  continuation names, 117 block comments.
- Inline-comment examples: UpdatePlayer life loss ($CAFC), PlayerSt0B_Fall landing rules
  ($D6C7), UpdateCamera follow/scroll zones ($DA7F/$DAFD), MoveWithGravity contract ($F2D7),
  SpawnObjectsOnScroll window logic (bank 4 $8090), renderer flicker order (bank 5 $8000).

### Readability assessment
- Fixed bank, bank 4, bank 5: branch flow readable from labels + block comments.
- Banks 1, 2, 3, 6: every label is a descriptive condition/role name and every routine has its
  pass-A purpose comment, but there are no in-body comments and branch names are mechanical
  condition descriptions (not game-meaning names).  The sound driver (bank 3) is the weakest:
  most of its zero-page/$07xx work RAM is still raw ($CF/$D0-$D8, $0710-$077C), so its
  condition names read as Ram00D6Bit7Clear etc.

### Remaining gaps (exact; not complete)
- In-body comments and game-meaning branch names still missing:
  - 16K bank 6 $8000-$B5EA (physical 98320..112123, code interleaved with data), 13,044 code bytes,
    527 auto-derived locals + 98 auto-derived continuation names (object types < $47).
  - 16K bank 1 $8800-$B537 (physical 18448..30024), 10,392 code bytes, 393 auto locals + 36
    auto continuation names (bosses/late-stage objects).
  - 16K bank 2 $8000-$ABA9 (physical 32784..43962), 3,395 code bytes, 99 + 36 (scenes/text/map).
  - 16K bank 3 $8000-$8914 (physical 49168..51493), 2,181 code bytes, 114 + 11 (sound driver;
    also needs names for its work RAM).
  - Fixed bank leftovers: 54 auto locals + 3 auto continuation names inside the hand-commented
    routines (acceptable mechanically, may get role names later).
- Next pass: resume bank 6, then 1, 2, 3 using `python3 asmtool.py skel <bank> [lo-hi]`
  (compact listing with addresses after control-flow instructions) and append LOCALS/DERIVED/
  BLOCK sections to notes.py; rebuild with `python3 asmtool.py review`.
- ~276 raw ROM-table operands (unchanged from pass A).

### Verification
- `python3 asmtool.py review` -> 913/913 entries, 548/548 units reviewed (routine-level credit
  from pass A preserved; editorial_audit pending).
- `commentary.py verify`: byte_identical=true (fresh, end of pass B).
- `commentary.py read`: commentary/reading-after.asm refreshed.
- Toolkit untouched; no new toolkit issues; no scratch left (tmp skeleton dumps in /tmp removed).

## Pass C (round 1 continuation) - COMPLETE

### Coverage
- Done in the requested order, each bank rebuilt + verified byte-identical before the next:
  1. 16K bank 3 sound driver $8000-$8914: work RAM named ($C5 SndInstrPtr, $C7-$CA tempo,
     $CB transpose, $CC/$CD fade, $CE-$D8 effect engine; $0700-$0724 per-channel arrays
     SndCh*, $0750-$077F music arrays SndMus*/SndLastPeriodHi, addressed as `SndMus*-$28,x`
     via notes.RAM_EXPR); data tables named (SndNotePeriods, SndEnvRates, SndOctaveBase, ...);
     every command/envelope/output branch commented.  Correction: pass A had the music and
     sound-effect paths swapped; routines renamed (see commentary/uncertainties.md).
  2. 16K bank 2 $8000-$ABA9: scenes, text printers, stage-select map (MapExitTimer $6A named).
  3. 16K bank 1 $8800-$B537: hooks, platforms, grabbers, bosses $49/$4A/$51/$54/$57/$5A/$5F/
     $62, boss doors, BossDefeated/BossFlash/BossCheckShotHit/ShotHitDeflect.
  4. 16K bank 6 $8000-$B5EA: ObjectUpdateA hit/contact logic, all type handlers < $47.
  5. Fixed bank: the 15 non-exit condition labels named; GameLoop continuations renamed.
- Totals in notes.py: 1,368 hand locals, 303 continuation names, 402 block comments.
  New notes.AUTO_ROLE promotes recurring conditions (@Initialised, @EntryPauseOver, @Defeated).
- Local tooling changes (commentary/tools only): render.py ram_name supports RAM_EXPR and
  offsets up to +127 within sized RAM entries (e.g. PalBuf+16 instead of raw $0310); code-run
  gaps now print an "; UNKNOWN physical ..." note (39 gaps; inline tables/handlers documented in
  notes.UNKNOWN where evidence exists).  autolabel.py applies AUTO_ROLE.

### Readability assessment (all classified source)
- Fixed bank, banks 1-6: every routine has a purpose comment; branches carry role names or
  shared-exit names (@Done/<Routine>_Done); non-trivial routine bodies have block comments
  explaining the decisions (thresholds, timers, state phases, spawn conditions).
- Remaining mechanical labels are deliberate: pointer-increment carries (@SndPtrNonzero etc.)
  and RTS exits.  Unknown meanings are stated as tentative in comments (e.g. SndFlags bit 1,
  music commands $12-$15, type $34/$1E top-only damage, palette handle objects).

### Remaining gaps
- None for current-source readability.  Not done (by design): final editorial audit
  (`commentary.py audit`) at archive time; 290 ROM-table operands stay as raw addresses
  (208 in switchable banks, 82 in the fixed bank - mostly SpawnChild_* offset/speed and
  random-pick tables; most uses are described by the surrounding block comments).
- Classification unchanged: 8,000 bytes unknown (honest notes only).

### Verification
- `python3 commentary/tools/asmtool.py review`: 913/913 entries, 548/548 units reviewed.
- `commentary.py verify`: byte_identical=true (fresh, end of pass C).
- `commentary.py read`: commentary/reading-after.asm refreshed.
- Toolkit, input ROM, maps untouched; no scratch left in the workspace.

### Structural questions for redirect (in addition to Q1-Q5)
- Q6 Bank 3 $821E-$8251 (driver commands $F3-$F7) and $8515-$851A (music command $0B): pointed
  to by classified dispatch tables, never observed; static follow would classify them.
- Q7 Bank 4 $9800 alternate object drawer (called from GameLoop on screen-map cells
  $34/$97/$B5/$98 and DrawSpritesAltFadeIn) is not classified code.

# Commentary progress

## Round 1 (2026-12-01) - input checkpoint pass-001 (map_sha256 0542e7bc...)

Status: current-source readability pass complete for all classified source (see scope notes).
Verification: `commentary.py verify` byte_identical=true (commentary/verification-round01.json,
source sha256 7a532813...). Reading copy refreshed: commentary/reading-after.asm.

### Method
- source/game.asm is rendered by workspace tools/cm.py from the frozen before/game.asm plus the
  annotation database commentary/annotations/*.txt (RAM symbols, labels, block/inline comments,
  branch-label overrides, bank-context hints). Jump tables are emitted as .addr/.lobytes/.hibytes.
  Edit annotations, run `python3 tools/cm.py render`, then
  `python3 /root/romatlas/scripts/commentary.py verify .` and `... read .`.
  Hand edits to source/game.asm would be lost on re-render; keep using the annotations.
- `python3 tools/cm.py view BANK LO HI` compact listing; `digest` per-routine summary;
  `todo [BANK]` routines still using fallback Sub_ names (now 0); `ram` unnamed RAM (now 0);
  `nohead` code labels without their own block comment.
- tools/cm_review.py fills review.json (status/summary/source + one unit per routine entry,
  continuation units for provenance-split regions). editorial_audit stays pending.

### Coverage
- 471 routine entries: all carry descriptive names (0 fallback Sub_ names). 335 have their own
  block comment; the other 136 are covered by a group comment (reset-stub copies in banks
  0-6, ObjInit_* setters, photo TargetInit_* setters, alternate entry points, aliases).
- 1707 branch targets: ~300 hand-named, the rest auto-named from structure/next action
  (@return, @loop, @readObjDir, @setObjFrame ...); ~100 generic @skip labels remain where
  the target starts with a constant load.
- 753 referenced RAM addresses all symbolic (object table fields, VRAM request buffers, HUD,
  player, sound driver arrays; unresolved ones use address-suffixed names with notes).
- Hardware/MMC1 registers symbolic. 120 referenced ROM data addresses keep generic Tbl_/Loc_
  names (role unresolved); named tables replace the rest.
- All 215 data regions carry a role/evidence note; all 179 unknown gaps carry a boundary note,
  with consumer-based notes where code indexes them.
- review.json: 1079 scaffold entries status=reviewed with summaries/source lines, 917 units.

### Changed interpretations during the pass
- $0540 is the section index (not just HUD layout); $053A is the HUD mode; $2E/$2F is the
  object spawn list pointer; $AC-$E8 and $0340-$03CC are 10-slot object arrays.
- $049A (TimerSet) is set by the photo result and selects start timers.

### Deferred / remaining
- Deeper per-branch naming in bank 4 fighting-enemy states, bank 3 rope physics and bank 6
  sound driver (currently summarised at routine/phase level).
- Final editorial audit (strict) is reserved for final acceptance.

## Round 2 (2026-12-01) - input checkpoint pass-002 (map_sha256 a862f9f8...)

Status: current-source readability complete for all classified source of pass-002.
Verification: `commentary.py verify` ok=true, byte_identical=true, source sha256 ec805b59...
(commentary/verification-round02.json). Reading copy refreshed: commentary/reading-after.asm.

### Carry-over
- The map changed (pass-001 -> pass-002), so the whole round-1 commentary directory was copied
  verbatim to analysis/round-1/commentary/ (plus the round-1 tools/cm.py, cm_review.py) and a
  fresh baseline was prepared (`commentary.py prepare`, 1090 regions, byte-identical).
- Annotations (commentary/annotations/*.txt, keyed by bank:address) were carried; a check
  compared every label/head/note address between the old and new baselines: 54 labels and
  40 heads moved from unknown to data or code - their text was rewritten. All carried edits
  re-verified by rebuilding (byte-identical).
- review.json: 902 entries with unchanged physical range/kind keep round-1 credit
  (review_round "carried from round 1"); 188 changed entries were re-reviewed this round.
  1194 units (routine entries, region continuations and named data structures).
  editorial_audit stays pending.

### New/changed this round
- Bank 6 sound driver rewritten to full depth: all pattern ($80-$8B), order ($F0-$F5) and DMC
  ($F0-$F3) command handlers labelled (PatCmd*/OrderCmd*/DmcCmd*), split command tables
  emitted as .lobytes/.hibytes, base-address operands shown as PatternCmdAddrLo-$80 etc.;
  ~60 per-channel RAM arrays named (envelope, slide, arpeggio, pattern state, DMC state) with
  the virtual-channel (+$7C) layout for sound effects; data tables named (SongTable,
  PatternPtrLo/Hi, InstrumentTable(+Alt), SlideTablePtrs, ArpeggioPtrs, SfxPointerTable,
  SfxChannelMap, DmcSample*, ChannelRegOffsets). Round-1 errors fixed: $F3/$F4 order commands
  were swapped; $10/$11 is the DMC order pointer (not a tempo); pattern table is $881F/$882B.
- New code from pass-002 named and explained: WaitFramesX51 (b0 $8093), ObjInit_Orphan88E1/
  8A2A and PositionLinkedObject (b4), StopSoundEffect (b6 $8077), StopSoundEffectFar ($ED96),
  OrderCmdF5_NewList ($8430), PatCmd84_Skip ($85F8), PatCmd8A_Goto ($8714), DmcCmdF3_NewList.
- All 120 generic Tbl_/Loc_ data names replaced with role names from their consumers
  (e.g. BriefingTextPtrs, ScoreRatingThresholds/RatingWords, MapSet* tables, TimerBarAddr*,
  SectionTimeSet0-2, Frames*Sets, RopeBox*, Window*). 0 generic names remain.
- Generic @skip branch labels: renderer fallbacks (returnCarrySet, nextX, rejoin, checkA ...)
  reduced them from ~111 to 2.
- Findings: "derm" stage-select cheat in name entry (CheatNameDerm); DPCM samples at
  $F680/$F880 in the fixed bank; default name "kevin"; rating words.
- Renamed: ObjHomeYLo/Hi -> ObjAuxA/B, SpriteCursor04DA/SpriteTextIndex04DB -> SpriteTextX/Y,
  HiScoreExtra -> HiScoreRating, Var0056 -> RopeSegList/RopeScrollTbl pointers, far-call
  trampolines named by target.
- Every L011 data piece has a source note (role from bytes/neighbours or an honest generic
  note); the 9 remaining unknown bytes have boundary notes.
- tools/cm.py gained `dexpr` and `split` directives, round-2 evidence notes and label fallbacks;
  tools/cm_review.py adds data units and review_round markers.

### Deferred / remaining
- Per-branch depth in bank 4 fighting-enemy phases and bank 3 rope physics stays at
  routine/phase level (RopeVar03D6 bytes unnamed). Bank 6 $A6FB-$BF5F, bank 7 $F643-$F67F and
  $FD91-$FF5F, bank 2 $AF6E/$BD47 roles unresolved. Final editorial audit not run.

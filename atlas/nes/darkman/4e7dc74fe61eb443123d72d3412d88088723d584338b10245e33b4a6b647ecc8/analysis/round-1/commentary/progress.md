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

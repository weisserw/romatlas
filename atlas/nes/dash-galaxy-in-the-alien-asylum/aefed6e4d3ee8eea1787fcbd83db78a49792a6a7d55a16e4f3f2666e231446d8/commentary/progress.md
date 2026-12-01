# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary (checkpoint pass-001, 2026-12-01)

Scope: the whole current source (525 phase-1 regions; 531 review entries incl. 6 unknown
ranges). Status: current-source readability pass complete; final editorial audit pending.

Method: commentary/source/game.asm is rebuilt deterministically from the frozen
commentary/before/game.asm plus annotation files workspace tools/cmt/ann/*.txt by
tools/cmt/gen.py (labels, branch names, RAM/hardware/constant symbols, block and inline
comments, data label splits; exact bytes preserved). tools/cmt/review.py refreshes
review.json. To continue: edit ann/*.txt, run `python3 tools/cmt/gen.py`, then
`python3 /root/romatlas/scripts/commentary.py verify .` and `read .`.

Results:
- 460 global labels (every jsr target and every code-region entry named; no Sub_/region_
  names left), 672 local branch labels (descriptive where meaningful; ~85 mechanical
  @loop/@skip/@return), ~200 RAM/hardware symbols and button/pickup/joypad constants;
  no raw RAM operands remain except page bases in the reset RAM clear.
- Headers for all routines and data tables; inline comments in long routines.
- Major systems explained: sound driver, NMI/hooks, status split, VRAM queue, text,
  attract demo, title/level select/intro, floor phase (tiles, push blocks, doors,
  elevator, bombs/detonators), room phase (player state machine, pickups, enemies and
  generators, camera, room scripts read from CHR ROM), object animation engine,
  metasprite drawing, scripts (34 opcodes), fades, scoring.
- review.json: all 531 entries reviewed with summaries/source locations, 646 units;
  editorial_audit left pending (final acceptance only).
- Verification: commentary.py verify -> byte_identical true (commentary/verification.json);
  reading-after.asm refreshed.

Unresolved: see uncertainties.md.

## Round 2 (checkpoint pass-002)

- Map/state changed (pass-001 -> pass-002), so the whole round-1 commentary was preserved in
  analysis/round-1/commentary/ (plus tools/cmt snapshot in analysis/round-1/tools-cmt/) and
  commentary/ was re-prepared from pass-002 (569 scaffold entries).  Annotations are keyed by CPU
  address, so round-1 names/comments/review carried over; affected records were revised.
- Changed regions: DemoInputScript grows to 62 bytes (stale $93d7 note removed); new code
  UnreachedFrameTail_B345/_B495; 40+ new data sub-regions labelled with map names (BgPalettePtrHi,
  BgPalettes, SpritePalettes, RoomMetatiles, FloorMetatiles (was MetatileData_C5AC),
  AnimScripts, Set0FrameSizes..Set4Metasprites, Set3FrameWidths (was FrameWidths),
  Set3FrameHeights, FloorScripts, DataTail_FFB5) with format headers.
- Fixes: EnemyAI_20 probe offsets $08/$ff (were a false ElevatorHighNametableRle+263 pointer);
  CheckTargetsFilled/RestoreTargetsOpened door tables (were DoubleLineTiles+461) now
  DoorKindMetatiles-1 / DoorNeighbourMetatiles-1 via new gen.py 'O' operand directive;
  RoomPalettes and SpawnTemplates immediate bases symbolised; PickJumpHeight header formula
  corrected; GfxSet table split into 7 named tables; SoundPeriodTable/SoundTrackTable0-3 split
  (L-014 conflict resolved in commentary); 13 remaining generic @loop/@skip labels renamed;
  headers added for 9 small tables; raw RAM addresses in prose replaced by symbols.
- review.json: 569/569 entries reviewed, 674 units; editorial_audit pending.
- Verification: commentary.py verify -> ok, byte_identical true (game.asm sha256 e6e7ad85...);
  reading-after.asm refreshed with read.

## Round 3 (checkpoint pass-003)

- Map/state changed (pass-002 -> pass-003): whole round-2 commentary preserved in
  analysis/round-2/commentary/ (tools/cmt snapshot in analysis/round-2/tools-cmt/);
  commentary/ re-prepared from pass-003 (583 scaffold entries).  Annotations keyed by CPU
  address carried over unchanged except the affected records below.
- Sound regions 573-587 aligned: headers for SoundTracks, SoundPhraseTables, SoundPhrases, new
  label SoundDataTail_90AB, SoundTrackTable1-3 headers, SoundInstruments (29 records, 27-28
  unselected), SoundPeriodTable (notes 0-12 used), stale "partly parsed/not delimited" prose removed.
- $e7c0 (region 588, Code/Static): "probably dead code" note replaced by the L-015 explanation;
  SprBaseYHi symbol notes it has no reader; DrawObjectSprites header notes X-only culling.
- Unknown $964f / $9bf3-$9bf4 notes rewritten (L-016 / L-001, no invented role). [Historical; pass-005 replaced the Unknown note with the ResidualBytes_9BF3 Manual-fallback header.]
- review.json 583/583 reviewed, 682 units (review.py gained an entry summary override for $e7c0);
  editorial_audit pending.  verify ok/byte_identical; reading copy refreshed.

## Round 4 (checkpoint pass-004)

- Map/state changed (pass-003 -> pass-004): whole round-3 commentary preserved in
  analysis/round-3/commentary/ (tools/cmt snapshot in analysis/round-3/tools-cmt/);
  commentary/ re-prepared from pass-004 (583 scaffold entries, baseline byte-identical).
  Annotations carried over by CPU address; only affected records edited.
- $964f (region 589, Code/Static): Unknown note replaced by a redundant-return block comment and
  inline comment (L-016; reachability unresolved); review.py summary override added.
- $9bf3-$9bf4 Unknown note now cites the pass-004 L-001 rejection mechanically (no role guessed). [Historical; pass-005 replaced the Unknown note with the ResidualBytes_9BF3 Manual-fallback header.]
- review.json 583/583 reviewed, 683 units, 0 pending; editorial_audit pending.  verify
  ok/byte_identical (game.asm sha256 7f24590f...); reading copy refreshed.
- Final editorial audit (pass-004): reviewed; audit ok/byte_identical. See commentary/editorial-audit.md.

## Round 5 (checkpoint pass-005)

- Map/state changed (pass-004 -> pass-005): whole round-4 commentary preserved in
  analysis/round-4/commentary/ (tools/cmt snapshot in analysis/round-4/tools-cmt/), diff-checked;
  commentary/ re-prepared from pass-005 (583 scaffold entries, baseline byte-identical).  Only
  before/ change: the former Unknown block at $9bf3 is now `; Data; Manual` with map label
  ResidualBytes_9BF3.  uncertainties.md, progress.md and editorial-audit.md carried forward.
- tools/cmt/ann/02_core.txt: the `P 9bf3` unknown note became `L 9bf3 ResidualBytes_9BF3` with a
  header describing the Manual fallback mechanically (not proven data, not observed, L-001
  negatives, code vs leftover unresolved).  tools/cmt/review.py: entry summary override for 7171.
- Generated source differs from round 4 only at $9bf3 (other lines shifted by +3); all other
  review records are unchanged apart from line numbers.  review.json 583/583 reviewed, 684 units
  (+1 ResidualBytes_9BF3), 0 pending; editorial_audit pending.  verify ok/byte_identical
  (game.asm sha256 60e71d86...); reading copy refreshed.
- Final editorial audit (pass-005): reviewed; audit ok/byte_identical (game.asm ff89427a...). See commentary/editorial-audit.md.

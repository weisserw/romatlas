# Round 2 — commentary handoff

Status: **done — commentary complete for all currently classified source**
(final editorial audit still reserved for acceptance). Map unchanged:
pass-002, 100.00% classified (131088 / 131088), 0 unknown.

## Scope and method
- Map changed since round 1, so the whole round-1 commentary tree was preserved
  unchanged at analysis/round-1/commentary/ (diff-verified) and a fresh
  baseline was prepared from pass-002 (`commentary.py prepare`; 950 scaffold
  entries). The round-1 notes/tools were carried by bank:address into
  commentary/tools/ and regenerate commentary/source/game.asm.
- Regenerate: `python3 commentary/tools/gen_b4.py`, `.../annotate.py`,
  `.../gen_review.py`, then `commentary.py verify .` and `read .`.
- New notes: tools/notes/62_round2_code.txt (new routines),
  63_round2_data.txt (structures + one region note per new data region),
  64_round2_backlog.txt (docs for previously undocumented helpers). The
  former unknown-range notes (60/61) were deleted; no "unknown" notes remain.

## Coverage (traces/round-02/changed_regions.tsv)
- New code, all explained: SndCmd64_GotoPattern (sound command $64 = goto),
  SndSetTimerAdvance ($848B, position/decode-only fall-in), ScriptStepD
  (unused fourth step timer on EventVars/EventActorPtrs),
  Lvl2Event_Unlisted86F8/870B (handlers missing from LevelEvents_2),
  NmiHookTileWriter with entry labels NmiHookWrite4..1Tile(s), DisableNmi,
  DeactivateAllActors. 128 provenance-split regions carry their routine docs.
- New data: every one of the 83 new data regions has a format/consumer note,
  and the containing structures are labelled/documented: SpriteTilesId0-5,
  ChrBlock00-15 with stream extents, Lvl1/2/3/5 ColumnPtrHi/Lo, ColumnStrips,
  ColumnAttrs, ScreenPieceData, BgFrameLo/Hi + BgHitboxLo/Hi, BgAnimData,
  SpritePieceGfx, SpriteAttrTables, PpuRowData, ActorFrameRecords,
  ActorStateGraph, step lists (immediates now #<StepList_xxxx). Pattern-only
  blocks state "generic data on pattern/position (confidence 0.6/0.7)".
- Backlog fixed: raw RAM operands 463 -> 2 (TileUploadBuf, sprite-builder
  pointers, options args, SpritePieceList, TileHitCounters, ...); 30 stale
  Sub_/Tbl_ prose references updated; EventVars/HitFlashTimer overlap fixed;
  several Tbl labels named; options "cursor" corrected to an attribute
  (palette) highlight.
- review.json: Code 761 / Data 189 entries reviewed, 984 units reviewed,
  none pending; editorial_audit pending by design.

## Verification
- `commentary.py verify .`: ok, byte_identical=true, game.asm sha256
  bbaf2ba0a27e4c05d7431bf90c47cde4a38840b3834bc39989e79825e209a0b2.
- `commentary.py read .`: reading-after.asm refreshed.
- `python3 run.py checkpoint commentary-003`: ok, byte_identical=true
  (maps/commentary-003.json, generated/commentary-003; map sha256 ef836d6b...,
  identical to pass-002).

## Known editorial issues for the final audit
- ~690 address-only labels remain (minor in-routine branches L_xxxx and a few
  data tables such as Tbl_E477); acceptable but could be thinned.
- Internal record boundaries in BgAnimData, SpritePieceGfx, ActorStateGraph,
  music/sfx streams and CHR blocks are documented by range, not per record.
- Fixed-bank operands into $8000-$BFFF rely on the bank-6 default assumption
  (05_bankctx.txt); immediates pointing at bank-6 rows ($84D4, $85DC, $8544)
  are still numeric.
- Two raw RAM operands remain ($0547 write with unknown reader, page $0500
  clear), both commented. Tentative game meanings listed in
  commentary/uncertainties.md.

## Questions for redirect (low priority; none block classification)
- Does any song/pattern use sound command $64 (SndCmd64_GotoPattern)? Bounded
  check: extend music_walk.py to count $64 events.
- Who reads $0547 (set to $FF in LevelSetup)? Bounded read-watch during one
  level start + play.
- TileHitCounters ($0581-$05E4, init 5, decremented by class-$28 tile hits):
  what happens at 0? Bounded watch while hitting a class-$28 tile.
- Natural entry of the unreferenced Static routines remains unknown
  (L-008 prefix, L-010, L-013, L-015); L-025 (level-5 boss route) open.

Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).

# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 commentary (2026-12-07) — status: complete (all classified source; pass-002 map)

Input pass-002 (100% classified, 0 unknown). The round-1 commentary tree was
preserved unchanged under analysis/round-1/commentary/ and a fresh baseline
was prepared from pass-002 (`commentary.py prepare`). Names/notes carry over by
bank:address through tools/ (copied from round 1).

Scope:
- New code (192 B): SndCmd64_GotoPattern, SndSetTimerAdvance ($848B fall-in),
  ScriptStepD, Lvl2Event_Unlisted86F8/870B, NmiHookTileWriter (+ entry labels
  NmiHookWrite4..1), DisableNmi, DeactivateAllActors (notes/62_round2_code.txt).
- New data (4,222 B formerly unknown) and the structures containing it
  (notes/63_round2_data.txt): bank notes for banks 0-6; labels/docs for
  SpriteTilesId0-5, ChrBlock00-15 (stream extents), Lvl1/2/3/5 ColumnPtrHi/Lo/
  Strips and ColumnAttrs, ScreenPieceData, BgFrameLo/Hi, BgHitboxLo/Hi,
  BgAnimData, MapRecPtrLo/Hi, ItemRecPtrLo/Hi, SpritePieceGfx,
  SpriteAttrTables, PpuRowData, ActorFrameRecords, ActorStateGraph, step lists;
  one region note per new data region (format/consumer or "pattern only,
  confidence 0.6/0.7").
- Stale material removed: notes/60_data_unknown.txt and 61_unknown_auto.txt
  (former unknown-range notes) deleted; header and NmiHookWriterLo doc fixed;
  30 stale prose references (Sub_xxxx/Tbl_xxxx) replaced by current labels.
- Backlog: 18 new RAM symbols (sprite builder pointers, TileUploadBuf,
  options cursor/value args, SpritePieceList, NextSpriteTile,
  TileHitCounters, SettleFrames, ThrowCostAccum); raw RAM operands 463 -> 2
  (both commented). EventVars size corrected to 6 (overlapped HitFlashTimer).
  28 short docs covering 33 named helper labels that had none (notes/64_round2_backlog.txt).
  Step-list immediates rendered as #<StepList_xxxx / #>StepList_xxxx.
  Renamed: Tbl5_8AD2/8B75 -> BgHitboxLo/Hi, Tbl5_98FF/9907/990F/9917 ->
  MapRecPtrLo/Hi, ItemRecPtrLo/Hi, Tbl_FE06/FE3E/FE76 -> ScreenPieceVramHi/
  ScreenPieceSrcHi/ScreenPieceHeight, Tbl_E517 -> TitlePaletteCycle.
  Correction: the options "cursor" writes attribute bytes (palette highlight).
- Tools: annotate.py reflows long region notes; gen_review.py uses map evidence
  for data regions without a note, owner labels for code regions, and adds a
  unit for every code region lacking one.

Review: 950 scaffold entries reviewed (Code 761, Data 189), 984 units
reviewed; editorial_audit pending (final acceptance).

Verification: commentary verify ok, byte_identical=true (game.asm sha256
bbaf2ba0a27e4c05d7431bf90c47cde4a38840b3834bc39989e79825e209a0b2);
reading-after.asm refreshed; workspace checkpoint commentary-003 ok,
byte_identical=true (map sha256 ef836d6b..., same as pass-002).

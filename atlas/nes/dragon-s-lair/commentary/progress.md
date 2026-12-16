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

## Round 3 commentary (2026-12-07) — status: complete (all classified source; pass-003 map)

Input pass-003 (provenance-only change vs pass-002). Round-2 commentary
preserved at analysis/round-2/commentary/ (diff -r identical); fresh baseline
prepared from pass-003; notes/tools carried by bank:address/physical offset
(first regeneration differed only in the 53 split/upgraded region headers).

Scope / changes (notes 65-68):
- L-026: SndCmd64_GotoPattern = song loop (all channels of songs 1-7), natural fetch.
- L-027: Hit_Class28_Table +6 applies in level 0 (fixed backwards note);
  TileHitCounters = per-tile counters of the class-$28 spots (level-0
  drawbridge planks seen counting down; zero = blocked, branch unfetched);
  $0547 wording; bank-6 observed reads ($989F/$9997/$BE9C/$BEC5) vs assumed
  links in header and 05_bankctx.
- Provenance: 39 L-025 regions carry "artificial scenario only" notes; L-026
  region notes its natural run; header explains Observed headers.
- Labels: all 692 L_xxxx + Tbl_E477 renamed (124 hand-chosen, rest systematic
  Routine_Suffix scheme documented in the header); 0 address-only labels left.
- Immediates: 136 lo/hi pointer immediates symbolic (bank-6 rows, hub layout,
  thief/Dirk states, step lists, dagger pieces, option tiles, Hit28 spot
  lists, VramBlockTable, SpriteAttrTables); 24 joypad masks use BTN_*.
- Record labels/notes: TextStrings (19-entry table extent), NameEntryGrid,
  NameEntryCursorOam, ScreenPieceTiles7, option tiles, GoldBigTile,
  OptionsCursorAttrs, LevelDesc0-7, HubWallRows/HubPanelTiles, PpuRowData
  rows, Hit28SpotsLevel0/Other, step lists, DaggerPiecesSet1/2(+Flip),
  BuildLeftoverText (bank-4 region note corrected: consumer found).

Review: 967 scaffold entries reviewed (Code 778, Data 189), 998 units
reviewed; editorial_audit pending (final acceptance).

Remaining editorial (final audit): ~569 systematic local label names; ~150
numeric actor-state immediates (prose-documented); per-record labels inside
ActorStateGraph/ActorFrameRecords/SpritePieceGfx/BgAnimData/sound streams/
CHR blocks/descriptor sublists; 2 commented raw RAM operands.

Verification: commentary verify ok, byte_identical=true (game.asm sha256
10f74f529a714ea8063cc727007869b6ba5a10781358735acd48a02cdfdeb27f);
reading-after.asm refreshed; checkpoint commentary-004 ok, byte_identical=true
(map sha256 e8a953dc..., same as pass-003).

## Round 4 commentary (2026-12-07) — status: complete (all classified source; pass-004 map)

Input pass-004 (L-028 bank-5 split, L-029/L-030 evidence, L-031 provenance
split of 41 regions into 111). Round-3 commentary preserved at
analysis/round-3/commentary/ (diff -r identical); fresh baseline prepared
from pass-004 (1040 scaffold entries); notes/tools carried by bank:address
and physical offset. First regeneration differed from round 3 only in
region headers/.org markers and the bank-5 $8869-$898B split; one region
note (R 84377, old 3-byte window) was retired.

Scope / changes (notes 69-73, generators gen_states/gen_bganim/gen_ramptr/
gen_sound.py):
- L-028: ScoreDigitColumns documented (index 0-4 P1 score, 5-9 gold/lives,
  10-14 P2 score); $8878/$8886 described as unreferenced spot-format
  records (no known reader, not claimed unused); Hit28Spots notes updated.
- L-029: header, 05_bankctx, PlayLevelMusic and LoadLevel cite the natural
  R03A-S1 bank-6 reads for $81E2/$81EA, $8798, $BE93.
- L-031: 71 Observed pieces carry "artificial R03A-S2/S3/S4 only" notes.
- Actor states: 116 numeric operands symbolic (53 root states labelled in
  ActorStateGraph with spawner/type/HP notes; 8 role names such as
  Lvl3BossState, LiftActorState). Svc_SpawnActor push order corrected.
- Background objects: 98 operands of 49 Svc_CreateBgObject calls use 25
  BgAnim_xxxx labels in bank 5.
- RAM block pointers: 25 lo/hi pairs symbolic (Actors, DirkBlock constant,
  BgTileQueue, ObjHitRecords, DaggerSlots, TileUploadBuf, ...).
- Sound: 137 record labels (Song0-8 channel sequences, Pattern00-45,
  Instrument00-22, Sfx00-32).
- Local labels: 179 mechanical names replaced by game/mechanics
  names (NMI, StepAnimation, StartAnimationStep, KillDirk, LevelComplete,
  ThiefEvent, CollectItem item types, UpdateScoreDisplay, ThrowDagger,
  UpdateDaggers, BoxesOverlap, AttributeAddr, DirkCollide, Hit_Class30,
  MainLoop, StepBgObject, DaggersVsObjects, UpdateActor, ComposeActorFrame,
  ObjectHitTest, CheckLevelExit, RevealItem, StepLiftMechanism, LoadLevel).
- Corrections: ThrowDagger slot limit (level 0 = three daggers, level 2 =
  one); dagger sprite set chosen by DaggerSlots+9; LevelDesc note: the
  descriptors' lists are in the fixed bank, $825F-$840F has no known
  consumer.

Review: 1040 scaffold entries reviewed (Code 848, Data 192), 1147 units
reviewed; editorial_audit pending (final acceptance).

Remaining editorial (final audit): 361 systematic local labels (about 160
_If/_Join/_Alt/_Read/_Set/_Call; others exact mechanics); successor
states/animation lists in ActorStateGraph, ActorFrameRecords,
SpritePieceGfx, descriptor-only BgAnim lists, CHR block internals by range;
2 commented raw RAM operands.

Verification: commentary verify ok, byte_identical=true (game.asm sha256
9549b201163452f7514d1496c0f07d4909071775411bc1268ce2e25a63e1dd38);
reading-after.asm refreshed (22457 lines); checkpoint commentary-005 ok,
byte_identical=true (map sha256 365dc240..., same as pass-004).

## Round 5 commentary (2026-12-07) — status: complete (all classified source; pass-005 map)

Input pass-005 (L-032 bank-6 split, L-033 Hit28 realignment, region 2437
split, LevelIntroScreen label). Round-4 commentary preserved at
analysis/round-4/commentary/ (diff -r identical); fresh baseline prepared
(1059 scaffold entries); notes/tools carried by bank:address/physical
offset. Hit28 notes moved to $887A/$8888 (duplicate-label fix); carried
region notes R 84104/84118 rewritten for the 2-byte words.

Scope / changes (notes 74_round5.txt, 75_round5_labels.txt):
- L-034: CollectItem record layout corrected (+5/+6 collect quad, +7
  attribute, +8 kind); RevealItem/InitLevelItems/DrawItemTiles/ItemStates
  aligned; LevelDesc0 "no consumer" paragraph and bank-6 overview replaced;
  Lvl1_StepStripA/Level1ColumnUpdate cite the artificial bank-6 read watch.
- Bank 6 item quad tables (ItemReveal/CollectTiles*) and Lvl1StripRowsA/B
  documented; five unread gaps noted (not claimed unused).
- Hit28SpotsLevel0/Other: [VRAM, X limit] entries, immediates label+2.
- Bank 4: Lvl1StripFrames/ScriptA/B documented, $92E0 gap noted.
- Bank 5 record labels: ItemRecordsL0-L5/Empty, MapRecordsL0-L7 with
  formats and counts.
- 177 local labels renamed (no _If/_Join/_Alt/_Read placeholders left).

Review: 1059 scaffold entries reviewed (Code 848, Data 211), 1158 units
reviewed; editorial_audit pending (final acceptance).

Remaining editorial (final audit): ~210 exact-mechanics local labels;
ActorStateGraph successors/animation lists, ActorFrameRecords,
SpritePieceGfx, descriptor-only BgAnim lists, CHR internals by range;
2 commented raw RAM operands.

Verification: commentary verify ok, byte_identical=true (game.asm sha256
faf80a6ade5ac6421273918ed1c46888a3ae13ee2acc10d17404052b15442fdc);
reading-after.asm refreshed (22705 lines); checkpoint commentary-006 ok,
byte_identical=true (map sha256 efe730a6..., same as pass-005).

## Round 6 commentary (2026-12-07) — status: complete (all classified source; pass-006 map)

Input pass-006 (L-035 evidence text for 25 regions, L-036 natural
two-player provenance; regions 1059 -> 1062). Round-5 commentary preserved
at analysis/round-5/commentary/ (diff -r identical); fresh baseline
prepared (1062 scaffold entries); tools/, progress.md, uncertainties.md
restored. First regeneration differed from round 5 only in the split /
upgraded region headers ($D631/$D642, $DC8E/$DC98/$DCA5, $DCFF, $DD15);
carried labels at $D631/$DC8E unchanged. Regeneration: tools/regen.sh.

Scope / changes (notes 76_round6.txt; generators gen_bganim_desc.py,
gen_state_graph.py, gen_frames.py):
- L-035: MapRecordsL5 doc now states the $A245 finding (scan tests it as a
  type-$FF record, X = $81FF, never matches; artificial read watch only).
- L-036: region notes on the seven split/upgraded regions (natural R05A-S2
  fetches; the Static swap-back and music-on tails explained).
- New labels/docs: LiftStepsLvl2 ($F51E; first pair overlaps LiftSounds and
  is skipped; immediates symbolic), HubExitLo/Hi (entries 4-7 point at code
  $F5B3), CheckpointsL1/L2/L3/L5 ($FEC9-$FF3C, 9-byte records),
  ChrBlockListL0-L7 ($FF4D-$FF61); region note at $FF4D corrected.
- Correction: LoadLevel checkpoint entries are 9 bytes, not 8; the
  ActorStateGraph doc no longer claims a pointer after the $FF of an
  animation list.
- Backlog: all 260 walked actor states and 157 animation lists labelled
  (ActorState_xxxx / ActorAnim_xxxx) with structure notes; all 268 actor
  frame records labelled (DirkFrame_xx / EnemyFrame_xx); the 4 BgAnim lists
  placed only by level descriptors labelled; 13 local labels renamed
  (_AddSignedOffset -> _AddPositiveX/Y..., HighScoreScreen_HighlightRow /
  _SetRowColor).

Review: 1062 scaffold entries reviewed (Code 851, Data 211), 1799 units
reviewed; editorial_audit pending (final acceptance).

Remaining editorial (final audit): ~200 exact-mechanics local labels kept
by convention; SpritePieceGfx records, BgAnimData frame records/tile bytes
and CHR stream internals by range only; 2 commented raw RAM operands.

Verification: commentary verify ok, byte_identical=true (game.asm sha256
ab6efd4577171161ca4eb5960803a595d702048d55ad0c26a4bc2910b2802ec8);
reading-after.asm refreshed (27033 lines); checkpoint commentary-007 ok,
byte_identical=true (map sha256 cc21b124..., same as pass-006).

## Round 7 / final acceptance (2026-12-07) — status: complete; final audit passed (pass-007 map)

Input pass-007 (L-037 evidence/confidence text for regions 3123-3129).
Round-6 commentary preserved at analysis/round-6/commentary/ (diff -r
identical); fresh baseline prepared (1062 entries); tools/, progress.md,
uncertainties.md restored; first regeneration identical to round 6.

Changes (notes 80_final.txt plus edits in existing notes; gen_state_graph.py
walks unrooted states; notes.py/annotate.py gained the `P` operand-symbol tag):
- L-037: region notes $B7C2/$B962 rewritten; ActorState_B07B/B081/B35D/B36B/
  B379 and ActorAnim_B781/B7BA labelled ("Unrooted"); AnimTail_B625;
  ActorStateGraph doc updated (4 uncovered bytes, was 173).
- LiftState block split into fields (LiftSpeed, Class10YRate, LiftBaseY,
  LiftOffsetLimit, Class10YAccum, LiftOffset, LiftSoundIndex); BButtonState
  -> BButtonHeld/GapCount/Level; Hit_Class10_AdjustY doc; StepLiftMechanism
  doc corrected (negative speeds, rising platform).
- ~45 raw RAM addresses in prose replaced by symbols; ClearRam uses
  RamPage3-7; Var0547 (address-named, role unknown). No raw RAM operands left.
- Hit_Class30 doc corrected (BgObjects slot 1/2 mode bytes, not actor slots).
- BgAnimData frame-record/tile-block format and CHR 2bpp tile format documented.
- Local-label suffix convention completed in the file header.

Review: 1062 scaffold entries reviewed, 1808 units reviewed, editorial_audit
reviewed (findings in review.json).

Verification: commentary audit ok (byte_identical, 1062/1808, editorial
true); verify ok (game.asm sha256 c6ee38c0...); reading-after.asm refreshed
(27154 lines); checkpoint final-001 ok byte_identical (map cdcfc3c9... =
pass-007); map validate ok.

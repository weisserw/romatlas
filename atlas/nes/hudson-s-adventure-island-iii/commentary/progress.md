# Commentary progress

## Round 1 (2026-12-18) - complete current-source readability pass

Scope: all 921 code regions (banks 10-15), all data/padding/text/image regions and the 5 unknown
ranges (6 bytes) of checkpoint pass-001. Prepared with `commentary.py prepare` (byte-identical
baseline in before/).

Method: source/game.asm is produced by `python3 analysis/tools/cmt.py build` from the frozen
before/game.asm plus the annotation database commentary/notes/*.txt (00-ram.txt RAM symbols,
01-data-banks.txt data-bank notes, 10.txt-15.txt per-bank routine names, headers, inline notes and
data labels). Edit the notes, then rebuild; do not hand-edit source/game.asm (it is regenerated).
Branch labels without an explicit name are derived from the tested symbol/condition (or loop
action); unresolved RAM stays numeric. Data labels without an explicit name are derived from their
first consumer. Pointer pushes and immediate pointer pairs to labelled code/data are emitted as
`#<Label`/`#>Label`. CPU vectors and resolved jump tables are emitted as `.word` label lists.

Result: 921/921 code regions named (no address-derived names; toolkit naming check passes),
routine purpose comments on all entry routines plus mechanism notes on nontrivial ones,
~190 RAM/register symbols, labelled tables, block notes for every non-code region.
review.json: all 1078 scaffold entries reviewed with summaries/source lines, 921 code units.
editorial_audit remains pending (final acceptance only).

Verification: see commentary/verification.json (byte_identical true at handoff).
Deferred/open: leads L-001..L-009 (analysis/leads.json); uncertainties.md.

## Round 1 resume (worker 2) - readability gate fixes

Scope: whole current source (checkpoint pass-001 unchanged). Gaps measured with the new scanner
`python3 analysis/tools/cgaps.py summary` (subjectless branch labels, continuation blocks without
headers, consumer-named data labels, numeric-suffix names, raw RAM operands); all now 0
(the remaining "autodata" hit is the iNES header label).

- RAM: 60 new symbols (00-ram.txt) so no operand stays numeric; mode-dependent bytes got
  mechanical names with per-mode notes (ModeVarA/B/C, TextBoxRow, SharedEventCounter,
  PauseAllowed, PalettePtr/AttributeShadow shared-use notes). Fixed ROM/PRG-RAM locations
  (LowBankNumber, HighBankNumber, SoundHeaderPointers, DemoRecordBuffer, ZeroPageMinusOne) are
  emitted in a separate block; `jmp $A02A` now reads `jmp TitleHandlers`.
- Branch labels: cmt.py naming now traces the tested value through transfers, joins, compare
  chains and scratch stores, names always-taken branches and multi-condition joins by the target's
  action; the remaining ~200 were named by hand (L directives) - 0 subjectless left.
- Continuation blocks: 188 mid-routine globals renamed where auto-derived and given one-line
  headers (analysis/tools/setlabel.py applies name|comment batches to the notes).
- Data labels: 30 consumer-named tables renamed by content (e.g. AreaIndexBySlot,
  ItemIconPointers, TextMessagePointers; TextMessages corrected to TextBoxRowAddresses); pointer
  high bytes now attach to the low byte's label (EffectSpriteOffsets+9 etc.).
- Numeric-suffix and address-bearing names removed (RunModeZeroInBank10 -> RunTitleMode,
  MapBankTenAtA000 -> MapBankTenUpper, LoadObjectScriptFromBankA000 -> LoadObjectScriptFromUpperBank,
  dedup suffixes such as @StorePpuDataLoop2 -> @ClearPageLoop).
- Consistency: comments that still quoted raw addresses for named RAM were rewritten
  ($058C, $03D1, $0395, $0330, $058D); data-bank header notes corrected (bank byte is read).

Verification: `commentary.py verify` byte_identical=true; reading-after.asm refreshed;
review.json 1078/1078 reviewed, 921 units, editorial_audit pending.

## Round 2 (checkpoint pass-002) - map changed, fresh baseline

- Previous commentary preserved whole under analysis/round-1/commentary/; fresh baseline prepared with
  `commentary.py prepare` (1079 scaffold entries). notes/, progress.md and uncertainties.md carried; the
  notes are keyed by bank:address, so all names/comments carried by physical position. Diff of old vs new
  source differs only at the changed ranges and the renamed symbols below.
- Invalidated (old scaffold entries gone): unknown 98342+1, 114842+1, 117726+1, 131051+2. New: Code
  BankTwelveNull (12:$A016), BankFourteenNull (14:$C08A), AreaScrollUnusedNoHandler (14:$CBCE),
  FixedBankNull (15:$FFDB); unknown 15:$FFDC and 15:$F65E keep explained notes (L-002b/d).
- L-010: SecondBonusRoom* -> BossSkipRoom* (mode 6), BonusArea* -> StageSkipRoom* (mode 8, incl.
  PlaceStageSkipRoomObjects, StageSkipRoomObjectTables, IslandStageSkipRoomObjectLists, Run*Mode); door
  kinds documented in ScriptEnterDoor/DoorDestinationByArea; LeaveBonusRoom notes its shared NO/EXIT role.
- Redirect r001-a incorporated: GameplayIslandClear as natural ending trigger; modes 11/12 have no
  producer (IdleMode, RunModeTwelveInvalid, AdvanceMainMode, MainModeHandlers notes).

Verification: `commentary.py verify` byte_identical=true; reading-after.asm refreshed; review.json
1079/1079 reviewed, 925 units, editorial_audit pending; cgaps.py summary generic=0 cont_no_comment=0
numsuffix=0 rawram=0 (autodata=1 = iNES_header).

## Round 3 (checkpoint pass-003) - map changed, fresh baseline

- Round-2 commentary preserved whole under analysis/round-2/commentary/; fresh baseline prepared with
  `commentary.py prepare` (1079 scaffold entries). notes/, progress.md and uncertainties.md carried by
  physical position (bank:address keys). Source diff vs round 2 touches only the changed/edited ranges.
- Invalidated: scaffold entry 123605+4 (old generic Data note at 15:$E2C5) -> now Code ApplyChrBankRegisters
  (L-012; CHR-only entry into ApplyBankRegisters' loop, labelled ApplyBankRegistersFromX; reachability unknown).
- L-013: $FFE0-$FFF9 labelled as Nintendo internal header (InternalHeaderTitle, InternalPrgChecksum,
  InternalChrChecksum, InternalSizeCodes, InternalBoardType, InternalTitleEncoding, InternalTitleLength,
  InternalLicenseeCode, InternalHeaderChecksum); size/board/licensee meanings tentative.
- L-011: StageSkipRoomFrame documents the area-$0B-only PlayerForm increment on EXIT (@ReturnToStage).
- Boss facts (r002-a): ObjHitPoints/BossState notes (boss areas $18-$1F, HP 20, axe -4, $FE -> sub-state 10);
  GameplayIslandClear cites the observed boss-defeat path.

Verification: `commentary.py verify` byte_identical=true; reading-after.asm refreshed; review.json
1079/1079 reviewed, 926 units, editorial_audit pending; cgaps.py summary generic=0 cont_no_comment=0
numsuffix=0 rawram=0 (autodata=1 = iNES_header). Remaining ranges: none.

## Round 4 (checkpoint pass-004) - map changed, fresh baseline

- Round-3 commentary preserved whole under analysis/round-3/commentary/ (plus leads.before-round4-commentary.json and
  the pre-change cmt.py/review.py copies); fresh baseline prepared with `commentary.py prepare` (1110 scaffold entries).
  notes/, progress.md and uncertainties.md carried by physical position; 1074 scaffold ranges are unchanged.
- Invalidated: the old bank 6-9 generic data entries and 10:$B80B/10:$B81A entries (now 36 new ranges). Each new
  sub-block has a role/format note with stated uncertainty (01-data-banks.txt, 10.txt).
- Label reconciliation (one name per location): cmt.py now lets a D note replace the map label at the same start
  and uses map labels as data labels otherwise; a fixed-location V symbol with a data label of the same name is not
  redefined (SoundHeaderPointers). Header slots got per-slot names: MetaspriteSetPointers (was HighMetaspritePointers;
  map Bank6TablePointers), VramScriptsPtr, VramStringsPtr, BackgroundPaletteSetsPtr, SpritePaletteThreeSetsPtr,
  BackgroundUpperPaletteSetsPtr, LowMetaspriteListsPtr (map Bank7TablePointers), AreaPreviewTablesPtr,
  UpperAreaSpawnListsPtr, ChrChangeSchedulesPtr, LowerAreaSpawnListsPtr (map Bank8TablePointers), LowTypeScriptTablePtr,
  HighTypeScriptTablePtr, SavingStateScriptTablePtr (was ObjectScriptPointers), TitleIntroScriptPtr, TitleLogoScriptPtr.
  StageSkipRoomObjectTables -> StageSkipRoomFixedObjects, IslandStageSkipRoomObjectLists -> StageSkipRoomIslandListPointers
  (map names kept). Operands such as `LowerAreaSpawnListsPtr+4` now read `LowTypeScriptTablePtr`.
- L-014: Slide* -> Swim* (UpdatePlayerSwimMode, MoveSwimmingPlayer, SwimAccelerate*/SwimDecelerate*, ResolveSwimWalls,
  ResolveSwimFloor, SwimBuoyancy, ApplySwimVertical, SwimRiseAccelerate, SwimSinkAccelerate, ...); PlayerForm,
  StageSkipRoomPlacePlayer/Frame, ResolvePlayerFloor, LoadArea and uncertainties.md updated (mechanics certain,
  "underwater" probable).
- Backlog defects fixed: item-select data split (ItemSelectPaletteColours, PreviewChrBankBySlot, PreviewIndexBySlot,
  PreviewAttributePointers, AreaNameTextPointers; PreviewRowTable described; raw `#$c7/#$ad` and `#$a5/#$bb` pointer
  pairs now symbolic), CreditsFinalMessage, MapAreaMarkerPositions, ClearedIslandMarkerPositions, ProjectileArcAltSteps,
  ColumnAttributeMasks/ColumnEntryEightAttributeMasks, ItemSelectAreaSlot formula corrected (IslandIndex * 8 + area),
  one-line role notes on the 39 previously uncommented data tables (handler .word tables left self-describing).
- cgaps.py: map labels count as named; MetaspriteSet0-7 / StageSkipRoomIslandObjects0-2 keep index numbers.

Verification: `commentary.py verify` byte_identical=true; reading-after.asm refreshed; review.json 1110/1110 reviewed,
1052 units (926 code + labelled data), editorial_audit pending; cgaps.py generic=0 cont_no_comment=0 autodata=0
numsuffix=0 rawram=0. Remaining ranges: none.

## Round 5 (checkpoint pass-005) - map changed, fresh baseline

- Round-4 commentary preserved whole under analysis/round-4/commentary/ (plus cmt/review/cgaps .before-round5.py copies and
  leads.before-round5-commentary.json); fresh baseline prepared with `commentary.py prepare` (1194 scaffold entries).
  notes/, progress.md and uncertainties.md carried by physical position; review.json regenerated from them (review.py).
- Invalidated/redone: the old single bank 0-5 layout blocks (now 79 sub-regions) and the bank 8 $801B/$8F33/$9043/$9E3F
  blocks. Every new sub-block has a role/format note: layout header words, screen-map and block-set pointer lists,
  per-tileset palette bits (n bytes) and metatile tiles (16n bytes), screen maps (sizes from area records, not split;
  bank 4 maps 3/4 and bank 5 $9669/$9680 unread), block sets (64-byte blocks of 8x8 metatile ids, exact ends), lone $00
  filler bytes, ItemSelectRleNametableImage (escape $FF, length $022C, runs).
- Label reconciliation: map labels kept for all new sub-blocks; D notes replace them where both exist:
  4:$8022 RleNametableImagePtr -> Bank4BlockSetListPtr (it is the block-set list word; DrawRleNametable takes entry 3),
  8:$8F33 SavingStateObjectScriptPointers -> HitReactionScriptPointers. Code renames: LoadObjectScriptSavingState ->
  LoadHitReactionScript, FarLoadScriptSavingState(Export) -> FarLoadHitReactionScript(Export), SavingStateScriptTablePtr ->
  HitReactionScriptTablePtr; WeaponHitsObject branches named by outcome (@StartHitReaction etc.).
- L-016 notes: spawn-list chain ends $8F2E; IdleObjectScript; high-type table $80-$D7 (88 words); title logo script start
  only; HighTypeObjectScripts ($C8-$D7, $A7); HitReactionScripts entry layout; Type0AObjectScript (tentative effect object).
- L-017: VramScripts entry 6 = $0300 TitleMenuRecord, no static selector, probable leftover (not claimed unused).
- Fixes: BlockSetBase described as 64-byte 8x8 blocks (was "4x4-metatile"); DrawRleNametable comment.
- cgaps.py: banks 0-5 tileset/block-set index numbers accepted like MetaspriteSet0-7.

Verification: `commentary.py verify` byte_identical=true; reading-after.asm refreshed; review.json 1194/1194 reviewed,
1136 units, editorial_audit pending; cgaps.py generic=0 cont_no_comment=0 autodata=0 numsuffix=0 rawram=0.
Remaining ranges: none.

## Round 6 (checkpoint pass-006) - two bytes added to the map, fresh baseline, final acceptance

- Round-5 commentary preserved whole under analysis/round-5/commentary/ (plus cmt/review/cgaps .before-round6.py copies);
  fresh baseline prepared with `commentary.py prepare` (1194 scaffold entries). notes/, progress.md and uncertainties.md
  carried; review.json regenerated by review.py and compared with the round-5 copy by the new analysis/tools/carrycheck.py.
- Map change: 15:$F65E and 15:$FFDC are generic Data by user-authorized Manual fallback (analysis/residual-fallback.md).
  Not proof: meaning unknown, stray RTS vs data unresolved. The map now has no unknown bytes.
- Review: 1168 entries identical to round 5, 2 replaced (the two bytes), 24 with corrected text, 0 dropped.
- Spot review of 40 code and 52 non-code regions (random sample). Fixed: ScoreBcd byte order and the HUD's fixed last digit; sound
  command $F8 (detune flag, and an endless loop for invalid parameters); PrizeFruit reading $BD01,Y; AreaExtraParamTable
  format; AccelerateLeft; ObjectStateNone states; attribute 6-7 wording; SavedScriptTimer slot 0; raw RAM addresses in comments.
- Labels, operands and all other non-comment source lines are identical to round 5.

Verification: `commentary.py verify` and `audit` pass with byte_identical=true; reading-after.asm refreshed; review.json
1194/1194 reviewed, 1136 units, editorial_audit reviewed; cgaps.py summary all zero. Remaining ranges: none.

### Round 6 accuracy pass (banks 10-15)

- Read in full against the instructions: all 926 code regions of banks 10-15 and the RAM notes (00-ram.txt). Unfinished banks: none.
  Data tables only as far as the code uses them; data banks 0-9, object scripts, sound data and CHR were not reread.
- About 225 notes corrected (RAM 21, bank 10 32, 11 32, 12 44, 13 34, 14 33, 15 29). 52 global symbols renamed, e.g. PlayerFormFlags ->
  PlayerFacing, PlayerOnSlope -> PlayerOnBobbingTile, SideAreaDefeatCount -> SideAreaPickupCount, IslandFirstArea -> IslandBossArea.
- This replaces the round-6 statement above that labels are identical to round 5. Instructions, operand values and data are still identical.

Verification: cgaps.py all zero; carrycheck.py bad line refs 0; `commentary.py verify` and `audit` pass, byte_identical=true, 1194/1194
entries, 1136 units; game.asm sha256 f66010d1d742e053b970246c0092898878e3bd3c9a12071ffd52b10a9a4f13d1.

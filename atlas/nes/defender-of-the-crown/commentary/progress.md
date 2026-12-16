# Commentary progress

## Final acceptance (editorial audit, 2026-12-03), checkpoint pass-005

Classification unchanged (maps/current.json = pass-005, 100.00%). Pre-final snapshot of
commentary/ is in analysis/final/commentary-pre-final (untouched). An interrupted earlier
final worker had left ann44_final.txt and gen_notes.py edits without regenerating; this
pass regenerated (gen_notes.py -> ann41, apply.py, review.py), checked and completed it.

Rebuild: `cd commentary/tools; python3 gen_notes.py; python3 apply.py; python3 review.py`,
then `commentary.py audit` (or verify + read). The editorial_audit record lives in
`tools/editorial_audit.json` and is copied into review.json by review.py.

Changes (all by annotation key; source/game.asm is generated):
- PIC_* picture constants and CH_* sound-channel offsets at every call/access site; stage
  comments inside LordTurn, ObjectTick, ConquestMenu; corrected headers of LordTurn,
  MenuActionTable (no longer "tentative"), SndChannelStep (interrupted worker, verified).
- L-021: frame-table extents and leftover-block labels (gen_notes.py L021_EXTENT/BLOCK),
  plus Scene0Frames_A1F2 bounded to 3 entries.
- New stale-copy identifications by ROM byte comparison (gen_notes.py FINAL_BLOCK), 7 labels.
- Wrong boundaries: RowAttrTablesHi/MenuZonesHi now 8/17 bytes, new RowAttrLists and
  MenuZoneLists labels. TerritoryValue -> TerritoryVassals.
- Symbolic MenuBlankRecords / NumberRecord immediates; notes for ~25 previously unexplained
  fixed-bank tables; stale names in comments and the file header fixed; apply.py's generic
  "each is explained at its label" phrase corrected; review.py gives companion tables the
  shared note and region-start labels the region note.

Counts: 1257 labels; review.json 718 scaffold entries + 751 units reviewed; editorial_audit
reviewed. `commentary.py audit`: ok, byte_identical, reviewed_regions 718, reviewed_units 751
(commentary/audit.json; source/game.asm sha256 7bb7c33a...). Reading copy refreshed by audit.
Remaining explained unknowns: commentary/uncertainties.md (final-acceptance section).

## Round 3 commentary (2026-12-03), baseline pass-005

The phase-1 map changed again (pass-003 -> pass-005: 682 -> 718 scaffold rows, 99.86% ->
100.00% classified), so the complete round-2 commentary directory was first copied to
`analysis/round-2/commentary/` (verified identical with `diff -r`), then `commentary/` was
removed and `commentary.py prepare` built a fresh frozen baseline from analysis/state.json =
maps/current.json = maps/pass-005.json (sha256 0201ad25...; 718 scaffold rows). The tools
and annotation files were copied back from the preserved copy and the source regenerated.

### Carry-forward check
All round-1/round-2 annotation keys (bank+CPU address or physical offset) still resolve: the
new `apply.py` key check reports no sub/lbl/@/imm/opnd/cm/noref key off an instruction start.
`gen_notes.py` regenerated ann41_generated.txt identically before the round-3 changes. The
only records invalidated were the 22 round-2 notes for the former unknown ranges
(`blk P:` keys in ann40_round2.txt); they were replaced by ann42_round3.txt. The $F880 fill
note is unchanged.

### Tool changes
- `apply.py`: `noref KEY` (a stale call keeps its raw operand and does not create a label at
  its target, e.g. bank 11 `jsr $D386`); data labels with a length now end their `.incbin`
  at that length, with a note that the rest belongs to the region note (frame tables,
  JoustHitBoxes, MenuTextHi); bit-constant families also cover `cpx/cpy` and `FIRST_*`
  compare constants (`flags CHAR LordCharacter FIRST_NORMAN=$04`); a warning for annotation
  keys that are not instruction starts; `linekeys.json` (source line -> CPU key) for tools.
- `gen_notes.py`: labels every scene frame table (`SceneNFrames_XXXX`, 29 tables, length =
  static max frame + 1 from analysis/redirect/r2-a1/q6-frametables.txt) and describes generic
  residue blocks covered by a table's static extent as the rest of that table.
- `review.py`: also records named data structures as review units.
- New helpers: `showr.py` (print a routine with label keys), `ren2lbl.py` (old label ->
  `lbl KEY` line), `dedup43.py` (moves a rename onto an existing definition).

### Scope covered
- All 36 new/changed round-3 regions (L-015..L-020): names and notes for every one, with
  Unused_* (coherent, unreferenced) vs Stale_* (older-build, cannot work) conventions and
  no reachability claims: SndPlayEffect + SndEffectTable (renamed from SndZeroFill),
  SndOldSquareAlloc, SndDelay, SndEnableApu, Unused_ClearVar3E, Unused_ObjOpTail_D06A..D079,
  Unused_ExtraRts_*/Unused_ReturnFalse_*/Unused_EmptyStub_CE2F, Stale_FarSwordFightTail,
  Stale_SelectBankReturn, Stale_FarCallFragment_F7ED, Stale_Mmc1PrgWriteTail,
  Stale_WaitVblank, Stale_CallFragment_F87B, Stale_LordCalls_B4A2, the bank-13 stale native
  copies, Unused_ShowPicture10, Text_PressButtonToRestart, GatherBattleArmies_NeighbourArmy
  (+_NeighbourScan/_NeighbourFound), and data notes for $D61C, $FFF6, $F799, $F870, the four
  lone $00 bytes and $A2F8-$A31F.
- L-019: all 29 scene frame tables labelled with extents; residue notes updated.
- Round-2 weak spot: all 246 remaining mechanical `<Routine>_Next/_Loop` branch labels were
  renamed (0 left), e.g. SetupLords_PickCharacter/_RelationRow, SndReadNote_SumTiedLengths,
  DrawStatusFrame_SideRow, PointerStep_TryRight, WriteShapeNametable_MergeAttr.
- Older-material defects fixed: the battle-screen icon variables were one vague block
  (BattleIconState, BattleIconA-D) and the RescuePortrait label covered 60 bytes of which
  only 4 are portraits; now IconSlot/IconSide/IconSoldiers/IconKnights/IconCatapults,
  SoldierIconFrame/Shown, KnightIconFrame/Shown, data SoldierIconX/Y, KnightIconX/Y,
  BattleIconShapesLo/Hi/You/Enemy, constants SOLDIERS_PER_ICON etc., RandomTwice ->
  SoldierIconNextFrame, and correct comments for DrawBattleIcons/DrawBattleIcon/
  IconForCount/ResetBattleIcons. ShowTerritoryScene's comment was wrong (now: attack text on
  the player's turn, defence/besieged texts when the player is attacked). NewCampaign's clear
  loop no longer uses BarEmptyTile as its base (CampaignVars). Stale comment references
  fixed (SoundEngineTick/SoundWriteApu -> SndTickTimers/SndTickChannels, BattleLossScale ->
  DefenderLossScale, ObjFrameTable). Headers added for ShowStatusScreen and monthly events
  0-4, 6, 7; FIRST_NORMAN replaces 11 `cmp/cpy #$04` character tests; PointerStep and
  TransferCountStep use BTN_* names for all pad bits.

### Counts
1245 labels (0 `Sub_`/`Indirect_`/mechanical `_Next/_Loop` names), 0 unexplained raw
absolute operands (the remaining raw ones are the documented stale calls and `lda $C286`).
review.json: 718 scaffold entries reviewed with summaries/source lines, 551 units (routines
and named data structures); editorial_audit pending (final acceptance only).

### Verification
`commentary.py verify` after the final apply/review run: ok=true, byte_identical=true
(commentary/verification.json; source/game.asm sha256 9cebce9b...). Reading copy refreshed
with `commentary.py read`: commentary/reading-after.asm (15553 lines). input/game.nes
sha256 unchanged (7d473354...).

### Deferred / unresolved
See uncertainties.md. No deferred readability ranges.

## Round 2 commentary (preserved summary)

The phase-1 map changed between rounds (pass-001 -> pass-003: 489 -> 682 regions,
77.26% -> 99.86% classified), so the complete round-1 commentary directory was
preserved first under `analysis/round-1/commentary/` (verified identical with
`diff -r`), then `commentary.py prepare` built a fresh frozen baseline from
analysis/state.json = maps/current.json = maps/pass-003.json (704 scaffold rows).

### How the source is maintained (unchanged method, extended)
`source/game.asm` is generated by `python3 tools/apply.py` (run inside commentary/tools)
from the frozen `before/game.asm` plus `tools/ann*.txt`. Annotations are keyed by
bank-qualified CPU address or physical offset, which is how round-1 names and comments
were carried forward onto the new baseline (all round-1 keys still resolve; a check
confirms every sub/lbl key lands on an instruction start and every data label is emitted).
Edit the annotation files, rerun apply.py, then `commentary.py verify`. Do not hand-edit
source/game.asm. Round-2 additions:
- `tools/ann40_round2.txt`: hand-written names/notes for round-2 regions, corrections,
  descriptive branch labels, notes for all 361 unknown bytes.
- `tools/ann41_generated.txt`: generated by `tools/gen_notes.py` (static parsers from
  analysis/redirect/r1-a1/tools; ROM read only) — format notes for music blocks, shape-set
  tables/graphics, scene packages and generic data. A `blk` or `data` in ann40 overrides it.
- apply.py directives: `alias` (context name for a reused RAM byte inside an address range),
  `flags` (bit-constant families for and/ora/eor/cmp immediates after a load of the variable),
  `opnd` (whole-operand override, e.g. `a:MusicHeader+4`); automatic `_ReturnCarrySet/Clear`
  suffixes for branch targets that are `sec/clc; rts`.
- `tools/review.py` now copies each data/unknown region's source note into its review summary.
- `tools/ann15_unknown_notes.txt` is emptied (its round-1 notes were stale: $CE94 and $F7F0
  are now classified tables); `tools/lbls.py` lists generated labels by regex.

### Scope covered
All currently classified source plus notes for every unknown byte:
- New round-2 regions: 5 music song blocks (header layout, sequence commands, pattern
  stream format, instruments used), 18 shape sets (table/record format, shared tables of
  sets 1/2/5, 3/4, 6/7, tile-id ranges of each graphics block), 12 scene packages
  (scene number, caller/picture/shape set, header and 14-byte object record layout,
  script/event/switch/frame-table contents, natives used), 19 script natives named and
  explained, ShapeSet0/StepDelays/InstrumentTable, picture 19 (title) with the shared
  set-14 graphics, picture-record slack, every L-013 generic block (fill / non-code /
  scene residue / consumer tables).
- Consumer tables now labelled and used symbolically in operands (21): JoustSkillByRating,
  JoustRerideThreshold, JoustBobOffsets, JoustSkillThresholds, JoustBobPhase, JoustHitBoxes,
  TroopCountThresholds, FighterStrength, LeadershipSkirmishBonus, RaidHealthBySwordplay,
  RaidFoeHealthBySwordplay, SwordRatingByJousting, SwordHealthByRating, AttachOffsetByFrame,
  SwordRandomThresholds, SwordDamage, DiseaseLossByDay, SiegeCastlePicture,
  CatapultHeightZones, BuyArmyCosts/BuyArmyGarrisonOffsets, BattleHitChance,
  BattleHitLosses, LeadershipLossBonus; `MusicHeader` for SndInitSong's $8000 reads;
  InstrumentTable address in SndPlayNote as `<InstrumentTable`/`>InstrumentTable`.
  No raw absolute operand remains except the documented `lda $C286` oddity.
- Round-1 weak spots: battle formulas (BattleRound, RandomLossA/B, Siege ammunition,
  catapult breach, skirmish conversion, sword damage/parry, tournament outcomes, computer
  lord AI in LordTurn, monthly event selection, EndingScore) are now explained where they
  live; bit constants OBJF_*, BTN_*, TERR_*/LORD_NONE replace 100+ immediates; mechanical
  `_Next/_Loop` labels reduced from 573 (round 1) to 246, renaming every branch in
  Tournament, Raid/RaidFight, Siege, BuyArmy, ConquestMenu/MoveArmy, AttackTerritory,
  OccupyTerritory/ClaimTerritory, BattleRound, LordTurn, PlayerTurn, ObjectTick,
  ObjOp5A_Face, SndChannelStep, SndPlayNote, EndOfTurnUpdate, sword/skirmish routines.

### Names and interpretations changed (all carried by key, not by text edit of source)
- TerritoryFlag57A -> TerritoryCatapults (redirect correction).
- FieldBattle_Next -> OccupyTerritory (+ ClaimTerritory entry); FieldBattle -> BattleEndPause
  (it only animates the battle screen for 150 frames; the battle loop is in AttackTerritory).
- BattleSoldiers/Knights/Catapults -> DefenderSoldiers/..., EnemySoldiers/... ->
  AttackerSoldiers/... (GatherBattleArmies loads CurrentLord's army into $D3-$D5 and the
  attacked territory's garrison into $CF-$D1; round-1 comments had the sides reversed);
  BattleLosses/BattleLossesB -> DefenderLosses/AttackerLosses.
- EventTerritory ($0633) -> DefenderLossScale (never used by events; 8 for an attack, 1 +
  wall breaches after a siege). TournamentsHeld ($0648) -> RescueRaid (kidnapping rescue
  flag). ExitFlag62B -> RobinHoodHelping, Counter62C -> RobinHoodHelpLeft, Var631 ->
  BattleOffscreen. TournamentTerritory -> TournamentForLand, TournamentPrize ->
  OpponentStakeTerritory, BestFreeTerritory -> PlayerStakeTerritory,
  Tournament_JoustWon -> Tournament_Lost (SceneResult 2 of the duel is a loss).
- Context aliases in Siege: SiegeDaysLeft ($CB), CatapultShotZone ($EB); new RAM
  SiegeShotType $066C, SkirmishLane/SkirmishBonusP/E $0681-$0683.
- BattleSkirmish: the winner (not the loser) keeps converted survivors. SwordFight: mode A
  is the joust result (reduces the opponent's or the player's health), not "stronger column".
- Picture 19 = title picture (GameFlow `lda #$13`); GameMain note no longer claims the game
  flow is untraced. SndZeroFill: probably a blanked sound-effect table ($F8F0 routine).
- Event8 -> Event8_NightRaid; TERR bit 6 = a lord's own castle (raid target, drawn with
  his castle shape).

### Counts
369 routine/entry labels, 684 branch labels (246 still mechanical `<Routine>_Next/_Loop`,
all scoped to their routine, mostly in short helpers, SetupLords, FieldBattleScreen,
sound timers and draw routines), 111 data labels, ~324 RAM/constant equates.
review.json: 704 scaffold entries reviewed with summaries/source locations, 369 routine
units; editorial_audit pending (final acceptance only).

### Verification
`commentary.py verify`: ok=true, byte_identical=true (commentary/verification.json,
source sha256 1922183b...). Reading copy refreshed: commentary/reading-after.asm.

### Deferred / unresolved
See uncertainties.md. No deferred readability ranges.

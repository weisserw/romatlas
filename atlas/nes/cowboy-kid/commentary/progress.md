# Commentary progress

Prepared verified baseline (commentary/before, baseline.json == maps/pass-001.json).

## Method (round 1)
source/game.asm is generated from before/game.asm by tools/annot.py using notes/*.txt
(ram.txt = RAM/constants/object-field symbols with `stride` layouts; bankNN*.txt = per-bank
labels/comments; banks.txt = bank banners; done_banks.json = banks marked reviewed in
review.json by `annot.py review`).  Only labels, symbolic operands (same value and
explicit width) and comments are added; bytes never change.  Edit notes, then
`python3 tools/annot.py build`, `python3 tools/annot.py review`, and
`python3 /root/romatlas/scripts/commentary.py verify|read <workspace>`.
Do not hand-edit source/game.asm.  `annot.py cview BANK START END` gives a compact
reading listing with current symbols.

## Round 1 status: INCOMPLETE (context budget)
- Whole-source mechanical layer: all control-flow targets and code-read ROM tables are
  labelled (bank-qualified placeholders where unnamed; local labels inherit the
  enclosing named routine), hardware/MMC3/RAM/object-field operands symbolic everywhere,
  JV_/JT_ entry names, bank banners, data-region role notes and UNKNOWN boundary notes.
- Routine-level naming/explanations complete for PRG banks 22, 24, 25, 26, 27, 28, 29,
  30, 31 and bank 23 $A000-$A800.
- Remaining (exact): PRG bank 10 (phys 81936..90127), 12 (98320..106511), 16
  (131088..139279), 17 (139280..147471), 18 (147472..155663), 19 (155664..163855),
  20 JMP stub (163856..172047 region), 21 (172048..180239), bank 23 $A801-$BFFF
  (phys 190465..196623; boss movement-script command handlers $A801-$AC7D are reached via
  a command table and are still unlabelled blocks, later routines partly named).
- Within completed banks many local branch labels are still `<Routine>_<addr>` forms;
  meaningful loops/branches have names where they clarify control flow.
- review.json: 1049 units; scaffold entries in completed banks marked reviewed; others pending.
  editorial_audit pending.

## Names/interpretations changed during the round
- $D27B/$C0AE is SelectSpriteChrPair (CHR R0/R1), not a PRG pair select (lead L007).
- $00C1/$00C3/$00D1 renamed from climbing to jump state (A-button jump, sound $0E).
- $0586 entity field is a movement-script number (Ent_MoveScript), though
  Stage7EntityScroll borrows into it like a Y high byte.
- Enemy slots reuse player fields (Obj_DpadOrType = enemy type, Obj_Weapon = AI phase).

## Verification (latest)
- `commentary.py verify`: ok true, byte_identical true; source game.asm sha256
  41ab3244c893f3912d04facef06799fefa129fa128419005a626f0efb6a0eb73 (continuation session).
- Reading copy refreshed: commentary/reading-after.asm.

## Continuation session
- Banks 10, 12, 16-21 and 23 $A801+ finished; review.json 1451 units (done_banks 10, 12, 16-31).
- annot.py additions: `?` UNKNOWN notes, `$` bank-local RAM aliases, describe_locals (role
  names for inherited branch labels, <Reader>Data names for remaining TblNN_ tables).
- Names changed: CameraTarget -> BgChrAnim, ScriptedScrollActive -> BgChrAnimActive,
  EvtCmd_E1_ScriptedScroll -> EvtCmd_E1_BgChrAnim.

## Round 2 (checkpoint pass-002)
- maps/current.json changed (pass-002: 100% classified).  Entire round-1 commentary preserved
  at analysis/round-01/commentary/ (moved intact); fresh baseline prepared with
  `commentary.py prepare` (before/, baseline.json == maps/pass-002.json, byte-identical).
- Carried forward by physical address: notes/ (all names/comments), tools/annot.py,
  uncertainties.md, questions.md, this progress file.  Source regenerated with annot.py from
  the new before/; every carried label/comment re-placed at an instruction/data start
  (build checks this).  review.json rebuilt by `annot.py review` on the new scaffold
  (round-1 summaries were generated, so no hand prose was lost).
- New code (40 regions, ~1010 B): all named and explained, e.g. MusicCmd81_VolumeUp,
  MusicCmd82_VolumeDown, MusicCmd8F_DropRepeat, SfxCmd2_VolumeAdd, SfxCmd7_WaitAdd,
  HideSprites..ShowLeftColumn, NametableAddrToPixel, DisableNmi, FillUploadBufferFF,
  CopyToUploadBuffer, MergeAttributeRect, WriteTileAtAlt, ClearScreen0, FarCall12,
  SetObjFlipFromFrame (+ copies B18/B19/B23), StageClearToArea40, ApplyDirDisplacement
  (+ DirDisplacement table), DelayLoopB23, PickRandomWalkLength, CellsBothClass3x,
  SnapObjYToCell, NudgeObjBackward/Forward, ObjScreenToWorld, EvtGotoPageExit8,
  StartSpriteFrameOdd; unreachable fragments named *_Unreached / described.
- New data: curated notes for consumer-proven extents (TriggerBoxes tail, GalleryPositions/
  WalkerPositions tails, RewardByEntry tail, pair-9 header words/pointer table, card-table
  graphics, -4 progression continuations, pair-$0E far-call words 66-72, 18:$992F pad byte);
  remaining new ranges carry the generic-data note.  Map process text (proposal ids) is no
  longer copied into the source.
- annot.py changes: `?` notes also curate data-region notes; map comments of pass-002
  regions suppressed; describe_locals no longer names jmp/rts trampolines "Loop", writes
  Set<Var>To<value>, uses _N disambiguators, and drops the routine-name echo in Load/Check
  names; review() marks header/CHR and data-only banks reviewed with their notes.
- Names/interpretations changed: Var06F4 -> StagesCleared; bank 31 $F15F CheckAllPlayersOut
  -> CheckStageTimeUp (tests the timer digits; calls JT_GameOver); StageTimerDigits are m:ss;
  $07EE -> ExitFreeze; JumpStageMachine and UpdateEnemies locals hand-named.

## Round 3 (checkpoint pass-003)
- pass-003 differs from pass-002 only in the evidence text of 238 Static code regions.  The
  source was the same: generated game.asm was identical, and so was before/game.asm.
  commentary.py has no rebase command, so the round-2 commentary was moved intact to
  analysis/round-02/commentary/ and `commentary.py prepare` made a fresh byte-identical baseline.
  notes/, tools/annot.py, uncertainties.md, progress.md and review.json were carried over.
  review.json kept all review credit; only its phase1 metadata was refreshed (238 entries).
  The rebuilt source matched round 2 exactly before the edits below.
- L012 facts applied:
  - $0139 -> FramePhase (UpdatePlayers steps it 0..3; bit 0 splits the enemy AI between slot $40 and the
    other slots).
  - ItemCount -> KeyCount, GiveItemLevel/TakeItemLevel -> GiveKey/UseKey (locked exits need a key).
  - CheckStageTimeUp -> JT_GameOver confirmed.
  - AreaEnterKind7 rewritten: kind 7 = boss arena; stage-8 scripts $0A (pitfall) or $0B (Boss8) by
    SeqTimer bit 4.
  - AreaA8ExitCheck, PlayerPastA8Gate and PushPlayerThroughGate are described.
  - BossFightCleared ending path; EntrySpecialSetup_EntryFE and _AreaAC (ending/credits).
  - EvtCmd_F9 sets the stage-8 pitfall-off bit; PauseFlag values; SeqTimer's area flag use.
  - New data labels: Stage8EventScriptPtrs (17:$A9EB, 16 words) and Stage8EventScripts (17:$AA0B),
    with curated notes for the regions around them.
- L011 facts: StageExitTables/StageExitTablesHi (29:$AF2B, formerly SetStageExitTableData/2). The
  format is documented, along with the boss-arena entries $3D/$52/$68/$BA.
- Consistency fixes:
  - AreaSoundA -> AreaEventScript (it is the event script id).
  - ReadAreaHeaderSound -> ReadAreaEventAndSpawnList.
  - LookupSoundPointerB -> LookupTextScriptPtr.
  - Stale CutsceneScriptPtr comment fixed.
  - Bank-29 $AE6A region note corrected (the $8133/$8138 reads are of StageExitTables).
- Q4/Q5 are marked resolved in notes/questions.md, and the uncertainties are updated.
- Verification: byte-identical.  The final audit result is in audit.json.

## Round 4 (checkpoint pass-004)
- pass-004 split already-classified Data in banks 3, 16 and 17 (L014: stage-3/4/5/8 event-script
  pointer tables, script blocks and text-table starts; regions 13/1856/1857/1887 absorbed) and
  added L015 evidence notes to 6 Code regions (no source change).  The round-3 commentary was
  moved intact to analysis/round-03/commentary/ (no collision with the round-3 research files
  there); `commentary.py prepare` made a fresh byte-identical baseline (1894 regions).
  notes/, tools/annot.py, uncertainties.md and this file were carried; review.json was rebuilt
  by `annot.py review` on the new scaffold.  Compared with round 3, every same-range entry kept
  its status/summary/units except the 15 entries touched by this round's renames.
- annot.py: map comments of Round-4 regions are suppressed like Round-2 ones (the `?` notes
  replace them); TextScriptPtrs units cover only the established first word.
- New data labels with notes: Stage3/4/5/8EventScriptPtrs, Stage3/4/5/8EventScripts,
  Stage3/4/5/8TextScriptPtrs (new notes/bank03.txt; bank 2/3 banners updated).  The bank-17
  "script ends not established" notes ($AA83/$AAA7) were removed.
- L015 applied (each claim checked in code and ROM tables):
  - AreaRecordPtr -> ExitRecordPtr ($D3): only FindExitRecordsForPage/SearchAreaExit write it;
    ReadAreaEventAndSpawnList reads bytes 4/5 of the exit record used to enter.  SearchAreaExit
    documents the 6-byte record layout.
  - EvtCmd_DE_Set06AC -> EvtCmd_DE_StartBossPhase.
  - AreaEnterKind7: other stages keep exit-record byte 4; stage-5 tent trigger (record $B741 ->
    script $0D -> chain $0F -> EvtCmd_DE).  Local labels _Stage3/_Stage1 -> _Stage4/_Stage2
    (1-based like the data labels).
  - Stage-8 pitfall-off chain on Stage8EventScripts (entries $B9/$BD -> script 9 ->
    EvtCmd_DB box -> EvtCmd_F9 00 10); Kind8Stage0 noted as shared by StageNumber 0/6/7.
  - LookupEventScriptPtr/LookupTextScriptPtr comments refreshed (stale $04DB/$04DC).
- uncertainties.md: Round 4 section; the tent and pitfall items are marked resolved.

## Round 5 (checkpoint pass-005)
- pass-005 split already-classified Data in banks 3/16/17 (L016: exact text pointer tables and
  message-string blocks).  The round-4 commentary was moved intact to
  analysis/round-04/commentary/ (the subpath did not exist).  `commentary.py prepare` made a
  fresh byte-identical baseline (1903 regions).  notes/, tools/annot.py, uncertainties.md and this
  file were carried over.  review.json was rebuilt by `annot.py review`.  Every same-range entry
  kept its status, summary and units, except 4 code entries whose header text was edited this
  round (SearchAreaExit, ExecuteEventCommand, LookupTextScriptPtr).
- annot.py: map comments of L016 regions are suppressed (curated notes replace them).  The
  units for text tables/strings now span their whole region.
- New labels with format notes:
  - Stage3/4/5/8TextScriptPtrs are now exact at 30/17/28/27 words.
  - Stage3/4/8TextStrings, plus Stage5TextStrings and Stage5TextStringsPart2 across the
    bank-16/17 seam.
  - SharedTextString (16:$99D3).
  - Notes for the bank-3 $FF tail and the generic remainders at 16:$9429/$99DF and
    17:$A2EE/$AE35.
  - Bank 3/16/17 banners updated.
- RAM $04E2 -> MessageId.  ExecuteEventCommand stores script bytes < $D0 in it; the label
  ExecuteEventCommand_StoreRam04E2 is now _StoreMessageId.  The ExecuteEventCommand header no
  longer calls these bytes actor/sound commands.
- SearchAreaExit and ExitSearchMode document the 4-byte mode: entry mode 2, and bytes 4/5 are
  not read.
- Both uncertainties.md open items are marked resolved (Round 5 section).

## Round 6 (checkpoint pass-006)
- pass-006 applied L017 (annotation only): exact event-script/text tables of ObjectPairTable
  entries 0, 1, 5, 6, 8, 9, 10 and 11.  The round-5 commentary was moved intact to
  analysis/round-05/commentary/ (the subpath did not exist; analysis/round-05/tools/ untouched).
  `commentary.py prepare` made a fresh byte-identical baseline (1928 regions).  notes/,
  tools/annot.py, uncertainties.md and this file were carried; review.json was rebuilt by
  `annot.py review` (1893 same-range entries unchanged except 3 touched by this round's edits).
- annot.py: map comments of Round-6 regions are suppressed (curated notes replace them); text
  units now end exactly at their region end (StageMapTextListsHi no longer overruns).
- New labels with notes: Stage1/2/6 EventScriptPtrs, EventScripts, TextScriptPtrs, TextStrings
  (Stage1TextStrings/Stage1TextStringsPart2), Stage7EventScriptPtrs/Stage7EventScripts,
  Entry9*/Entry10* (bank 17), Interior* (new notes/bank15.txt), StageMapTextListData,
  StageMapTextPtrs, StageMapTexts (bank 12).  SharedTextString -> Stage1Msg03_SharedText.
  EvtCmd_D6_PickActorByEntryData -> EntryActorMsgIds.  PlayersSelectButtons_Loop ->
  PlayersSelectButtons_ShopJump14.  DrawStageMapText uses #</#>StageMapTextPtrs.
- Interpreter comments rewritten from code: RunEventScript, EvtCmd_DF/E7/E8/FA/D6,
  PlayersSelectButtons, LookupEventScriptPtr/LookupTextScriptPtr, SelectObjectDataPair and
  ObjectPairTable (entry selection).  "ExecuteEventScript" (no such routine) -> RunEventScript.
  ExitSearchMode note corrected: F2 occurs in stage-6 and interior scripts.
- Banners of banks 12, 15, 16, 17 updated; uncertainties.md Round 6 section; questions.md.

## Round 7 (checkpoint pass-006, no new checkpoint)
- No re-preparation: commentary stays on pass-006.  Lead L018 applied through notes/ and
  `annot.py build`/`review`; each claim was checked in code (and the $BA50/$B8DD list bytes against
  the ROM) before writing it.
- Rewritten: ExitSearchMode symbol (byte 1 of the entry record, 1-based fixed list selector),
  LoadEntryRecord, SearchAreaExit (skip conditions; stride 4 / mode 2 on its own path),
  FindExitRecordsForPage (two row tables, other-slot state check, Z-flag result), new
  EvtCmd_F2_TakeExit header (first record, ignores failure, mode 1, reads the next two bytes;
  artificial-run observations labelled), StageExitTables, ReadAreaEventAndSpawnList.
- uncertainties.md: round-5 bytes-4/5 item superseded, round-6 F2 item closed, Round 7 section.
- review.json: 16 entries re-reviewed (summaries changed by the edits); others differ only in
  source line numbers.  editorial_audit notes updated for round 7.
- Verification: verify byte_identical; reading copy refreshed; audit ok (1928 regions, 2521 units,
  editorial_audit true).

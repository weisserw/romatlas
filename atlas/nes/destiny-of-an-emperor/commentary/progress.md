# Commentary progress

## Round 1 (2026-12-03) - status INTERRUPTED (context budget)

Scope: whole current source (maps pass-001 baseline, 1616 scaffold entries).
- Built with analysis/scratch-tools/commentary/annotate.py from before/game.asm plus the
  annotation database ann_*.py (round-1 bootstrap only; from now on edit source/ directly).
- Every code routine (418 entries, banks 8/13/14/15 + reset stubs) has a descriptive or
  explicitly address-based name and a header comment; inline jump-table handlers and
  indirect entries are labelled; branch targets use routine-derived _Loop/_Skip/_Return names;
  key kernel instructions carry inline notes.
- RAM (zero page, $0200-$07FF, cartridge RAM $6000-$67FF) and PPU/APU registers are symbolic.
- Inline arguments: 172 data regions after inline-argument JSRs are emitted as .word message
  numbers / pointers / jump tables (labels) or as noted RAM-code blocks.
- Every data block and unknown range carries a role/boundary note.
- review.json: all scaffold entries status=reviewed with source lines; 988 routine units.
  editorial_audit pending.

Verification: commentary/verification.json (byte_identical true). Reading copy refreshed.

Remaining (control-flow commentary inside large routines; headers exist, internals are
mechanically labelled only) - physical ranges:
- bank 14: 235375..236263 (Battle_ComputeDamage), 236413..237371 (battle setup after $9B6D),
  237412..238919 (Battle_MainLoop), 243000..243486 (Battle_AwardExperience),
  243806..244836 (Member_RefreshStats)
- bank 8: 131091..131653 (SoundCommand), 131653..132382 (Snd_Update), 132878..133097
  (Snd_MusicReadEvent)
- bank 13: 216158..216456 (Title_NewGame), 217801..220298 (SaveMenu_Confirm region)

## Round 1, resume 2 (2026-12-03) - status COMPLETE (assigned scope)

Edited commentary/source/game.asm directly (annotate.py NOT rerun); edit specs and helpers in
analysis/scratch-tools/commentary/resume2/ (apply.py, s_*.py, labels.py, update_review.py).
- Control-flow commentary + meaningful branch labels for every remaining range:
  bank 8 131091..132382, 132878..133097 (SoundCommand, Snd_Update, new Snd_ChannelOutput,
  Snd_ResetChannelTimer, Snd_MusicReadEvent); bank 13 216158..216456 (Title_NewGame,
  Title_EraseSave, Title_CopySave), 217801..220298 (NameEntry_PressKey, NewGame_InitWorld,
  Screen_FlashThenDissolve); bank 14 235375..236263 (Battle_ComputeDamage), 236413..237371
  (Battle_Start + command phase), 237412..238919 (slide-in, retreat, round execution, victory,
  recruiting), 243000..243486 (Party_CheckLevelUp), 243806..244836 (tactic points,
  Battle_ExecuteTactic, Battle_ExitToField).
- Corrected names/interpretations: SndPriority nibbles were swapped; $FF stops music only;
  Snd_CallSequenceHandler -> Snd_RetriggerNote, Snd_JumpVector -> Snd_InlineJumpTable,
  Snd_MusicEnd -> Snd_SetNoteTimer, MusCmd_Jump -> MusCmd_SetPeriodTable, Mus/SfxCmd SetDuty and
  SetVolume were swapped; channel record layout documented. SaveMenu_* -> NameEntry_* (it is the
  name entry grid); Entry_D_8CA9/8D01 -> Title_EraseSave/Title_CopySave; Battle_MainLoop ->
  Battle_SlideInCombatants (the old body is split into named phases); Battle_AwardExperience ->
  Party_CheckLevelUp; Member_RefreshStats -> Member_ComputeTacticPoints (+ Battle_ExecuteTactic);
  Battle_IsEnemy -> Combatant_MaxStat01; Battle_RollHit -> Battle_BuildTurnOrder;
  Battle_ComputeStrength -> Battle_AIChooseTactic; Battle_SideCheck -> Battle_NextTarget.
  RAM: Flag7A -> BattleSide, BattleMusicArg -> BattleId, new BattleSurprise/BattleRound/
  BattleTurn ($74/$7D/$7E), CombatantEffects -> TacticLists ($65A0), Sub/Add24InlineY argument
  CombatantStatA+9 -> MemberSoldiers (same value).
- Sweep: generic labels renamed in SetupBattle, Battle_ExecuteAttack, Battle_ChooseEnemyActions,
  Battle_AIChooseTactic, Battle_WaitAnimations, Battle_End, Battle_ComputeReward,
  Title_SaveSelect/Title_Continue, Sfx/MusCmd loops.
- review.json: scaffold untouched; source lines refreshed; unit names follow renames; spanning
  units split at the new phase labels (998 units); 0 pending entries/units; editorial_audit
  still pending (final acceptance only).
- Verification: commentary verify byte_identical true after the last edit; reading copy refreshed.
- Remaining editorial gap (not blocking this scope): ~760 routine-prefixed _Skip/_Loop/_Return
  labels inside previously reviewed routines (kernel, field, items, window code) that carry
  headers but mechanical branch names; candidates for final editorial cleanup.

## Resume 3 (2026-12-03)
- Generic `_Skip/_Loop/_Return/_Done` labels 771 -> 41 (single exit labels only); routine renames
  and comment fixes listed in analysis/handoffs/round-001-commentary.md (Resume 3).
- review.json unit names/summaries/source lines follow renames; verify byte_identical true;
  reading copy refreshed.

# Round 2 (2026-12-04) - re-baseline on pass-002

- Previous commentary preserved verbatim under analysis/round-1/commentary/ (plus its scratch
  tools under analysis/round-1/scratch-tools-commentary/); fresh baseline prepared from pass-002
  (2240 scaffold entries).
- Carry (analysis/scratch-tools/commentary-r2/carry.py): 1266 regions with identical physical
  ranges took their round-1 commented blocks; 974 new blocks (formerly unknown ranges, the split
  of region 451 at 0x35742, 6 residual unknown ranges) came from the pass-002 listing.
- Mechanical passes: operand symbolisation (labels, RAM/HW equates, closest-base fix for
  overlapping arrays), inline .word arguments (messages with decoded text, pointers, Gold/Food,
  FarCallReturn resume words as Label-1), decoded listings for all 59 RAM-executed blocks and
  their continuation parts, sound command jump tables as .word lists.
- New code named and documented: bank 7 prologue (Prologue_*) and ending/credits (Ending_*);
  bank 8 SfxCmd_Wait/SetEnvelope, MusCmd_SetTempo/EndTrack; bank 13 event library
  (Event_RecruitGeneral, SetEventFlag/ClearEventFlag, Npc_WalkUntil, Party_TakeItem,
  Event_CastleOfficial, ...) and ~150 event/NPC-setup scripts ($A000-$B4B9); bank 14 search
  outcomes and Inventory_AddItem, shop (Shop_*), inn (Inn_*), food merchant (Rations_Buy),
  reserve office (Reserve_*), army status screen, victory rewards (Battle_Award*), battle intro
  speeches (Battle_ShowIntro), the thunder counter code, entrance/exit warps; fixed-bank gaps
  (Task_Stop/EndCurrent, ShowScreen, WriteVramListDirect, PlayErrorSound, Script_* bank-13
  helpers, RandomizeAmount, PrintItemPrice, MarkGeneralsInline, ...).
- Renames from new evidence: EncounterRate/EncounterChance/EncounterStepCounter ->
  FoodStepInterval/FoodPerInterval/FoodStepCounter, Battle_ComputeReward -> Party_ComputeFoodUse,
  Var607E -> LiuBeiCastle, StatusField_9222/923E/Numbers -> StatusField_Money/Food/Exp,
  TitleField_90A0 -> TitleField_PrintDigitPadded, Entry_E_84B0/8634/B70E -> PartyWindow_/
  ItemWindow_/TacticWindow_ callbacks, Entry_F_D559 -> Text_PrintNameOfSlotB, Battle_AE04/AE1B
  -> Battle_ComputeTacticPointsLeft/ReleaseReservedPoints, CallBank13_* / JumpBank7_9143 ->
  CallEventRecruitGeneral / CallEventStruckByThunder / JumpBank7Prologue, JumpTable_xxxxx ->
  TitleMenuTable/ItemCommandTable/ItemEffectTable/TextControlCodeTable/FieldCommandTable/
  FieldStepPhaseTable. New RAM symbols: Gold, Food, Experience, PartyLevel, MemberMaxSoldiers,
  ReserveGenerals, LiuBeiMoveTarget, MapNpcFlags2, TacticPoint*, WarpRecordFlags, MapEnterFlag,
  VramListPtr, prologue/ending locals.
- Data: every new data block has a role/format comment (templates per structure in
  datatpl.py: map blocks, warp tables, sound data, tilesets, world table, font, message
  pointers/text, items, tactics, dictionaries, generals, NPC lists, triggers, consumer tables);
  227 old "consumer/format not yet resolved" notes replaced; 31 "indexed loads" notes now name
  their reading routines. The 16 unknown bytes carry explicit notes (lead L020).
- review.json rebuilt (build_review2.py): 2240 entries reviewed, 1621 units; editorial_audit
  pending.
- Verification: commentary verify ok, byte_identical true (game.asm sha256 6a18e895...);
  reading-after.asm refreshed.

## Round 3 (2026-12-04) - checkpoint pass-003, final editorial acceptance - status COMPLETE

- Maps changed (pass-002 -> pass-003: the 16 formerly unknown bytes became generic Data regions
  2235-2240), so the entire round-2 commentary was preserved under analysis/round-2/commentary/
  (scratch tools copied to analysis/round-2/scratch-tools-commentary/) and a fresh byte-identical
  baseline was prepared (2240 scaffold entries).
- Carry (analysis/scratch-tools/commentary-r3/carry3.py): 2234 regions with identical physical
  ranges took their round-2 blocks; 6 new Data blocks (the L020 filler bytes) got filler notes.
  review.json rebuilt by build_review3.py (status/summary/units carried by range, source lines
  remapped through a line diff); 6 new entries reviewed.
- Editorial pass (sym3.py, msgfix3.py, fixsum3.py + targeted edits): see
  commentary/editorial-audit.md. Renames: Var87 -> FieldDir, Flag71 -> ReorderCount,
  ObjField5A -> ObjAnimTimer, BattleVarA9 -> UnreadVarA9, EventFlag6575 -> MapStateFlags+5,
  OpenWindow01/02 -> OpenMessageWindow/OpenSelectionWindow, WaitAnyButtonThenF1BE ->
  WaitAnyButtonThenAfterCommand, NewGame_InitWorld_Copy60xx -> ..._CopyPartyOrder/Status/
  Members/SaveRecord/Inventory. New symbols: BattleCommand/MenuChoice/Target/TurnList/ActionId,
  TacticPointsSpent, Mmc1Control/ChrBank0/ChrBank1/PrgBank, GeneralPtrHi, ItemPtrHi,
  WordPtrLo/Hi_Bank12/13, WindowDescPtrLo/Hi, PortraitFrameVramList, PortraitVramAddr,
  PaletteSetPtrLo/Hi, ShopListPtrLo/Hi, SlotBitMask(Inv), PowersOfTen (151 operands).
  Character map corrected ($2C q, $63 '.', $7A '!'); 61 message comments changed.
- Verification: commentary verify ok, byte_identical true after every batch; final audit
  result in commentary/audit.json.

## Round 3 resume - final editorial (2026-12-06) - status COMPLETE

- Checkpoint pass-003 unchanged (map/state 3c0aebbe...6711d), so the existing commentary was
  resumed; no new baseline.
- L021 resolved: new decoder analysis/scratch-tools/commentary-r3/text4.py ($EA ', ', $EB '. ',
  $EC final '.' + end, no heuristic spacing), applied by msgfix4.py: 281 message comments, 189
  changed. Header, MessageText_Bank10 and Text_BuildLine notes updated.
- L009 (still deferred for computed sources): 10 constant CHR upload extents documented on the
  tile-data blocks; reset-stub/trailer dual use (CHR $1FD8-$1FFF) noted for banks 2 and 9 and at
  the two upload sites; stale "no reader" notes fixed for the bank-9 $BC00/$BFA8 fills and $BE00 tiles.
- Field_Talk header: no-NPC path seen in play.
- review.json: source lines remapped (remap_final.py), 14 region + 5 unit summaries updated.
- Verification: `commentary audit` ok, byte_identical true, 2240/2240 regions, 1621/1621 units,
  editorial_audit true. game.asm sha256 6d3bf4f4...237b8a; reading-after.asm 871cc87f...feb35.

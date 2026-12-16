# Round 1 commentary handoff

**Status: INTERRUPTED** (context budget). Routine/data-level readability is in place for all
classified source; control-flow commentary inside the large routines listed below remains.
Resume this same commentary phase (maps unchanged; baseline pass-001).

## Artifacts
- Source: commentary/source/game.asm (ca65; layout.cfg, image.nes local)
- Verification: commentary/verification.json - ok, byte_identical true (fresh run this round)
- Reading copy: commentary/reading-after.asm (refreshed); frozen: commentary/reading-before.asm
- Inventory: commentary/review.json (1616 scaffold entries; 988 routine units; 156 entries /
  163 units pending = the ranges below; editorial_audit pending)
- Notes: commentary/progress.md, commentary/uncertainties.md
- Bootstrap tooling (local scratch): analysis/scratch-tools/commentary/ (annotate.py +
  ann_*.py annotation DB, build_review.py, dense.py/dump.py/summ.py readers). annotate.py
  regenerates source/ from before/; use it only before any hand edits to source/.

## Scope covered
- Fixed bank 15 ($C000-$FFFF): kernel fully named and documented - cooperative TaskScheduler/
  WaitFrame, Nmi (OAM DMA, VRAM queue, palette, raster/split effects, sound feed), Reset, MMC1
  SetBank protocol, inline-argument helpers, math (Multiply24, Divide24, NumberToDecimal), joypad,
  RNG (NextRandom), CHR upload/streaming, palette fades, sprite builder with flicker, window/menu/
  text printer and control codes, portraits, field map drawing/scrolling, NPC movement/collision,
  field main loop, encounter/trigger checks, battle setup helpers.
- Bank 14: field commands (jump table at $F1BB), item menu/effects (jump tables), map enter/
  redraw, battle routines (tentative names), party/stat routines.
- Bank 13: title screen + raster animation, save-slot select/continue/new game, save/load with
  checksum ($6800+slot*$800), event flags, registration-style grid menu.
- Bank 8: sound driver entry contract and routine roles.
- RAM/HW symbols (~200), inline .word arguments (message ids, pointers, jump tables with labels),
  far-call bank annotations, notes on every data block and every unknown range.

## Readability assessment
Good for the kernel and fixed bank; adequate (headers + symbolic operands) for banks 8/13/14.
Branch labels are routine-derived (_Loop/_Skip/_Return), descriptive only at routine level.

## Naming examples
TaskScheduler, Task_Suspend, WaitFrame, Nmi_RunSound, SetBank (BankWriteBusy retry),
JumpTableDispatch, FetchInlineWord, RunInlineRamCode, QueueVramListInline, PrintMessageInline,
Text_BuildLine, TextCode_PrintGeneralInline, MapGetMetatile, Npc_ChooseMoves, Field_RollEncounter,
SaveGameSlot, TestEventFlag, Snd_SfxStep; RAM: TaskTable, CurrentBank, HomeBank, SoundQueue,
JoyPressed, VramQueue, ObjFlags.., PartyOrder, EventFlags, CombatantSoldiers.

## Structural questions for redirect
- Code-like unknown gaps inside fixed-bank code (e.g. $C06E 8 bytes, $C08F 10 bytes, bank 14
  $9B57 3 bytes = trigger jump target from $F4B1/$F511) - likely reachable code (L002).
- Far-call targets in banks 13/7 not yet classified: bank 13 $9C00, $A102, $B3DA, $9CC6
  (SetEventFlag?), bank 7 $9143 (attract demo?), bank 14 $B438, $95AD, $BC67, $9B57.
- Message text banks 10-12 (pointer tables at $8000/$8200 per PrintMessage), general records
  bank 12 $A600/$A700, item names bank 11 $BA00/$BA70, map data bank 9 $A700, NPC lists bank 12
  $9000/$9080, trigger tables bank 12 $8C00-$8D08: consumers now identified (L004/L005).
- RAM-executed inline code blocks (L001), sound sequence data (L006).

## Remaining gaps (exact physical ranges; internal control-flow commentary)
bank 14: 235375..236263, 236413..237371, 237412..238919, 243000..243486, 243806..244836;
bank 8: 131091..131653, 131653..132382, 132878..133097;
bank 13: 216158..216456, 217801..220298.

## Resume 2 (2026-12-03)

**Status: COMPLETE** for the assigned current-source readability scope (all ten remaining
ranges plus pending review). Prior content above is kept as history. Maps/state unchanged
(baseline pass-001); commentary/source edited directly (annotate.py not rerun).

### Scope covered
- bank 8 131091..132382, 132878..133097: SoundCommand (music/effect start, priorities, $FC-$FF),
  Snd_Update, new Snd_ChannelOutput (fade, volume envelope, tremolo, pitch slide, vibrato,
  period writes), Snd_ResetChannelTimer, Snd_MusicReadEvent (byte format). Channel record
  field layout documented once at Sound_Update.
- bank 13 216158..216456: Title_NewGame / Title_EraseSave / Title_CopySave (+ save header,
  slot lists); 217801..220298: NameEntry_PressKey, NewGame_InitWorld (opening scene),
  Screen_FlashThenDissolve.
- bank 14 235375..236263 Battle_ComputeDamage (full formula); 236413..237371 Battle_Start,
  opening roll, command phase; 237412..238919 slide-in, retreat, round execution (turn loop,
  statuses, attack/defend/item/tactic dispatch, after-action checks, round end), battle over,
  victory, recruiting; 243000..243486 Party_CheckLevelUp; 243806..244836 tactic points,
  Battle_ExecuteTactic, Battle_ExitToField. Battle work RAM documented at Battle_Start.
- Sweep (concrete fixes): see commentary/progress.md "resume 2" for the rename list (swapped
  SndPriority nibbles and SetDuty/SetVolume, SaveMenu_* -> NameEntry_*, misnamed battle
  helpers, Flag7A -> BattleSide, BattleMusicArg -> BattleId, TacticLists, MemberSoldiers arg).
  Generic labels replaced in all touched routines plus SetupBattle, Battle_ExecuteAttack,
  Battle_ChooseEnemyActions, Battle_AIChooseTactic, Title_SaveSelect, Title_Continue.

### Review / verification
- review.json: 1616 scaffold entries all reviewed (was 1460/1616); 998 units, 0 pending
  (spanning units split at new phase labels; names follow renames; source lines refreshed by
  analysis/scratch-tools/commentary/resume2/update_review.py). editorial_audit pending.
- Fresh `commentary verify`: ok, byte_identical true, game.asm sha256 51b7a0d8...; reading copy
  commentary/reading-after.asm refreshed. Audit not run (reserved for archive acceptance).

### Readability assessment
Banks 8/13/14 battle, sound and save/new-game code now read as named phases with block
comments on each meaningful branch; formulas and data tables are explained with tentative
wording where inferred. Kernel/field/item routines keep their earlier headers + comments.

### Unresolved meanings / structural questions for redirect
- Bank 14 unknown blocks that are clearly consumed: $9938-$9ACE (damage factor tables),
  $A7FB (AI tables $A7EB-$A89A), $A49D (51 bytes of code-like bytes after GetSlotGeneralField
  in Battle_Recruit, probably reachable code), $9B57-$9B6C (battle entry sequence: JSR $9B5D /
  JMP ReturnToField; $9B5D = INC $73 + RunInlineRamCode) - classification candidates (L001/L002).
- Sound: parts of the inline jump tables after Snd_SfxStep_Command ($85BD..) and
  Snd_MusicReadEvent_Command ($87BB..) are phase-1 unknown; decoding them would complete the
  command list.
- Bank 13 $9749 Screen_FlashThenDissolve: no static caller (far-call/indirect target?).
- Semantics needing runtime/text confirmation: side status meanings ($6224-$6231), main-menu
  third option, message texts, terrain flag $6220 (tile class $10 nearby), $6210 vs $61FB.

### Remaining gaps
None in the assigned ranges. Editorial backlog for final cleanup: ~760 routine-prefixed
_Skip/_Loop/_Return branch labels inside previously reviewed (headered) kernel/field/item/window
routines (largest: OpenWindow, Field_AfterCommand, Npc_UpdateClipping, DrawObject,
BuildObjectSprites, Battle_TacticSequence, Battle_BuildRandomFormation, Text_BuildLine).
Whole-ROM classification unchanged (separate requirement).

## Resume 3 (2026-12-03)

**Status: COMPLETE** for the remaining generic-branch-label gap. Maps/state unchanged
(baseline pass-001); commentary/source edited directly (annotate.py not rerun, no prepare).

### Scope covered
- Every routine-prefixed `_Skip`/`_Loop`/`_Return`/`_Done[N]` label was reviewed and renamed by
  tested condition or loop purpose: 771 before -> 41 after (all remaining are single exit labels
  `X_Return`/`X_Done` at an RTS / `jmp RestoreHomeBank` tail; zero `_Skip*`/`_Loop*` remain).
  Covered: sound command loops, title/name entry, field commands (talk/search/item/equip/give,
  party reorder), item effects, battle (target cursor, slide, scale, epilogue, formation,
  tactic list, level growth), kernel (joypad, fills, CHR upload modes, palette fade/load,
  OAM/sprite flicker, DrawObject clipping, OpenWindow, text engine, menus, VRAM queue, NMI,
  reset), field step logic (FieldMainLoop, Field_StepLogic/CheckInput/ScrollStep phases, edge
  drawing, NPC movement/clipping, encounters, triggers), 24-bit helpers.
- Labels after a mid-routine entry now use that entry's prefix (e.g. Field_StepLogic_*,
  Field_CheckInput_*, Field_ScrollStep_*, Field_Reorder_*, Field_StatusCommand_Show,
  Battle_FinalVictory, Text_PutCharOrEnd).
- Concrete fixes (code-checked): Item_Use -> Item_Equip (bit 7 = equipped, one item per class);
  ItemEffect_Heal -> ItemEffect_Revive; HealAmount/Entry_E_8CB8/8CC2/8CCC -> ItemEffect_Heal100/
  500/1000/4500; Entry_E_8747 -> Item_MenuUse; Entry_E_89D8 -> ItemEffect_AtSpot0; Entry_E_8D2B/
  8D47/8D2C, Entry_F_F680 -> ItemEffect_NoneRtsA/B, ItemEffect_BattleAttack, Field_StepPhase_None;
  Battle_AttackAnimation/ClearObj4Flip -> Battle_SelectEnemyTarget/SelectAllyTarget (target
  cursor); Battle_ApplyDamage -> Battle_SetSoldierScale (max soldiers vs thresholds);
  Battle_SumSoldiers -> Battle_ClearCommands; Battle_ShowTacticPortrait -> Battle_WaitFrames;
  Battle_TacticSequence -> Battle_VictoryEpilogue; Member_ComputeDerivedStats ->
  Member_BuildTacticList; Sub_F_C783/CallPairFromTableC7A3 -> Map_CopyPosAndStep/Map_StepPosDir;
  Sub_F_F0AC -> Party_RefreshStats. PartyStatus bit 7 = alive (two inverted branch names fixed).
  Stale Sub_E_/Sub_F_ references in 17 comments replaced by current names; wrong comments fixed
  (Menu_SelectNonZero carry, FrameUpdateSprites, FieldStart, $DBE5 consumer, Member_UpdateLevel).
  Mechanical comments added at Field_StepLogic/CheckInput phases, Party_CheckDefeat, reorder.
- Scripts: analysis/scratch-tools/commentary/resume3/ (dump.py lists remaining generic labels,
  ren.py + b1-b9.txt batches, hdr*.py comment fixes, update_review.py; pre-resume3 backups).

### Review / verification
- review.json: scaffold unchanged; 1616 entries reviewed, 998 units, 0 pending; 68 unit names
  follow the renames with refreshed summaries/source lines; editorial_audit pending.
- Fresh `commentary verify`: ok, byte_identical true (game.asm sha256 d2312f4d...); reading copy
  commentary/reading-after.asm refreshed. Audit not run.

### Readability assessment
Branch targets throughout kernel, field, window, text and item code now state the tested
condition or loop role, so control flow reads without decoding each branch; remaining
uncertainty is expressed in tentative prose (e.g. $6079 periodic cost = food/funds?).

### Remaining gaps
- None for generic labels. Some hex-named entries stay deliberately (Entry_E_84B0/8634/B70E and
  Entry_F_D559: inline-RAM/unreferenced entries with unknown payload; CallBank13_*/JumpBank7_9143
  far-call stubs; StatusField_9222/923E, TitleField_90A0, Battle_AE04/AE1B).
- Unresolved meanings as in Resume 2 (L001/L002 leads, inline RAM payloads, item/class names).
- Whole-ROM classification unchanged (separate requirement); final editorial audit pending.

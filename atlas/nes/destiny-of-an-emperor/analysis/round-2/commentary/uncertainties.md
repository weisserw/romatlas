# Commentary uncertainties

Round 1 (2026-12-03). Investigated limitations; source comments carry the local wording.

- Task states: 0/1/2/4/8 meanings derived from TaskScheduler, Task_Suspend and the NMI countdown.
  No writer of TaskRescanFlag ($31) other than the scheduler was found.
- ScrollX/ScrollY ($FC/$FD): NMI writes $FD then $FC to PPUSCROLL, so the names may be swapped.
- Window/text control codes ($F8-$FF, $80-$E9 dictionary codes) are only partly decoded
  (Text_BuildLine, PrintMessage, OpenWindow). Message text banks 10-12 are unclassified.
- Field command / item effect names (Field_Talk, Field_Search, Field_FormationCommand,
  ItemEffect_*) are inferred from windows, messages and RAM effects, not from on-screen text.
- Battle routines in bank 14 (Battle_*): control flow is now documented (Battle_Start, command
  phase, Battle_ExecuteRound/TurnLoop, Battle_ExecuteTactic, Battle_Recruit, Party_CheckLevelUp).
  Formulas are static readings, not runtime-verified. Command numbering (0 attack, 1 tactic,
  2 defend, 3 item) is solid; the side-status meanings ($6224 seal, $6226 no attacks, $6228
  held, $622A confused, $622C speed-up, $622E vulnerable, $6230 counter) are inferred from
  their effects, and message numbers were not read as text. Tactic id ranges and the
  per-tactic tables at $BB2E-$BC54 are a tentative split.
- Battle main-menu third option (handled by Battle_AttackAnimation) and the 6-11 recruit roll
  (unclassified code at bank 14 $A49D after GetSlotGeneralField) remain unexplained.
- Sound driver (bank 8): command/update/sequence format decoded (Sound_Update header). Remaining
  doubts: noise-channel mode bit, the exact jump-table extents after Snd_SfxStep_Command and
  Snd_MusicReadEvent_Command (phase-1 left parts unknown), and the sequence-$xF effect byte
  that is read but ignored.
- Name entry (bank 13): characters with bit 7 get a mark tile on the row above; probably voiced
  marks, not confirmed. Screen_FlashThenDissolve ($9749) has no static caller.
- Far calls from the fixed bank with HomeBank-dependent targets ($8435, $BF34, $BD65, $851E,
  $B438, $95AD, $BC67, $9B57) are annotated with the candidate bank only.
- RAM-executed inline routines (RunInlineRamCode, 15 sites) are left as .incbin (lead L001);
  FarCallReturn ($C4FB) contract unresolved.
- Unclassified ranges carry boundary notes only; several small ones inside fixed-bank code
  (e.g. $C06E, $C08F) look like unreached code but were not decoded (no classification change).

## Round 2 (2026-12-04)

Superseded round-1 items: message text banks, RAM-executed routines (now decoded in comments),
FarCallReturn contract (documented), far-call targets (named), Screen_FlashThenDissolve caller
(BattleTransition), the 6-11 recruit roll (gold request), sound jump-table extents.

- Text decoding: character map inferred from the bank-9 1bpp font plus context (u v w x y z,
  apostrophe, comma, '!' '?' ':' at $61-$7B); spacing rules of dictionary codes approximate;
  'q' appears as 'u' in a few words; tile $62/$79 meanings guessed. Decoded quotes are aids,
  not verified on screen.
- Event scripts (bank 13): names follow message content; map ids, object numbers and event
  flag numbers are left numeric because no map-name table was identified. MapNpcFlags /
  MapNpcFlags2 bit meanings (bit 0 visited/event, bit 1 visited town for warps, bit 2/3 event
  steps) are only partly understood.
- GeneralFlags values: $C0 travelling/reserve, $E0 reserve and defeated, $90 free (dismissed or
  made available by MarkGeneralsInline), $98 seeded at new game, $80 special; reading of the
  $90/$98 difference is tentative.
- Battle_SumEnemyLoot mode selection (lower vs higher of CombatantStatC/D) is a static reading.
- RandomizeAmount's bit loop interpretation (random low bits below the lowest set bit) is a
  static reading.
- L012/L019 candidate code (Text_PrintArmySuffix, DrawSlotNameDirect, WriteVramListDirect,
  ShowScreen, Event_ReloadFieldGraphics, Event_AskTwoToJoinNext, Event_AskToJoinFlag1C,
  Window_JingZhouFreed, Party_UpdateLevelsAndRestore, Combatant_MaxStat01B, Task_Stop) has no
  known caller; roles are mechanical readings.
- 16 unknown bytes (L020): code-vs-filler undecidable statically; notes at each range.

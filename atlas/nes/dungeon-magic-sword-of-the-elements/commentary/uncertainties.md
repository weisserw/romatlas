# Commentary uncertainties (round 2, checkpoint pass-002)

Round-1 record: analysis/round-1/commentary/uncertainties.md. Its structural questions (L-009) were
resolved by pass-002: the EffectHandlers, SndControlHandlers, StoryVblankJobs, EventSpriteJobs and
Event62Jobs targets, bank-5 $BC00 and bank-3 $BA3B / bank-6 $89AE are code; $ECF5-$ECFF is text.

Reachability (structural, not semantic):
- Callerless fragments classified as code by L-011 (no JSR/JMP/table reference found): bank 2
  $AEC6 DrawFoeDefense217A; bank 3 $B826 HideSpritesFrom0_B3; bank 4 $9C47 B4_HideSpritesFrom0;
  bank 6 $8179 Snd_LoneRts, $8771 Snd_StepNotePtr; bank 7 $C18D SetDefaultPpuShadows,
  $C237 Joy2EndingShortcut, $C696 PpuDisableWriteString, $D3D2, $D5E1 AdvanceGameMode,
  $E3E7 MsgTalkOpenErase, $E9C5 HideSpritesFromFill. Also bank 2 $BEC3 StoryTimerStep (after an
  always-taken BMI). Source says "reachability unresolved"; none is claimed unused.
- Bank 5 $BC00 is assumed to run with bank 5 mapped (static discovery context); not re-proven.

Semantic uncertainties:
- Effect codes 0-11 (EffectHandlers): mechanics documented; game names (spells/items) unknown.
  SpendHp is read as an HP cost because insufficient HP fails the effect instead of killing.
- Event62 job 4 kills the player after a 63-frame countdown unless the item $CD was equipped
  (Equipment+2) or the player steps away; "trap/curse" reading is tentative.
- InventoryF0..+3 packing in Bank5_UpdateEquipStats: probably panel attribute/palette bits.
- Equipment slots 3, 4 and 6 are graphics companions set by Command_Equip; slot roles unnamed.
- Area classes: G3_EnterAreaB4 / G3_EnterAreaB2 types unknown; "dungeon" for $16/$17 tentative.
- Status effects ($6D bits 4-6: $10/$20/$30/$40 values; cures write $80) - names tentative.
- Rune system ($3A-$3D) only partly understood; ProgressFlags46-49/$69 bit meanings unknown.
- $0E (JoyPortBit2Log) has no identified reader.
- Sound driver field names are inferred from code only. Round 2 corrected the $FC/$FD/$FE and
  note-stream $x2/$x3/$xE handler names to match the documented track fields.
- Round-2 gap-fill data (L-012..L-016, residual): only the enclosing structure is known; bytes
  are not decoded individually (e.g. per-stream ends of bank-6 sound data, bank-1 map cells).

Final acceptance additions (2026-12-08):
- Phase-1 data regions now carry notes (spec/82_r1_datanotes.txt). 51 regions still have no identified consumer
  (no literal operand into them; they may be reached through pointer words of the bank header tables, not traced),
  e.g. bank-2 $8767-$AA6E, bank-3 $B0DF-$B263/$BCE3-$BE3C, bank-5 $8240-$9C28 pieces. They stay raw bytes.
- Bank context of curated data notes is inferred from the callers' source comments, not re-proven: bank-5 $9D00/$A100
  building tables, bank-5 $BA00 as the ExecuteEffect code table, banks 0/4 $A000 as area map pages, banks 0/4 $BA00
  as town exit pointer sets. Literal-reference notes on $8010-$81FF header ranges list bank-7 readers whose mapped bank
  is chosen by the caller (shared area-bank layout).
- New names PanelWorkA/B ($6100/$6200 pages), TemplateRam ($7800) and their save copies describe the save/continue
  copies; the pages' full contents are not decoded. AreaMap+$66 = $70 in area $14 (without quest item $A2): role of
  the $70 value is tentative.
- Flags69, EventFlag6B/6C and InventoryB0 roles are described from their uses only; game meanings unknown.

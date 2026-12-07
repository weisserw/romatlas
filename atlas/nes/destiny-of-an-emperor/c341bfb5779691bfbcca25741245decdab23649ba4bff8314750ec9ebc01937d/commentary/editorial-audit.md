# Editorial audit - final acceptance (round 3, checkpoint pass-003, 2026-12-04)

Scope: the whole current source (commentary/source/game.asm), 2240 scaffold entries, 1621 units.
Prior review credit was reused (2234 regions carried by identical physical range from round 2).
There was no whole-source reread. The checks below were scripted greps followed by targeted
fixes. Scripts are in analysis/scratch-tools/commentary-r3/ (names.py, stale.py, hexrefs.py,
rawops.py, hdr3.py, provonly.py) and analysis/scratch-tools/commentary-r2/audit_*.py.

## Checks and results

| Check | Before | After |
|---|---|---|
| Raw control-flow targets (jsr/jmp/branch to $xxxx) | 0 | 0 |
| Leftover generated region_ labels | 0 | 0 |
| Data blocks without role/boundary note (audit_data) | 0 | 0 |
| Data blocks whose only note was provenance (provonly) | 1 ($E9A0) | 0 |
| Labels that previous rounds defined but that are gone, still named in comments (stale.py) | 0 | 0 |
| Undefined identifiers named in comments (stale.py, excluding hex) | 16 | 3 (KiB, SxROM, the `Field_Reorder_*` wildcard; none are symbols) |
| Stale identifiers in review.json summaries | 9 kinds / 14 records | 0 |
| Called routines (jsr targets) without a header comment (hdr3) | 5 | 0 (4 are covered by a shared group header; Ending_Halt now has one) |
| Hex- or mechanically named symbols with a now-known role | 13 names | 0 known-role ones left |
| Absolute operands with raw addresses | 384 | 233 |

## Fixes

- Symbols renamed because the evidence now supports a name (all references and comments were
  updated): Var87 -> FieldDir (57 uses: party move/facing direction), Flag71 -> ReorderCount,
  ObjField5A -> ObjAnimTimer, BattleVarA9 -> UnreadVarA9 (write-only, so the comment now says
  so), EventFlag6575 -> MapStateFlags+5 (it is map block 5's entry, which matches the existing
  MapStateFlags+1/+4 uses), OpenWindow01/02 -> OpenMessageWindow/OpenSelectionWindow,
  WaitAnyButtonThenF1BE -> WaitAnyButtonThenAfterCommand, and NewGame_InitWorld_Copy6090/609C/
  60A8/6011/6100 -> _CopyPartyOrder/_CopyPartyStatus/_CopyPartyMembers/_CopySaveRecord/
  _CopyInventory.
- Operands converted to symbols: 151 in total. These are the battle work arrays
  (BattleCommand, BattleMenuChoice, BattleTarget, BattleTurnList, BattleActionId), the
  TacticPointsSpent cell, the MMC1 serial registers (Mmc1Control/ChrBank0/ChrBank1/PrgBank, plus
  ResetStub_BankNN+1 in the reset stubs), and these tables: GeneralPtrLo/Hi, ItemPtrLo/Hi,
  WordPtrLo/Hi_Bank12/13, TriggerTables(+$58/$B0/$108), WindowDescPtrLo/Hi,
  PortraitFrameVramList, PortraitVramAddr, PaletteSetPtrLo/Hi, ShopListPtrLo/Hi,
  SlotBitMask(Inv) and PowersOfTen. Comments had already used these names without defining them.
  Each conversion is bank-checked; for example, ShopListPtr and SlotBitMask are applied only in
  bank 14.
- Comments that quoted a raw address with a known name now use the name: LoadGeneralBattleGfx_ById,
  Field_AfterCommand_Resume, Member_ComputeTacticPoints, Battle_AnimStep, Battle_ThunderStrikes,
  NullRoutine, Field_FrameStep_ToStepEnd, Battle_FromScriptThenField and the battle RAM layout
  block in Battle_Start. Comments that named routines which do not exist were corrected:
  MathTmp, Field_StepDispatch, SoundUpdate, PrintDecimal and LoadGeneralBattleGfxY.
- Text character map. The font glyphs were checked tile by tile. Round 2 had three wrong
  characters: $2C is q (was u), $63 is '.' (was '!') and $7A is '!' (was ':'). All 281 message
  comments were re-decoded (61 changed, e.g. "uuickly" -> "quickly", "[Guan Yu]!!!" ->
  "[Guan Yu]..."), and the inline-argument summaries in review.json were refreshed. The file
  header and the FieldFont1bpp note now document the full map and its limit: it was not compared
  with a live screen.
- The file header was updated for round 3 / pass-003. It no longer describes the obsolete
  Sub_E_xxxx address-naming scheme.
- The 6 new L020 filler blocks have notes on filler/boundary/reference. The note on the
  2-byte $E9A0 block was rewritten.

## Accepted residuals (honest uncertainty, not defects)

- 233 raw absolute operands index small tables inside data regions. Each table is described by
  its consumer ("Table read with indexed loads by ..."), but the record format is not decoded.
  Giving them names would mean inventing them. Address-based operands are allowed when the role
  is unknown.
- Numeric parts of names such as NpcSetup_HideObj3AfterTrigger39, Event_SetFlag13,
  ItemEffect_Heal500 and ResetStub_Bank05 are game ids or quantities, not addresses.
- 189 "(part)" unit source references point at the region header of a continued routine. This is
  by design and unchanged from round 2.
- Semantic uncertainties are listed in commentary/uncertainties.md: map ids, NPC flag bits,
  GeneralFlags $90/$98, callerless L012/L019 routines, the write-only $A9, the $E9A0 bytes and
  ScrollX/ScrollY naming.

## Verdict

Accepted. Every scaffold entry and unit has been reviewed. The audit cannot measure prose
quality; this review covers concrete consistency defects and does not claim that every comment
was re-read.

## Resume (final editorial, 2026-12-06; checkpoint pass-003 unchanged)

The round-3 redirect (r003-a) found known editorial issues after the acceptance above. They were
fixed in place. The map and review credit were kept, and only the touched review records were updated.

| Issue | Fix |
|---|---|
| L021: decoded quotes dropped the final period ($EC) and guessed the spacing after punctuation | New decoder text4.py follows Text_BuildLine: $EA ', ', $EB '. ', $EC '.' + end. 281 message comments were re-decoded and 189 changed, e.g. `"There's no one there"` -> `"There's no one there."` and `"? ... yawn..."` -> `"? ...yawn..."`. The file header, the message-text note and the Text_BuildLine header document the rule. Checked against the live frames house_in_s08.png and big_talk_s02/s04.png. |
| Bank-tail reset stub also read as CHR | Dual-use notes on ResetStub_Bank02/09, the bank 2/9 trailers and the two upload sites (TitleScreen RAM code `.word $B800`, EnterFullScreen `.word $BE00`) |
| L009 constant CHR upload extents | Documented as comments on the containing tile-data blocks (banks 1, 2, 3 x2, 4, FieldFont1bpp). Comments only: no new labels or splits, because most extents lie inside larger regions |
| Stale "no reader" claims | The bank-9 $BC00 fill (blank font tiles $40-$5F), the $BE00 tile block (EnterFullScreen and SetupBattle uploads) and the $BFA8 fill now name their readers |
| Field_Talk header | "(tentative)" removed. Notes that the no-NPC path (Static in the map) was seen in round-3 play |

review.json: 14 region summaries and 5 unit summaries were updated. Source lines of all records
were remapped through a line diff (analysis/scratch-tools/commentary-r3/remap_final.py); every
region still points at its header line. editorial_audit stays reviewed and its notes were appended.
Verdict unchanged: accepted.


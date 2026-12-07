# Round 3 commentary handoff (including final editorial acceptance)

**Status: COMPLETE.** Current-source readability covers all of checkpoint pass-003, and the
final editorial audit passed (`commentary.py audit`: ok, byte_identical true, 2240/2240 entries
and 1621/1621 units reviewed, editorial_audit true).

## Baseline / preservation
- Maps changed (pass-002 -> pass-003, map/state sha256 3c0aebbe...6711d). The only change is the
  16 formerly unknown bytes, which are now generic Data regions 2235-2240.
- The entire round-2 commentary was moved, unchanged, to analysis/round-2/commentary/. Its
  scratch tools were copied to analysis/round-2/scratch-tools-commentary/. Round 1 is still in
  analysis/round-1/.
- `commentary.py prepare` built a fresh byte-identical pass-003 baseline (2240 scaffold entries).

## Carried vs new records
- 2234 regions with identical physical ranges kept their round-2 source blocks and review credit
  (analysis/scratch-tools/commentary-r3/carry3.py). review.json was rebuilt by build_review3.py:
  status, summaries and units were carried by range, and source line numbers were remapped
  through a line diff (0 region/source mismatches).
- 6 new records (the L020 filler bytes at 0x1D2D3, 0x38A88, 0x3C1BE-C2, 0x3E9AF, 0x3FAF0-F5 and
  0x3FE1A-1B) were rewritten from "left unknown" notes into filler/boundary notes for generic data.

## Editorial audit (commentary/editorial-audit.md)
- Scripted checks: raw control targets 0; undocumented data blocks 0; stale identifiers in
  comments and review summaries fixed (16 undefined names reduced to 3 non-symbol words; 14
  summaries fixed); called routines without a header 0.
- Known-role mechanical names renamed: Var87->FieldDir, Flag71->ReorderCount,
  ObjField5A->ObjAnimTimer, BattleVarA9->UnreadVarA9, EventFlag6575->MapStateFlags+5,
  OpenWindow01/02->OpenMessageWindow/OpenSelectionWindow, WaitAnyButtonThenF1BE->
  WaitAnyButtonThenAfterCommand, NewGame_InitWorld_Copy60xx->_CopyPartyOrder/...
- 151 raw operands converted to symbols: battle work arrays (BattleCommand/MenuChoice/Target/
  TurnList/ActionId), TacticPointsSpent, the MMC1 registers and the named pointer tables
  (GeneralPtr, ItemPtr, WordPtr, WindowDescPtr, PaletteSetPtr, ShopListPtr, SlotBitMask,
  PortraitVramAddr, PowersOfTen, TriggerTables). Comments that cited a raw address with a known
  name now use the name.
- Text character map: checked against the glyphs of the bank-9 font. Three round-2 errors
  were fixed: $2C q, $63 '.', $7A '!'. All 281 message comments were re-decoded (61 changed,
  e.g. "uuickly" -> "quickly"). Word context ("equipped", "commander-in-chief") supports the
  map. It was not compared with a live screen.

## Readability assessment
Good: every routine has a role name and header comment, and every data block has a role or
boundary note. RAM, object-field and table symbols are used consistently across banks, and
the event scripts show decoded dialogue. Weaker: 233 operands still use raw addresses into
small tables whose record format is undecoded; they are described by their consumer.
Bank-13 NPC-setup names still use object, flag or map numbers. Large data banks are
documented per structure, not per record.

## Verification / artifacts
- `commentary audit` (commentary/audit.json): ok, byte_identical true. Source
  commentary/source/game.asm sha256 bbe7211d1f38cb07d1fe614c18e365ce316c6cbbded331d10ba450a6d5135abf.
  Reading copy commentary/reading-after.asm (refreshed by audit) sha256
  50c0a262e239c6e08cbc06181a0dafd72d3ce126227d399a8f0fc3aa50ab9fa7.
- analysis/current-audit.json: the configured binary reports `map validate` ok and
  `store validate` ok. It records the ROM/map/state sha256 (map = state = 3c0aebbe...6711d,
  matching the pass-003 verification). Classification: 262160/262160 bytes (100.00%), Code
  35319, Data 226841, Unknown 0, 2240 regions, 0 overlaps.
- Other notes: commentary/progress.md, commentary/uncertainties.md. Scratch scripts:
  analysis/scratch-tools/commentary-r3/.

## Remaining uncertainties
- Origin of the L020 filler bytes (padding or removed code). The 2 bytes BF 6B at $E9A0 have
  an unknown role.
- UnreadVarA9 ($A9) is written but never read. The quake's MapStateFlags+5 being a terrain
  change is a tentative reading.
- Map ids and names, the MapNpcFlags/MapNpcFlags2 bits, and GeneralFlags $90 vs $98.
  L012/L019 routines still have no known caller. ScrollX/ScrollY may be swapped.
- The character map has not been checked against a live screen, and spacing around
  dictionary codes is approximate.

## Resume (final editorial, 2026-12-06)

**Status: COMPLETE.** Checkpoint pass-003 was unchanged (maps/current.json = analysis/state.json
sha256 3c0aebbebe54743e273015494a7208c2ac00107740e64a5b6549c48f1de6711d), so the existing
commentary was resumed in place. It was not re-baselined or moved. The scope is the known
editorial issues from redirect r003-a (analysis/handoffs/round-003-redirect.md,
analysis/redirect/r003-a/notes.md). Comments only; no map or classification change.

Changes:
- **L021 (resolved).** Text_BuildLine prints $EA as ',' and $EB as '.', each followed by a blank
  column. $EC prints '.' and ends the message (stores $FF). New decoder
  analysis/scratch-tools/commentary-r3/text4.py (applied by msgfix4.py) follows this rule and drops
  the old heuristic spacing. All 281 message comments were re-decoded and 189 changed. Examples:
  message $001 `"There's no one there."` matches house_in_s08.png. `"<slotC>? ...yawn..."` is the
  literal tile spacing. Message $083 decodes to "Oh, son. You've ...", which matches big_talk_s02/s04.png.
  The file header, the MessageText_Bank10 note and the Text_BuildLine header were updated.
- **Bank-tail dual use.** ResetStub_Bank02/09, the bank-2/9 trailers and the upload arguments
  (TitleScreen RAM code `.word $B800`, EnterFullScreen `.word $BE00`) now note that these uploads
  copy the stub/trailer (bank 2 also the vectors) into CHR $1FD8-$1FFF.
- **L009 (still deferred for computed-source sets).** The 10 constant extents are now comments on
  the containing tile blocks: bank 1 $8000-$80BF, bank 2 $B800-$BFFF, bank 3 $8000-$87FF and
  $B800-$B99F / $B9A0-$BA1F, bank 4 $B800-$BBFF, bank 9 $BA00-$BA7F / $BA00-$BDFF / $BE00-$BFEF /
  $BEF0-$BF2F. No labels or splits were added, because most extents lie inside larger regions.
- **Stale notes.** The bank-9 $BC00 fill (blank font tiles $40-$5F), the $BE00 tile block and the
  $BFA8 fill no longer claim "no reader". The Field_Talk header no longer says "tentative" and notes that
  the no-NPC path was seen in play.
- leads.json: L021 is resolved and L009 has a history entry; both are appended. review.json: source
  lines were remapped through a line diff (remap_final.py; all regions still point at their headers),
  14 region and 5 unit summaries were updated, and the editorial_audit notes were appended. Prior
  review credit was kept.

Verification: `commentary.py audit` returned ok, byte_identical true, reviewed_regions 2240,
reviewed_units 1621, editorial_audit true (commentary/audit.json).
Source commentary/source/game.asm sha256
6d3bf4f42feec128ab23104289e78c846997bb6058ced131b63378ebff237b8a. Reading copy
commentary/reading-after.asm (refreshed by audit) sha256
871cc87f5a2bf39053f2d7bb999296bf3395d4d8bc6c97934cae08ad3d1feb35. ROM unchanged (c341bfb5...937d).

Remaining uncertainties: only two messages were compared with a live screen, and line breaks are
shown as spaces in the quotes. The CHR tile tails $1FD8-$1FFF are probably never displayed (not checked).
What the bank-9 $BE00 tiles depict was not checked. The computed-source CHR set extents (L009) are
still open. Earlier items are unchanged: L012/L019 callers, the $E9A0 bytes, UnreadVarA9, map ids and NPC
flag bits, and ScrollX/ScrollY naming.

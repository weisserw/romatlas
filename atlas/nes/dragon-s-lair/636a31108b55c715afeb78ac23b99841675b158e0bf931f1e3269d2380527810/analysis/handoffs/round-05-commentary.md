# Round 5 — commentary handoff

Status: **done.** All currently classified source is commented with consistent symbols. The final editorial
audit is still reserved for acceptance.

Map: pass-005, 100.00% classified (131088 / 131088 bytes), 0 unknown. Commentary made no classification change.

## Baseline and carry-over
- The map changed since commentary-005 (pass-004 → pass-005). The whole round-4 commentary tree was copied to
  analysis/round-4/commentary/ and checked with `diff -r` (identical) before the old tree was removed.
- Fresh baseline prepared from pass-005 with `commentary.py prepare` (1059 scaffold entries); tools/,
  progress.md and uncertainties.md restored from the preserved copy.
- Names and notes carry over by bank:address and physical offset. The first regeneration failed on a duplicate
  label (notes put Hit28SpotsLevel0/Other at the old $887C/$888A while the map now labels $887A/$8888); after
  moving those notes, the source differed from round 4 only in the changed regions (bank 4 $9292-$934E,
  bank 5 $8878-$898B, bank 6 $81E2-$84C1). Carried region notes R 84104/R 84118 sit on the new 2-byte
  regions and were rewritten; no DOC/INLINE key was left unplaced.
- To regenerate: `gen_b4.py`, `gen_states.py`, `gen_bganim.py`, `gen_ramptr.py`, `gen_sound.py`, then
  `annotate.py` and `gen_review.py` (commentary/tools/); then `commentary.py verify .` and `read .`.

## Changes (notes 74_round5.txt, 75_round5_labels.txt, plus edits in older notes)
- **L-034 / CollectItem.** The 9-byte item record layout is now correct and documented once at the new label
  ItemRecordsL0 (+0/+1 X, +2 Y, +3/+4 reveal quad, +5/+6 collect quad, +7 attribute bits, +8 kind).
  CollectItem, RevealItem, InitLevelItems (hidden state keyed on +4), DrawItemTiles and the ItemStates RAM
  note (0 visible, 1 collected, 2 hidden) agree with it.
- **Bank 6 $825F-$840F (L-032).** Docs for ItemRevealTilesL1/L2/L3, ItemCollectTilesL1/L2/L3/L5 (slot layout,
  shared quads, blank quad $840C) and Lvl1StripRowsA/B. Region notes on the five unread gaps ("no known reader,
  not claimed unused"). The stale "no consumer was found" paragraph at LevelDesc0 and the bank-6 overview
  note were replaced.
- **Hit28 (L-033).** Hit28SpotsLevel0/Other docs give [VRAM, X limit] entries; the code immediates are now
  `<(Hit28SpotsLevel0+2)` / `<(Hit28SpotsOther+2)` etc.; Hit_Class28_Special explains the +2 start and the
  −4 step back. Level 0 has three planks ($234D-$234F).
- **Level-1 strips.** Lvl1StripFrames (26 records; even → RowsB, odd → RowsA; 1→7→2 rows),
  Lvl1StripScriptA/B, bank-4 gap $92E0-$92E1. Lvl1_StepStripA and Level1ColumnUpdate now say bank 6 was
  seen in an artificial level-1 read watch (old "presumably, not traced" removed).
- **LevelIntroScreen.** The map label now matches the notes; no change needed.
- **Record-level labels in bank 5.** ItemRecordsL0/L1/L2/L3/L5/ItemRecordsEmpty and MapRecordsL0/L1/L2/L3/
  L5/L6/L7 with record-format docs (map records use the FindHitRecord 7-byte format; counts given).
- **Local labels.** 177 systematic names replaced (all former _If/_Join/_Alt/_Read/_Set/_Call
  placeholders that described only a condition, plus 34 numbered _Loop_N). Examples:
  MapJoypadToDirk_CheckRight/_CheckUp/.../_StoreControl, OptionsScreen_CheckSelect/_MusicOff,
  NameEntry_Loop_ApplyX/_AddLetter, ComputeOverlap_BCenterLeft/_PickAxis, TrackBButton_Latch/_RaiseLevel,
  Lvl0Event_0000_GuardianMove/_StripGrow, UploadVramBlock_Rle_CopyLiteral/_RepeatByte,
  HighScoreScreen_NameChars, SndCmd63_Return_LoopsDone. Prose references to the old names were updated.

## Verification
- `commentary.py verify .`: ok, byte_identical=true. game.asm sha256
  faf80a6ade5ac6421273918ed1c46888a3ae13ee2acc10d17404052b15442fdc.
- `commentary.py read .`: ok. reading-after.asm refreshed (22705 lines).
- `python3 run.py checkpoint commentary-006`: ok, byte_identical=true. maps/commentary-006.json and
  generated/commentary-006; map sha256 efe730a6..., identical to pass-005.
- input/game.nes unchanged (sha256 636a3110...).
- review.json: 1059 scaffold entries reviewed (Code 848, Data 211); 1158 units reviewed; editorial_audit
  pending.

## Scope and readability assessment
Covered: **yes.** All classified source is commented with consistent symbols; the pass-005 changes and the
L-034 text fixes are applied.

Remaining editorial items for the final audit (none block the handoff):
1. About 210 local labels keep exact-mechanics names (_HiByteDone, _Return, _WaitNmi, _CompareDone,
   _AddSignedOffset, single _Loop per routine). No condition-only placeholders remain.
2. Still documented by range only: successor states and animation lists inside ActorStateGraph,
   ActorFrameRecords, SpritePieceGfx, descriptor-only BgAnim lists, CHR block internals.
3. Two raw RAM operands remain, both commented.

## Questions for redirect
- Bank 5 $A245-$A246 ($FF $FF): the level-5 map hit list ($A0EE, 49 records) has no zero type byte before the
  level-6 list at $A247. Does FindHitRecord ever scan that far in level 5 (it reads at most 32 records past
  MapRecordPtr)? A bounded level-5 read watch on $A23E-$A24D would settle whether these bytes are a
  terminator-like end or unread. Low priority; documented in source.
- Still open from earlier rounds: the StepList_8742 loader and natural entry for the unreferenced Static
  routines.

Toolkit: no new toolkit issues (analysis/toolkit-issues.md unchanged).

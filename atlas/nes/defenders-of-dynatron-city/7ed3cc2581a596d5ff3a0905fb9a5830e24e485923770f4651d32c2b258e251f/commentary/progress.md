# Commentary progress

(Round-1 record carried from analysis/round-1/commentary/progress.md; round-1 paths now refer to that preserved copy.)

## Round 1 (2026-12-02) - complete for current classified source
- Prepared from checkpoint pass-001 (prepare verified the frozen before/ byte-identical).
- Method: hand-written annotation files commentary/notes/*.ann (RAM/hardware symbols, routine and
  branch labels, block comments, notes, data labels, unknown-block notes) applied to the frozen
  before/game.asm by analysis/tools/commentate.py (labels/operand spellings/comments only; every
  rebuild verified byte-identical).  analysis/tools/review_update.py fills review.json from the result.
  To continue editing, either edit the .ann files and re-run commentate.py, or edit source/ directly
  (then the .ann files are only history - do not re-run the tool over hand edits).
- Coverage: all 513 code regions (25,527 B, banks 3/5/8/9/10/11/12/13/14/15): 1715 code labels
  (12 mechanical branch names), 325 routine/block comments, 232 RAM/hardware equates, 43 named
  ROM data tables (CPU-anchored labels), 46 resolved cross-bank call targets; every code run has a
  header or continuation note.  All data blocks carry a note (with code consumers when found); all
  unknown blocks carry a boundary/uncertainty note, 11 with concrete leads.
- review.json: all 1450 scaffold entries reviewed with summary/source; 322 routine units plus
  per-region part units; editorial_audit left pending (final acceptance only).
- Verification: commentary.py verify -> byte_identical true (commentary/verification.json);
  reading copy refreshed (commentary/reading-after.asm).
- Unresolved: see uncertainties.md and the round-1 commentary handoff (redirect questions).

## Round 2 (2026-12-02) - complete for current classified source (checkpoint pass-002)
- Map changed (pass-001 -> pass-002), so the whole round-1 commentary/ was moved to
  analysis/round-1/commentary/ (preserved, not edited) and commentary/ was re-prepared from pass-002
  (prepare: byte_identical true; 1567 scaffold entries).
- Carry-forward: commentary/notes/*.ann copied and re-applied to the new before/ by
  analysis/tools/commentate.py.  All round-1 labels/heads/notes still landed on instruction starts
  (code classification only grew); 1069 scaffold entries with identical (offset,length,kind) keep
  round-1 review credit (`carried_from`), the rest were reviewed this round (`reviewed_in`).
- Stale round-1 text invalidated and rewritten where the new code changed it: 11 unknown-block
  lead notes (now code/data), call notes to $BF50/$AE5B/$BA8A/$BEC8/$BE10, heads of
  RunVramQueue/VramJob_Copy4, ResetVramAddrAndSplit, ThinkType12_CallBank1, ScriptCmd28_InitObject2,
  CallBank11Ba8a, ScriptDrainPower, ScriptKnockedBack, ScriptPlayerJump, RemoveObjectWithSound,
  Type11 fragments, CollectItem fragments (ex HeroMsgFragment_*), ShowEnding, CheckStageClear,
  Mode7 tail, BuildHeroPanel, IRQ vectors, UpdateSplitScroll, PlayStyle/HeroItemBits symbols.
- New commentary (files 20-23): bank 1 type-12 controller; bank 8 InteriorMain (mode 0) and
  PlatformMain (mode 1) with exits/guards/items/rooms/level scripts; city-map markers across the
  bank 8/9 seam; bank 9 CityMapMain (mode 6), map cursor, Mode7Main/HeroSelectSetup, ending tail,
  text-list rows, ShowHeroPage; bank 11 BuildSplitSceneRow/DrawSpritePicture; bank 12 flight
  movement and MoveObjXWithWalls; bank 13 ScriptItemPickup, ChooseAnimType11, NudgeHeroDepth; bank
  14 VramJob_Copy16, SpawnTypeF8Object, CollectItem/RandomItemBonus/PickBonusMessage; bank 15
  AnimEndNoChange, ApplyTargetPalette, IrqVector_Scroll0/IrqResetScroll.  ~90 data tables named.
- Tool changes (workspace-local): commentate.py handles BIT-skip branch targets (Label+1, `bit`
  keeps numeric operand with a "BIT skip" note), branches into data (bank 1 anomaly), a `raw`
  directive for RAM reused as scratch ($DE/$DF), and gap-aware "Continues X" notes;
  review_update.py carries round-1 review credit by physical range and locates every entry.
- Totals: 2078 code labels (0 address-only; 296 owner-qualified Skip/Loop/Return branch names),
  243 RAM/hardware symbols, 384 block comments, 380 routine units in review.json.
- Verification: commentary.py verify -> ok, byte_identical true (commentary/verification.json);
  reading copy refreshed (commentary/reading-after.asm).
- Deferred: none for classified source.  Unknown bytes keep notes; editorial_audit pending.

## Round 3 (2026-12-02) - complete for current classified source (checkpoint pass-003)
- Map changed (pass-002 -> pass-003), so the whole round-2 commentary/ was moved to
  analysis/round-2/commentary/ (plus analysis/round-2/labels-round2.json) and commentary/ was
  re-prepared from pass-003 (prepare: byte_identical true; 1573 scaffold entries).
- Carry-forward: notes/*.ann copied and re-applied by analysis/tools/commentate.py; every round-2
  label/head/note still lands on an instruction start.  1436 scaffold entries with identical
  (offset, length, kind) and no revised text keep review credit (`carried_from: round-2`,
  `first_reviewed`); 137 entries (new/changed regions and the ones whose text was revised) were
  reviewed this round (`reviewed_in: round-3`).
- New (notes/24-round3.ann): all 28 new code regions (~500 B) named and explained, e.g.
  SetType12Direction_Stop, CheckSpecialItemMsg_Bank5Copy, GetSpawnSlotLimit, SetHeightFromColumnList,
  ApplyHitWithHurtAnim, SoundPauseEntry/SoundPauseAndPlay + PlayPauseSound (call $8009 resolved),
  ScriptParkOffscreen, ScriptSpawnThrownPart_Level, ScriptPlayerControlAlternate,
  ScriptWalkLeft/RightToEdge, LaunchPartForward, ThinkHeroType9_BypassedTile/SnapToExit,
  ThinkType13_LateFrames, FindFreeObjectSlot, RestoreObjBanksKeepRegs, GetTypeByte, ObjectsTouchSameDepth,
  ApproachPlayerX, SetObjFrameFromD8C1, TrySetDeferredJobA.  Caller-less routines say so.
  Data labels HoverHeightTable/HoverXTable (bank 12) and TypeByteTable (bank 14); per-run notes for
  the 10 remaining unknown bytes.
- Revised older text: CheckSpecialItemMsg head (conditions were inverted), SetObjFrameFromTable,
  SetObjFrameFromBank12A/B, StepXTowardPlayer (stale "no caller" claims), sound jump table head
  ($8009), removed the stale MapLevelList redirect note; commentate.py now writes a correct note when
  a code run is split only by a bank-context change and records source lines in scratch/labels.json.
- Totals: 2131 code labels (0 address-only), 412 block comments, 243 symbols, 406 routine units.
- Verification: commentary.py verify -> ok, byte_identical true (game.asm sha256 01bbdee4...d216);
  reading copy refreshed (commentary/reading-after.asm).
- Deferred: none for classified source.  10 unknown bytes keep notes; editorial_audit pending.

## Round 4 (2026-12-02) - complete for current classified source (checkpoint pass-004)
- Map changed (pass-003 -> pass-004), so the whole round-3 commentary/ was moved to
  analysis/round-3/commentary/ (plus analysis/round-3/labels-round3.json) and commentary/ was
  re-prepared from pass-004 (prepare: byte_identical true; 1571 scaffold entries).
- Carry-forward: notes/*.ann copied and re-applied by analysis/tools/commentate.py; all labels/heads/
  notes land unchanged.  1567 entries keep review credit (`carried_from: round-3`); 4 reviewed this
  round: BonusMessageTable (now 18 entries, $C8C0-$C8D1), the RandomItemBonus/PickBonusMessage code
  (head revised for the entry-17 path), and the two parts of the bank-15 record $E6F2-$E765.
- Removed the stale unknown notes for $C8D1 and $E764-$E765.
- Totals: 2131 code labels, 412 block comments, 243 symbols, 406 routine units; 7 unknown bytes noted.
- Verification: commentary.py verify -> ok, byte_identical true (game.asm sha256 982ddf67...e3b6);
  reading copy refreshed (commentary/reading-after.asm).  editorial_audit pending.

## Round 5 (2026-12-02) - final commentary and editorial acceptance (checkpoint pass-005)
- Map changed (pass-004 -> pass-005; only 7 B of lead L-026 moved from Unknown to Data/Manual by the
  user-directed fallback).  The whole round-4 commentary/ was moved to analysis/round-4/commentary/
  (plus analysis/round-4/labels-round4.json); commentary/ re-prepared from pass-005 (prepare:
  byte_identical true; 1571 scaffold entries; 0 Unknown entries).
- Carry-forward: notes/*.ann copied and re-applied by analysis/tools/commentate.py; all labels/heads/
  notes land unchanged.  1517 entries keep review credit (`carried_from: round-4`); 54 entries whose
  source text changed this round were re-reviewed (`reviewed_in: round-5`), including the 5 fallback
  entries (each with a ManualFallbackData_<offset> unit stating the manual fallback).
- Fallback bytes: per-run notes rewritten ("generic data, meaning unknown; user-directed manual
  fallback, not evidence-backed; may be an unreferenced RTS/stub per L-026"); stale unknown notes and
  the file-header "Unknown blocks" line replaced.
- Final editorial fixes (see commentary/editorial-audit.md): address-bearing routine names replaced
  (SetPartAnimD8C1/DDC1 -> SetPartAnimFromSetA/B, SetObjFrameFromD8C1 -> SetObjFrameFromSetA,
  SetObjFrameFromTable -> SetObjFrameFromSetB, JumpSetObjFrameFromD8C1 -> JumpSetObjFrameFromSetA,
  CallBank11Ba8a -> CallDrawSpritePicture, FillFF24 -> WriteBlankTiles24); six bank-14 animation
  tables and four bank-9 ObjRecord tables labelled; APU channel registers $4000-$4003/$4010 named;
  AttrAddrLo widened to 5 bytes ($0F no longer raw); FloorMap-2 operand explained; 10 address-only
  cross-references in heads replaced by labels; 9 heads added to small helpers; a stale round-history
  note removed; the bank 12/13 seam continuation of ScriptTintAndMove now has a review unit.
- Totals: 2131 code labels, 421 block comments, 243 RAM symbols (+5 new APU hardware names), 840 review units.
- Editorial audit recorded (review.json editorial_audit = reviewed; commentary/editorial-audit.md).
  `commentary.py audit`: ok, byte_identical true, 1571 regions / 840 units reviewed.  `verify`: ok,
  byte_identical true; game.asm sha256 bdf6757d0d24ab00d4b254a1171bda5b3609614f2b7e7b25917608843c186a23.
  Reading copy refreshed.  Deferred ranges: none.  Classification: 262153 B evidence-backed + 7 B manual
  fallback (not evidence-backed), 0 unknown.

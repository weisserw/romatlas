# Commentary progress

## Round 1 commentary (2026-12-07) — complete for current classified source

Baseline: prepared from checkpoint round-01-disassembly (map sha256 6cdba8a6...), frozen in
before/ and reading-before.asm.

Method: source/game.asm is produced from the frozen before/game.asm plus the annotation files in
notes/ by tools/gen.py (labels, symbolic operands, comments and merged .org blocks only; bytes are
unchanged). Edit notes/*.txt and rerun `python3 tools/gen.py`, then `tools/review.py` (refreshes
review.json records) and `commentary.py verify`. Hand edits to source/game.asm are also allowed but
are overwritten by a regeneration; keep notes/ as the record of naming/comments.

Scope covered: all classified code (banks 3-7, 12,825 instructions) and all classified data
(header, vectors, bank table, jump tables, CHR page runs in banks 0-2); all phase-1 unknown ranges
carry boundary/role notes or the names of the tables code reads from them.

- 398 global routine/entry labels, 1,228 local branch labels (1,142 descriptive, 86 generic
  @skip/@loop/@return inside already-described routines), 221 data-table labels, 0 auto names
  (no Sub_/Data_ fallbacks left), every operand into RAM, registers, ROM tables and
  runtime-banked windows is symbolic. RAM map: notes/ram.txt (zero page, object arrays
  $0600-$07FF as 16-slot fields, HUD/VRAM buffers, sound driver state).
- Jump tables emitted as .lobytes/.hibytes/.word of handler labels (object handlers, player states,
  block handlers, boss/spider/thrown-block phases, pickups, sound command tables, vectors).
- review.json: all 496 scaffold entries reviewed with summary/source; 596 units.
  editorial_audit remains pending (final acceptance is a separate gate).

Verification: `commentary.py verify` ok, byte_identical=true (verification.json;
analysis/round-01-commentary-verification.json). Reading copy refreshed (reading-after.asm).

Interpretations are tentative where noted in source comments ("probably", "inferred",
"mechanics only"); see uncertainties.md.

## Round 2 commentary (2026-12-07) - complete for current classified source

Input: checkpoint round-02-disassembly (map sha256 206d783e...). The map changed, so the whole
round-1 commentary was preserved under analysis/round-01/commentary/ and a fresh baseline was
prepared (commentary.py prepare, byte-identical). notes/ and tools/ were carried over and
re-applied to the new before/game.asm; all 528 round-1 regions survive unchanged in the new map
(none removed), so names/comments carry by physical address. 129 new regions (100.00% of the
ROM classified except bank 3 $8512-$8513).

Scope: every region of the new map (529 scaffold entries) - carried code/data re-verified in the
regenerated source, plus all new code and data:
- New code (bank 7): VerticalSectionScroll step routines $CA4A-$CC84 (SectionStepFirstHalf,
  SectionStepSecondHalf, SectionStepSecondHalfUp, BuildSectionRow, SetSectionRowHeaders,
  SectionStepRightNeighbour/LeftNeighbour, DrawNeighbourHalfRow), HandleRespawn's respawn path
  $DC68-$DD22 and SetCameraFromRespawnCode $DD4E, final-sequence tail $D6CE, FinalSequence tail
  $E1EC, CheckSectionBelow tail $E8DF, ObjType3F_Runner tail $FD96, and uncalled routines
  DisableNmiOutput/EnableNmiOutput, FillRamPages, JumpTableInline, LatchSlideFromJoypad,
  SetObjSpeedYFromTable, EndTask/EndCurrentTask. Bank 4 Bank4_FinalSequenceActor end $BE73,
  bank 6 ObjType0A_FallingBlock continuation $8893.
- New data: role/format notes and labels for CHR page runs (banks 0-4), LevelGfxBank metatile and
  block tables (banks 1-3), sound tables/header table/sound data (bank 3), screen records and
  messages (bank 4), sprite frame/layout/animation tables and text tables (bank 5), spawn tables,
  spawn lists/templates and small handler tables (bank 6), bank-7 tables, fills.
- Notes files: notes/r2_b7.txt (new bank-7 code), notes/r2_data.txt (data notes), notes/
  r2_labels.txt (renamed generic labels); b012.txt rewritten (bank headers and data notes).
- gen.py: emits header comments for data labels and an iNES header note; show.py added.

Corrections to round-1 material (concrete defects found):
- Sound priorities: music uses the LOW nibble of the header/SndPriority, effects the HIGH nibble
  (round 1 had them swapped); command $FE stops effects (StopEffects) and $FF stops music
  (StopMusic) (round 1 had $FE = stop music, $FF = stop all).
- PlayerDying renamed RespawnRequest and HandlePlayerDeath renamed HandleRespawn: codes $80-$86
  are door warps from ObjType2F, not deaths; ObjType2F description corrected.
- Stale "unclassified/not yet classified" remarks removed from VerticalSectionScroll,
  FinalSequence, ObjType3F_Runner, Bank4_FinalSequenceActor, HandleRespawn, b7e/b7w notes.
- ColumnPpuLow/High renamed MetatileRowPpuLo/Hi (they are row addresses).
- 44 generic @skip/@loop labels renamed descriptively (remaining generic: 48 @return on RTS).
- VramListB narrowed to $0440-$045F; SectionStageTop/Bottom ($0460/$0480) and TempC ($0C) added.

Counts: 421 global code labels, 1,250 local labels, 291 data labels, 0 auto names.
review.json: 529/529 entries reviewed, 894 units; editorial_audit pending (final acceptance).

Verification: commentary.py verify ok, byte_identical=true (verification.json;
analysis/round-02-commentary-verification.json). Reading copy refreshed (reading-after.asm).
Deferred ranges: none.


## Round 3 commentary (2026-12-07) - complete for current classified source

Input: checkpoint round-03-disassembly (map sha256 9d554f63...). The map changed in annotations
only (evidence notes on ObjSpeedTable/FindSolidObjectX, $E521 confidence 0.6 -> 0.8); byte
classification is identical to round 2 (131,086 / 131,088; bank 3 $8512-$8513 unknown).
The entire round-2 commentary was preserved at analysis/round-02/commentary/ (diff -r identical)
and a fresh baseline was prepared (byte-identical). The new before/game.asm is identical to
round 2's, the 529-entry scaffold has the same ranges, and notes/ + tools/ regenerate the
round-2 source exactly, so all names/comments/review carried by physical range and were
reverified (regenerated source compared, 0 auto labels).

Edits (notes only):
- L-R3-03: EnterSubMap / SubMapSpawnIndex / Land (ram.txt) / bank-0 header: sub-maps are maps
  7 and 8 only ($81/$82); map 6 and LandGfxBankTable entry 6 are never selected; the RTS at
  $DFCE is never read as data.
- L-R3-01: HoppingThief header + end-of-line comments at $ACE2/$ACEA, SetObjSpeedXFromTable,
  ObjSpeedTable and FindSolidObjectX notes: entry 1 = $F332-$F333 (lda #$00), effective speed
  $00A9, intent unknown.
- L-R3-02: LatchSlideFromJoypad: confidence 0.8, the four constraints, reachability unknown,
  not dead.
- Run-time context: FinalSequence, ShowEndingScreen, TreasureCollected and DamageBoss note
  that the ending / land clear / boss rooms were observed only under RAM patches (S04/S05/S08).
- uncertainties.md updated accordingly. review.json refreshed (529/529 reviewed, 894 units;
  editorial_audit pending).

Verification: `commentary.py verify` ok, byte_identical=true (source sha256 c79f5b19...;
analysis/round-03-commentary-verification.json). Reading copy refreshed.

## Round 4 commentary + final editorial acceptance (2026-12-07) - complete, audit passed

Input: checkpoint round-04-fallback (map sha256 8673f67a...). The only map change is physical
50466 len 2 (bank 3 $8512-$8513), now Data/Manual/0.5 by explicit user-directed fallback (not
evidence). Round-3 commentary preserved at analysis/round-03/commentary/ (diff -r identical);
fresh baseline prepared; notes/tools carried and regenerated source reverified (only intended
diffs). Edits: Bank3_Unk8512 label + fallback note (b012.txt); gen.py drops phase-1 region
description lines; SetCameraFromTable callers; ObjType0E_Carrier "Up" fix; review.py data-unit
and pointer-table summaries quote source notes; uncertainties.md round-4 entry.
editorial_audit recorded reviewed. `commentary.py audit` passed (529 regions, 895 units,
byte_identical=true, source sha256 d2f91afa...; analysis/round-04-commentary-verification.json).
Deferred ranges: none. See analysis/handoffs/round-04-commentary-final.md.

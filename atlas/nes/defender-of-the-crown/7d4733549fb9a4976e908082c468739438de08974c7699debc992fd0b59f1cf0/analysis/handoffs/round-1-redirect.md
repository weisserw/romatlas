# Round 1 redirect handoff (attempt r1-a1)

Recommendation: **another disassembly/commentary/redirect round is justified (ready leads: L-008, L-009,
L-010, L-011, L-012, L-013).**

- Input checkpoint: pass-001 + round-1 commentary (77.26%: 202548 / 262160 classified, 59612 unknown).
  Redirect changed no map, state, source or ROM. Research: analysis/redirect/r1-a1/ (tools/, proposals,
  ledger, captures.md); durable captures/snapshots: traces/redirect-r1a1/.
- Proposed with exact bounds: 52658 bytes (L-008..L-012) + 6363 bytes generic-data candidates (L-013);
  591 bytes retained unknown with reasons (L-014). Full complement: analysis/redirect/r1-a1/unknown-ledger.json
  (every unknown byte has a disposition). Machine-readable runs: proposals-banks10-14.json (+ extra.json).

## Findings
1. **Input contract / gameplay (L-006 verified).** JoypadNibbleMap gives game bits Up $01, Down $02, Left $04,
   Right $08, A $10, B $20, Start $40, Select $80. Buy Army / Transfer rows: A selects a row, Right adds, Left
   removes (6-frame repeat), A leaves. Round 1 failed because the pointer was on Catapults (zone 2, cost 15)
   with 11 gold. Bought 7 catapults with gold patched to 200.
2. **Later game reached with RAM patches (artificial state):** field battle (S-010), siege with ammunition
   menu, catapult scene and siege battle (S-011), victory ending with coronation scene and title (S-012),
   plus the lost and other-Saxon endings (S-013). Ending shortcut: the owners of LordHomeTerritories+3..5
   (territories 11, 13, 15) at $B4+t set to one owner, then Pass, so EndOfTurnUpdate sets GameOver.
   Vacant-territory moves end the turn through FieldBattle_Next (really "occupy territory").
3. **Music (L-008):** each 16K bank 10-14 starts with its own song block. The header at $8000 has the
   pattern-table table, the note-base table and 4 channel sequence tables. Sequences use commands 0-3, and
   pattern streams use instrument bytes (bit 7), 2-byte notes and an $FF end. The parse is contiguous
   (bank 11 $8000-$821A, 12 $8000-$87EC, 13 $8000-$8463, 14 $8000-$8296). The highest instrument id is 15,
   which settles Q-2: InstrumentTable has 16 records at $F7F0-$F86F. $B800-$BFFF in banks 10/12/14 is not
   music. It is a shared 49-shape table.
4. **Shape sets (L-009):** the banks of all 18 sets come from SelectShapeSet call sites and PortraitBank.
   Each set has a header, lo/hi tables, shape records and attribute bytes, and the gaps between records
   match exactly. Tile-graphics extents come from dense referenced tile-id ranges. This totals 42049 bytes
   (29904 graphics + 12145 tables/shapes) with 0 conflicts with the classified map. Set 0 = $CB68-$CB78.
5. **Scenes and scripts (L-010):** SceneTable entries begin exactly at unknown-range starts. Scene records
   are 35 bytes + 14 × objects. Scripts were walked with the ObjectTick opcode operand sizes (table in
   tools/scripts.py). This yields 3434 data bytes plus script natives (336 code bytes). The bank-14
   natives $9648-$966D and $9674-$9686 were observed fetched in the siege capture.
6. **Title picture (L-012):** descriptor 19 (GameFlow `lda #$13 / ShowPicture`) is the title. Its screen
   record is at bank 13 $A940-$AD5F and its CHR starts at $AD70. Shape set 14 reuses the same tiles, and
   the 8K CHR copy runs on into fixed-bank code, which is not a structural extent.
7. Q-1: StepDelays $CE94-$CE97 (index 0-3) is ready (L-011). Q-3 and Q-4: these are unreferenced code-like
   fragments with no reference anywhere in the ROM and were never fetched (L-014).
8. Commentary corrections for the next commentary pass: TerritoryFlag57A is the per-territory **catapult**
   garrison (Buy Army adds catapults there; Transfer moves LordCatapults). FieldBattle_Next means "occupy
   territory". Bank 14 $990B-$9912 holds Buy costs 1/8/15/20 followed by garrison-array offsets 0/19/38/57.
   The descriptor-19 note should say "title picture".
9. Captures (captures.md): every ROM data read in banks 20-29 lands in classified data, r1-a1 proposals or
   L-013 candidates. The only fetches inside unknown bytes are the L-010 bank-14 natives.

## Ready leads (analysis/leads.json)
| ID | target | evidence | recipe | gain |
|---|---|---|---|---|
| L-008 | music blocks banks 11-14 | tools/music.py parse; capture reads | annotate "music" runs from proposals JSON as Data | 5164 B |
| L-009 | shape sets 1-17 tables, shapes, graphics | tools/shapes.py; exact attr gaps; reads | annotate shapeN:table/gfx runs | 42049 B |
| L-010 | scene packages + natives | tools/scripts.py; siege fetches | Data for scene runs; Code for natives (bank 14 Observed, others Static) | 3434 + 336 B |
| L-011 | $CB68-$CB78, $CE94-$CE97, $F7F0-$F86F | consumers; max instrument 15 | annotate Data | 149 B |
| L-012 | bank 13 $A910-$B93F title picture | descriptor 19, palette at $A940 | annotate Picture19Screen/Chr | ~2.6 KiB new (4096 incl. overlap with L-009) |
| L-013 | generic-candidate rows of unknown-ledger.json | uniform fill / tables / frame-table tails; capture reads | annotate Data (Static) per row | ≤6363 B |
Consumed/superseded: L-001→L-008, L-002→L-009, L-003→L-010, L-004→L-012/L-013/L-014,
L-005→L-011/L-014. L-006 verified. L-007 unchanged (review). L-014 is review, not ready.
Overlap note: the bytes of set-14 graphics $AD90-$B7CF are the same bytes as the picture-19 CHR. Annotate
them once (one region with both roles in its comment).

Reproduce: `python3 analysis/redirect/r1-a1/tools/combine.py && python3 .../proposals.py && python3 .../ledger.py
&& python3 .../ledger2.py` (static, ROM read only); evalcap.py checks captures.

## Scenarios
S-005/S-006 updated (contracts understood), S-009 superseded by S-010 field battle, S-011 siege,
S-012 victory ending + title, S-013 lose/Saxon endings (all visited, artificial state).
Snapshots: traces/redirect-r1a1/snap_{buy,move,fb1,siege1,end_pre}.json. Not done: the rescue-a-lady
sequence was offered (field montage) but not chosen. It is reachable from snap_fb1 by pointing at "Rescue her".
This is deferred because its code (RescuePortrait, scene/shape set 16) is already statically covered by
L-009/L-010, so it would add only Observed provenance.

## Rejection review (L-014, 591 bytes retained unknown)
- Claim considered: the fragments are code (fixed bank $C78C, $D06A-$D07D, $F799-$F7AD, $F7ED-$F7EF,
  $F870-$F918, $F985-$F9B3, $F9FC-$FA0C, duplicate RTS bytes, $FFF6; bank 11 $B49F-$B4AE; 12 $96F4-$9722;
  13 $A2CF-$A31F, $BC1F-$BC3E; 14 $9C87-$9CA6; 16-byte bank-9 picture slack holding stale bytes).
- Decisive evidence: a whole-ROM search for JSR/JMP/word references found none (the $F985 hits are inside
  SndPlayNote operands). There is no ObjOp table entry for $D06A-$D07D. Scene-script natives were fully
  enumerated and no fetch occurred in 7 captures plus round 1.
- What it rules out: a known caller or dispatch entry. It does not rule out that the bytes are code.
- Independent constraints together: several routines are internally coherent and match neighbouring
  engine conventions (F8F0 SFX-by-index → SndPlayNote; F985 allocator; F9FC delay + APU enable;
  C78C clears Var3E). Others are misaligned duplicates (F799) or $FF fill (F880-F8EF).
- Strongest competing interpretation: stale assembler leftovers, i.e. dead code. That is still code
  structurally, not data.
- Proposal or revised test: disassembly may classify the coherent routines as Static code at reduced
  confidence (same treatment as L-007). Leave misaligned or stale fragments and $FFF6 unknown. Reopen only
  if a pointer table or observed fetch turns up.

## Deferred / not pursued (reasons)
- Bank 13 $8464-$84FF (music-like note pairs ending $FF, after the parsed song block): no song references
  it. It is listed as an L-013 generic candidate because its content is visibly non-code note data.
- Exact per-opcode script semantics beyond operand sizes are not needed for the code/data split. They
  belong to commentary.
- Boot/charsel recapture was dropped because those paths were already observed in round 1 and the capture
  cost is about 0.5 s/frame.

## Toolkit
TI-004 (new, minor): analysis.coverage/contexts next_offset never null at end of pages. TI-001..TI-003 unchanged.

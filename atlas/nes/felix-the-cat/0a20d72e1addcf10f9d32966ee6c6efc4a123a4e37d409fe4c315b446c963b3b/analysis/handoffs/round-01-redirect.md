# Round 1 — redirect handoff (attempt r01-a)

Status: **complete — new ready leads → run another disassembly round.**
Input checkpoint: pass-001 (maps/current.json == maps/pass-001.json, byte_identical
true; 66630 unknown bytes). No map, source, ROM or toolkit change in this phase.
Research directory: analysis/redirect/r01-a/ (tools/, proposals.json,
level_structures.json, residual_after_proposals.json, scratch/ = disposable).

## Scope
Commentary questions 1-5, open leads L002-L009, the unknown complement of every
bank. Method: static parsing that follows the commented consumer routines exactly
(record strides, terminators, operand counts, table adjacency), cross-checked
against phase-1 Observed reads and the existing map (no overlaps with code).
Runtime: ending and boss shortcuts via RAM (scenarios S005/S006).

## Findings (all proposals in analysis/redirect/r01-a/proposals.json; regenerate with
`python3 analysis/redirect/r01-a/tools/proposals.py`)

| Lead | Role | Unknown bytes | Key evidence |
|---|---|---|---|
| L010 | level map structures, banks 4-11, 13 | 40538 | LoadLevel/DecodeMapColumn grammar; column definitions pack with no gaps; all prior Observed reads inside |
| L011 | bank 0 level header table $8268-$8567 (24x32), $8053-$8064, $823B-$8242 | 638 | LoadLevelHeader / LevelSetupSubAreaExit indexing |
| L012 | bank 0 sound-driver code (SFX handlers, special cmds, stream cmds, env cmd $FC) + dispatch tables | 1268 code + 166 data | tables end exactly at first target; static traversal clean |
| L013 | music streams bank 1 + bank-0 sound tables | 8060 | song table $A016 (16 songs), stream grammar parse with 0 issues |
| L014 | bank 13 boss handlers (types $26/$27) + tables | 1739 code + 114 data | state lists $A116/$A12C; traversal clean |
| L015 | bank 12 tables incl. ending text $84B7; $977A routine (code candidate) | 229 (+207) | absolute indexed readers |
| L016 | bank 4 demo input streams $8000-$8201 | 514 | 257 (count, pad-mask) pairs |
| L017 | bank 8 palette records/palettes | 209 | UpdatePalettes tables |
| L018 | bank 2/3 animation data (partial grammar) | ~3690 (not in proposals.json) | GetAnimFramePtr chain; needs refinement |

Total in proposals.json: **53682 bytes** (unknown would fall 66630 -> 12948 if all
accepted). Residual ledger: analysis/redirect/r01-a/residual_after_proposals.json
(banks 2/3 12089, bank 8 $8000-$82F1 754, ~100 bytes of small residues).

Conflicts disassembly must resolve: phase-1 Observed **data** at bank 0 $9801-$9802 and
$9014-$9015 are instruction bytes of statically decoded handlers (LDX #$04; STA
operand) — likely artefacts of the <=4-byte merge rule; reclassify as code.

## Ready leads (expected ranges)
- L010 (banks 4-11,13; 38 intervals), L011 (bank 0 $8053-$8064, $823B-$8242,
  $8286-$8567 islands), L012 (bank 0 $8893-$9938 handler gaps, tables $890A, $8CA5,
  $8E93, $92EF + records), L013 (bank 1 $A016-$BFA6; bank 0 $91B8-$92A4,
  $9A0C-$9FFF minus code), L014 (bank 13 $A0E4-$A82B), L015 (bank 12 $80E9,
  $84B7, $8AA5, $935C, $9FEC-$A01B; code candidate $977A-$9848), L016 (bank 4
  $8000-$8201), L017 (bank 8 $8430-$86CF islands), L018 (banks 2/3, refine first).
Superseded: L005, L006, L007 (by L010-L014). L008 partly by L015.

## Runtime milestones (analysis/scenarios.json)
- Ending (S006): from round 1-1 play, RoundIndex=$16, GoalReached($03B7)=1,
  TimeDigits($03A9-$03AB)=$10 x3 -> HandleTimeUp -> NextRound -> RoundIndex $17,
  EndingFlag($041F)=1, GameMode 7: **ending scene reached** (Felix flying to Earth,
  "FELIX THE CAT"; evidence/end4_2.png, end4_5.png). Traced run stopped at +360
  frames (slow), credits not yet observed; recipe in L003. Writing GameMode $28
  directly has no effect.
- Boss (S005): NextRound shortcut into the x-3 round, then MaxXHi($03CF)=page and
  time-up death so LoseLife sets the checkpoint near the round end: restart at page
  $0C of 1-3 works (evidence/boss02_b.png); Felix died again before the boss (S005
  attempted). Static boss decode (L014) does not depend on it.

## Rejected / blocked / deferred
- Direct GameMode write ($28=6) to force the ending: rejected (no effect, S006 notes).
- L018 animation: model incomplete for the shared list $8238 (Felix and others use
  control bytes >= $C0) — deferred to refinement, not rejected.
- Bank 2/3 other structures (story/title screen data $840B-, $8F68-, $B3C1-): no
  consumer traced yet; next method = read-trace the story scenes (StoryScene, world
  intros) and the ending scene with bank 2/3 range filters.
- Bank 8 $8000-$82F1: title tables (SetTitleColourVariant $80E5) — needs a title
  read trace (power-on to frame ~420, Read filter [0x10010,0x10302)).
- Bank 1 $A000-$A015 (22 bytes, 5-byte records?) and $B0A2-$B0AA (orphan stream
  fragment): no consumer found; low value.
- Fixed-bank residues (L004, 23 bytes) and $8568-$8570 JMP vector block (no caller):
  unchanged; optional static-code candidates.

## Unresolved questions
- Meaning of header bytes $1E-$1F and LevelHeaderBytes; ObjTypeTable bytes 0-1 (L009).
- Whether music tempo state carries across songs (SndTempoScale not reset; parse
  assumed each stream sets D4 first — confirmed by zero parse issues).

## Recommendation
**New ready leads → run another disassembly round** with L010-L017 (and L018 after
grammar refinement), then commentary and redirect. Terminal review not required.

## Toolkit
No new toolkit issues found in this phase (TK-001 workaround `buttons` array used). All servers started here were stopped.

## Continuation (same attempt r01-a)

Status: **complete — combined ready batch L010–L021 → run disassembly round 2.**
Same input checkpoint pass-001 (no map, source, ROM or toolkit change). New files in
analysis/redirect/r01-a/: tools/anim2.py, vramtpl.py, rle.py, screens.py,
proposals_cont.py (→ proposals_cont.json), consistency.py, t8.py, t8ctl.py, ending2.py,
readgap.py; residual_after_cont.json; evidence/ (anim2_report.txt, screens_report.txt,
consistency.txt, t8_trace.txt, reads_title_power_on_420f.json, title.png, end2_*.png).
The interrupted worker's partial read streams (rd*.jsonl, single 30-frame chunks only)
were superseded and deleted; its reads_title.json was complete (written after the
420-frame trace returned; ranges banks 2/3, 8, 12) and was promoted to evidence.

### Findings
- **(c) L018 refined.** AnimateObject treats $00 and $80-$FE as jumps (AND #$3F), so
  $C0-$FE are ordinary jumps. The real problem with list $8238: 8 of its 100 words
  (and $83D2 entry 0) are placeholder anim slots pointing at $840B, which is a
  metasprite (used by frame list $8452), not a frame list. With strict validation
  (backward/self jumps only, metasprites 1-24 sprites) and list extents bounded by the
  next list start / first non-pointer word, the model covers **9441 unknown bytes**
  (was ~3690), 0 Code overlap, no double roles.
- **(a) Bank 2/3 screen data found statically via VRAM command templates.** Template
  layout (12 bytes, from NmiRunVramQueue) decoded: fixed-bank templates $E8A8/$E8B4/
  $E8C0/$E8D8 queue type-3 RLE streams in pair 2 at $B226/$B3C1/$B780/$BADA; each
  decodes to exactly $400 bytes and they tile the area; $BA5F-$BAD9 is an
  unreferenced fifth stream (also exactly $400) filling the gap. StartTextMessage
  tables $BE22/$BF46 (6 entries each) point to 12 contiguous $00-terminated messages
  $BC9A-$BF45; templates $BF52/$BF5E/$BF6A end exactly at $BF75 (**L019, 2432 bytes**).
  So $B3C1 = RLE nametable, $840B = metasprites, $8F68-$90F5 = animation data (inside
  L018). Consistency: all 1236 non-code title reads in banks 2/3 and bank 8
  $8000-$82F1 fall inside the model; 3149/3685 Observed bank 2/3 data bytes lie in it
  (rest is already-classified $B568-$B77F).
- **(b) Bank 8 $8000-$82F1 fully explained (L020, 754 bytes):** title SpawnObjectList
  at $8000 (3x5 + $FF), templates $8010/$801C, tile blocks $8028-$80E4 (exactly the
  union of the 36 colour-variant sources, no holes), variant table $80E5-$8198
  (36 x 5: width, rows, PPU lo/hi, src lo — completes a type-1 command), RLE title
  nametable $8199-$82F1 (exactly $400, ends at code $82F2). Natural power-on title
  trace: 0 Instruction/Fetch records in this range over 420 frames (positive control
  on $82F2-$842F: 4304 records).
- **(d) Residues (L021, 252 bytes, generic data):** bank 1 $A000-$A015 and
  $B0A2-$B0AA (bank 1 has no code; record/stream-like patterns), bank 2/3
  metasprite-format blocks not reached by validated frame lists ($8C15, $8D79,
  $8D9C, $91C0, $AA8F) and $B1F7-$B225, plus bank 12 $8F95-$8F99 (table read by
  FelixAttack_Swing, bounded by neighbouring data regions).
- **(e) Ending run longer:** S006 route run 2400 frames (tools/ending2.py, ~2.7 fps):
  'FELIX THE CAT' over Earth at +600, then a static 'THE END' screen from +1200 to
  +2400 (identical frames); no credits roll without input (evidence/end2_*.png,
  ending2.txt; scenarios.json S006 updated). L003 closed as done.

### Combined ready batch (estimated unknown bytes)
| Lead | Bytes | Where |
|---|---|---|
| L010 | 40538 | level maps banks 4-11, 13 (proposals.json) |
| L011 | 638 | bank 0 level header tables |
| L012 | 1268 code + 166 data | bank 0 sound driver |
| L013 | 8060 | music streams bank 1 + bank 0 tables |
| L014 | 1739 code + 114 data | bank 13 boss handlers |
| L015 | 229 (+207 code candidate $977A) | bank 12 tables |
| L016 | 514 | bank 4 demo input |
| L017 | 209 | bank 8 palettes |
| L018 | 9441 | banks 2/3 animation data (proposals_cont.json) |
| L019 | 2432 | bank 3 RLE nametables, story text, templates |
| L020 | 754 | bank 8 title data |
| L021 | 252 | generic residues banks 1/2/3/12 |
| **Total** | **66561** | unknown 66630 → 69 if all accepted (residual_after_cont.json) |

### Remaining deferrals (with reasons)
- 69 residual bytes (bank 0 $8568-$8570 JMP-vector block, 1-11 byte islands in banks
  0, 1, 4, 6, 12-15): reduced prospect — each is a single byte or tiny fragment between
  classified regions with no consumer; left for disassembly's static code/data
  decision (L004).
- Read-tracing story scenes / world intros: no longer needed for classification —
  the static template/grammar model explains every observed read in banks 2/3; only
  the natural reachability of the unreferenced $BA5F stream and the L018/L021
  placeholder targets remains open (reachability, not classification). Emulator speed
  (~2.7 fps under any trace) makes broad scene traces expensive for that small gain.
- Boss fights (L002/S005): not retried; static boss decode (L014) does not depend on it.
- Unresolved meaning: L009 header bytes, $B568-$B77F format (already classified).

### Recommendation
**Run disassembly round 2 with the combined ready batch L010–L021.** Terminal review
not required yet. All servers started in this continuation were stopped. No new
toolkit issues.

# Redirect attempt r3-a1 (round 3 redirect) - research record

Input checkpoint: pass-004 (maps/current.json == maps/pass-004.json, map sha256 19e7ad9c...7d9b,
262160/262160 classified, 0 unknown). Commentary round 3 verified (source sha256 fbbe5805...f423).
ROM, map, state, commentary source and configured binary untouched. Backups of the lead files as
found: leads.before.json, scenarios.before.json.

Tools (tools/): tracerun.py (chunked novelty-sampled tracer, shared daemon or PRIVATE=1 serve),
fidelity.py (fetch/read vs map check), provsum.py (Static-code regions with new fetches),
whoreads.py (find the instruction issuing a given ROM read), gold.py (gold-dragon Area_Advance test),
runall.sh / rungold.sh (exact run lines). Selected frames: frames/. Trace JSONs and run snapshots
were scratch (scratch/r3a1/), summarised here and in traces_summary.json, then removed.

## Method (task 1: fidelity trace of the late-game route)

Full tracing costs ~13x (about 2.6 traced frames/s), so tracerun.py runs each 60-frame chunk
untraced after a named snapshot and replays it traced when the chunk shows a new MainState /
AreaIndex / object type (novelty) or every K-th chunk. Replays are deterministic (policy depends
only on RAM + a step counter restored with the snapshot; the a12 run reached the ending at
f11880, identical to r2-a1). In traced chunks the coverage/context/edge aggregates are merged and
CPU ROM Read detail is captured for 3 policy steps (18 frames) in banks 0-13 and 1 step in the
fixed banks. Every traced opcode fetch is compared with maps/current.json (region kind, linear
decode instruction starts from each Code region start, CPU address / effective PRG bank of the
region view). Every CPU ROM read is classified: byte of an executed instruction, hardware dummy
read (after 1-byte opcode, next opcode of a branch, page-crossing taken branch, page-crossing
indexed read), or data read (by region kind).

Runs (artificial survival patch $4D=$1F,$51=3,$50=$80 each 6 frames in 'prog' policy; see
tracerun.py docstring):
| tag | start snapshot | policy / patch | frames (traced) | fetched opcodes | ROM read offsets |
|---|---|---|---|---|---|
| a9 | r2-a1 idx9_start | prog, touch=8b, K=4 | 1500 (720) | 3975 | 5999 |
| a10 | r2-a1 idx10_start | prog, touch=8b, K=6 | 21000 (4500) | 5530 | 11168 |
| a12 | r2-a1 idx12_after_boss1 | prog, K=6, stop at $1A | 11880 (2400) | 5006 | 8156 |
| end | r2-a1 ending_start | idle, K=4 | 10800 (2760) | 2007 | 3889 |
| g12 | r2-a1 idx12_after_boss1 | prog, patch $54=0, K=12, stop $1A | 3780 (660) | 4545 | 6184 |
| gend | g12 end (gold ending) | idle, K=6 | 10800 (1800) | 1272 | 2678 |
| pro | analysis/snapshots/stage1_start | auto (no patch), K=6, stop $16 | 1380 (480) | 3673 | 6561 |
| gold6 | r1-a1 area8_stuck_room | gold.py, patch $54=0,$47=6 | 600 (600, fetch only) | 4575 | table range only |

Union: 6964 distinct fetched opcodes, 18888 distinct ROM read offsets. Route milestones were
reproduced deterministically (9->10 f1200; 10->11 f840, ->13 f2640, ->12 f7080, multi-head
dragon boss f8880-f18960; final boss -> $1A at f11880 exactly as in r2-a1).

## Results

Fidelity (tools/fidelity.py on all 8 r3 traces + legacy trace_r1b, r1-a1 trace_bt0/trace_end1):
- Fetches in Data/Image regions: 0. Fetches at a non-instruction-start inside Code: 0. Contextual
  roots whose CPU address / effective PRG bank disagree with the region view: 0 (all 'ok').
  Linear decode of all 652 Code regions ends exactly at each region end.
- ROM reads not part of an executed instruction: all in Data regions, except hardware dummy reads,
  each explained: after 1-byte opcodes (PC+1), next opcode of branches, taken branches crossing a
  page (old PCH/new PCL: e.g. bank 13 $AC02 from `bcs $AD02` at $ACD7, found with whoreads.py),
  and page-crossing indexed reads (e.g. bank 15 $E22D/$E28D/$E2E1 from `lda $E2D2,y` at $E26A:
  ObjOpTableHi indexed past $E300). 0 unexplained data reads in Code.
- Conclusion: no conflict; no lead from fidelity.

Task 2 (whole-bank data and large L010 ranges vs the new traces, traces_summary.json):
- Whole-bank Data banks 0, 2-10, 12: 0 fetches each. Data reads (distinct offsets) in banks 0 (818),
  2 (286), 3 (1226), 4 (841), 7 (534), 8 (238), 9 (1794), 10 (1455), 12 (1177); banks 5 and 6 had no
  read in the sampled read windows (bank 5/7 are copied by PPU command $32 in MS0E/MS1F; bank 6 has
  no late-game reader observed). Absence of reads is not a conflict; nothing contradicts data.
- Large L010 ranges: bank 1 $AA2E-$BEFB (85 read offsets), bank 11 $AE4F-$BFFF (324) and
  $A084-$A5DC (100), bank 13 $AF63-$B38C (385) and $BDF3-$BFFF (45), bank 15 ObjOpTableHi/Lo (33/33):
  read as data, never fetched. bank 14 $C58A-$C69D and bank 1 $BEFC-$BFFF fill: neither read nor
  fetched in these runs (round-1 reads/uniform fill remain the evidence).
- Static-provenance Code regions that now contain observed fetches: 191 regions / 6465 B (all at
  instruction starts with matching context): optional provenance upgrade, lead L015.

## Task 3: uncertainty questions pursued

### Q1 NextAreaGold extent / gold-dragon route (RESOLVED, commentary lead L014)
Static: Area_Advance gold path `lda NextAreaGold,y` with Y = AreaIndex. NextAreaGold is labelled
6 entries (02 00 03 06 00 00); the following byte (labelled CastleStageMusic[0]) is $0C. The gold
chain from area 0 is 0 -> 2 -> 3 -> 6 -> NextAreaGold[6]. Gameplay_CheckEnd sends AreaIndex >= 6
straight to Area_Advance, so index 6 is read on the gold route.
Runtime (gold.py, private serve): r1-a1 area8_stuck_room.json + one-time patch $54=0 (BlueDragon),
$47=6, steer onto the $8B contact warp: the only read of the table range was file 121253 (CPU
$D995 = NextAreaGold+6) value $0C; f174 MainState $15 with AreaIndex $0C, AreaDisplay $0C; the
card shows "AREA 9 DARK CASTLE" (frames/gold6_card.png); f432 gameplay in the final castle stage.
Conclusion: NextAreaGold has 7 entries; its last entry ($0C) is the same byte as
CastleStageMusic[0]. Gold route = areas 1, 3, 4, 7 then the final Dark Castle stage (AreaIndex 12),
matching "Gold Dragon mode: roughly half the stages" (analysis/gameplay.md). CastleStageMusic
entries 1-8 still have no known reader. No classification change (one Data region 121232..121268).
Artificial (BlueDragon/AreaIndex patched; the gold dragon's natural arrival at area 6 not replayed).

### Q2 Gold-dragon ending (VISITED, artificial)
idx12_after_boss1.json + one-time $54=0, prog policy: final boss defeated, MainState $1A at f3780
with objects $F2/$F5 (blue ending: $F2/$F3/$F4). Untraced 10800-frame watch: picture of the
dragon and the maiden with "I'm scared of the dark, but my sister IRI..." text, then a held
"The End" book; no staff credits (frames/r3a1_gold_ending_mont.png). Start/A/B after the end:
state stays $1A. Traced (g12 + gend runs).

### Q3 Which screens use MS0E / MS21 / MS22 (RESOLVED, natural route, traced)
stage1_start.json (prologue, AreaIndex $0E), no input during gameplay, A/B/Start cycling on screens
('auto' policy, no RAM patch): the dragon dies in the prologue -> MainState $18 (f540, objects
$F1/$F6) -> $22 at f600 with AreaIndex 0 and objects $F0/$F1/$F6/$F9 -> $0F at f720 with objects
$E9-$EB (spawned by MS0E_PictureScreenInit) -> $16 area card at f1380. So MS0E (picture screen) is
part of the new-game sequence after the prologue (static chain MS17 -> MS18 -> MS21 -> type-$F9
script `FF 26 0E` -> MS0E -> MS0F), as the round-3 commentary inferred; it is not the ending.
Natural gameplay with idle input (prologue failure = gold path). Trace 'pro'.

### Q4 Lowest-confidence classifications (L012)
No fetch of bank 13 $B618-$B61A or bank 14 $C15C in any r3 trace (fetch counts 0 for all 8 runs).
$C15C was read once in 'pro' as the RTS dummy read after PixelToNtAddr's `rts` at $C15B
(hardware dummy read of PC+1, not data use). Nothing changes the L012 decision; reachability stays
unclaimed.

### Not pursued (reasons)
- Sound test / continue screen: no unclassified bytes and no uncertainty item whose resolution
  depends on them; the sound driver and continue logic already have Observed coverage in earlier
  traces (provsum shows no conflicts); semantic only.
- PlayerState / Player_StateEvent / opcode meanings (uncertainties.md): need per-opcode
  semantic experiments with no classification consequence; diminishing value for final acceptance.
- MS20_SplitChrZero scene identity: Observed code, semantics only.

## Rejection review (evidence-policy.md)
- Candidate claim checked: "late-game execution contradicts some Data/Image or code-boundary
  classification". Decisive evidence: traces_summary.json (8 runs, 6964 opcodes; legacy traces).
  It rules out any fetch into Data/Image and any mid-instruction fetch along the traced routes and
  any non-dummy data read of Code. It does not prove unexecuted Static code is code; that rests on
  the existing static closure/dispatch-table evidence (L009/L010), which is unchanged.
- L012 ($B618-$B61A conf 0.6, $C15C conf 0.5): decisive evidence remains static (exact bounds,
  operand/contract idioms; r2-a1 notes). New traces add a negative-scope observation only (no
  fetch/read); strongest competitor (orphan data byte/stub) still has no consumer. No revised test
  can supply a caller; keep Code/Static, no reachability claim. Not a blocker.
- Whole-bank data (banks 5, 6 unread here): competing interpretation 'hidden code' has no
  fetch, no reference from the 11k-instruction closure and no bank-select path into $8000/$A000
  execution (round-1/2 evidence); nothing new contradicts generic data.
- Remaining items are semantic (opcode/PlayerState meanings, MS20 scene): no classification
  consequence; not pursued (diminishing value). L014 is a concrete commentary correction; L015 an
  optional provenance upgrade. No terminal classification residual exists (0 unknown bytes).

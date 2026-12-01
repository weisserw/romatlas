# Investigation ledger

## Round 1 disassembly (2026-11-30)

Scope: first pass on a fresh workspace (no baseline before this round). Game identified on screen
as Power Pad "Dance Aerobics" (Nintendo 1988 title screen). Tools written for this pass live in
analysis/tools/ (local helpers, not toolkit changes): `rpcd.py`/`rpc.py` (persistent serve
relay), `ses.py` (emulator helpers, Power Pad injection, autoplay), `d6502.py` (decoder/listing),
`trace_static.py` + `static_run.py` (bank-aware static traversal), `build_code.py`/`gaps.py`/
`refs.py`/`gapref.py` (union with observed coverage, gap/reference review), `regions_data.py`
(hand-reviewed data/padding specs), `annotate.py` (rebuilds the map through map.annotate),
`classify.py` (classification counts), `batch2.py`/`batch3.py` (traced scenarios).

Result: ROM classification 99.99% (98307/98320; 13 unknown); checkpoint pass-001 verified byte-identical.

### Memory map / bank model (structural evidence)

- MMC1, PRG mode 3 (16 KiB switch at $8000, last 16 KiB fixed at $C000). Reset stub at $FFD8 in
  every 16 KiB bank (`sei / inc $FFFF / jmp $FF80`), vectors NMI $FC76, RESET $FFD8, IRQ $C0C0 in all
  four 16 KiB banks. $FF80 writes PRG register value $1E via $FD55 (16 KiB bank 14&3 = 2 = 8 KiB
  banks 4/5) and control $0E via $FD19, then `jmp $BA67` (bank 5, observed).
- MMC1 serial writers: $FD19 control ($9FFF), $FD2D CHR0 ($BFFF), $FD41 CHR1 ($DFFF), $FD55 PRG ($FFFF).
- PRG select trampolines: $FCF7 (A=5 -> banks 2/3), $FCFD (A=6 -> banks 4/5), $FD03 (restore `$23`),
  all through $FD0D -> $FD55. Static traversal assumes the trampoline result for fixed-bank code and
  home-bank context for switchable-bank code; every annotated code view is re-decoded by the toolkit.
- Cooperative task scheduler $FB6A-$FBC9: task table $FBCC (3 records lo/hi/PRG value):
  task 0 = $8000 in banks 4/5, task 1 = $8000 in banks 2/3 (`jmp $A65F`), task 2 = $8003 (`jmp $AEA3`).
  NMI ($FC76) runs sound driver `$8006` in banks 2/3 via $FCF7 and video updates in banks 4/5.
- RTS-dispatch tables found and bounded (see regions_data.py `DT` entries): $81A6 (32, mask #$1F),
  $9D96, $9E8C, $9EC2, $9F2D (3 each), $AB08 (2), $AB15 (5), $AB28 (8), $AB41 (4), $B15C (3).
- PRG bank 0 is entirely $FF; bank 1 is $FF except reset stub/vectors.
- DPCM: sample table $F800 (9 x 4 bytes) => samples $C000-$F270 (all of bank 6 and $E000-$F270 of
  bank 7). Followed by $FF fill to $F7FF.
- RAM routine: $BACF+1..+4 (`sta $4000 / rts`) copied to $0191 and executed there (observed RAM
  fetches at $0191/$0194). Classified as a data template; RAM execution does not prove ROM origin.

### Manual code entries without known callers (Static, reachability unresolved)

- $FD41-$FD54 (7:1D41): fourth MMC1 serial-write routine (CHR bank 1 register $DFFF), same 5-write
  shape as the three called siblings; complete, terminates in RTS. No caller found.
- $F99A-$F9BE (7:199A): self-contained shift-add multiply (A x X -> Y/X), all branches internal,
  RTS terminal, directly adjacent to code at $F9BF. No caller found.
- $FA5B-$FA64 (7:1A5B): alternate entry (`sty $12 / stx $13 / ldx #0 / stx $16 / stx $17`) falling
  through into the called routine $FA65. No caller found.

### Remaining unknown after round 1 (see progress.md for counts)

See analysis/progress.md "Round 1 disassembly" for the final list. Deliberately left unknown:
- 3:0E9E-0EA2 ($AE9E, 5 bytes `08 04 8C 03 60`): no reference; ambiguous code/data.
- 3:114E-1154 ($B14E, 7 bytes `sta $25 / lda #0 / sta $24 / rts`): decodes as code but no
  caller/entry found; sits after an RTS-dispatch `rts` and before code $B155.
- 7:1858 ($F858, single `rts` byte between two routines): unreferenced lone RTS is insufficient.

### Data classification checks performed

For every non-code gap the consumers were listed with analysis/tools/gapref.py (absolute/indexed
operands from classified code) and the bytes inspected for code-like structure; a scan for
`jsr` to known routine entries inside gaps found only one coincidental hit (4:1526 inside PPU-string
data). Large blocks (Sound_Data, Pose_Table, Bank4/5 graphics data, DPCM) were not executed in any
scenario and receive no static control-flow target. Specific roles are only claimed where a
consumer or format is shown; table ends inside Pose_Table and sound/graphics sub-structure are not
claimed (lead L005).

### Lead outcomes this round

No prior leads. Produced L001-L007 (analysis/leads.json).

## Round 1 redirect, attempt r1-a1 (2026-11-30)

Input: checkpoint pass-001 + round-1 commentary (complete). Attempt dir: analysis/redirect/r1-a1/
(exp1.py scenarios, rdsrc.py read-source probe, cmp_static.py coverage-vs-map, logs run2-5.out,
exp1.log, cov_union.json, observed_merged.json, screenshots). Server: analysis/tools/rpcd.py relay.

### Runtime results (bounded; tracing only in short windows)
- Session end: controller Select (natural input) in any mode sets SessionFlags bit6 -> SessionEnd
  ($B125.., WaitFrames 128) -> SessionResultHandlers[GameMode] -> RTS lands on $B14E; all four
  instruction starts $B14E/$B150/$B152/$B154 fetched, prg_banks [2,3,6,7], in 7 scenarios (L001).
  Mode 0: passed (Level+1) -> results -> replay; mode 1: title; mode 2: results -> level select.
- Natural class end: level 1 with no pad input and MistakesLeft refreshed (artificial) ends after
  ~15600 frames when the move list terminator is reached (RoutineStep 8 -> PhaseEnd_SessionDone
  $A9F8 observed) -> "CONGRATULATIONS! YOU COMPLETED THIS LEVEL" with pass stamp. RoutinesLeft
  ($28) is display-only: patched lower it wraps to 255.. and the class continues (explains the
  round-1 `$28`=1 observations; the round-1 "RELAX AND ENJOY." screen was therefore not the session end, probably an in-class phase message — not re-checked).
- Failure: no input -> MistakesLeft 0 after ~6400 frames -> failed results -> replay same level.
- Ending: Result_Mode0 at Level 7 (via Select, or natural class end after MoveIndex=15 patch):
  "HERE IS YOUR AEROBIC SUPERSTAR CROWN!", persists without input; Select -> title. No credits.
- Reads (L002/L003): WritePiece ($FAF1/$FB09/$FB1B/$FB25) reads $AE9E-$AEA1 exactly; further
  reads of $AE9E come from the RTS at $AE9D (dummy PC+1 read). $AEA2 and $F858: 0 reads,
  0 fetches in the bounded capture and in all scenario coverage.
- Coverage: 309 instruction starts not observed in round 1; all fall in Code/Static regions or in
  L001; none in data/padding (cmp_static.out). Caller-less $FD41/$F99A/$FA5B still unexecuted.

### Static results
- Menu mapping: ModeChoiceLevel/Scene are indexed by GameMode (`tax` after `sta GameMode`), so
  buttons 1-4 -> modes 0/3/1/2 = Dance Aerobics / Pass Stamp / Pad Antics (Level $80+k) / Studio
  (Level 8+k). The commentary's "conflict" was a misreading (L008).
- RoutineCounts region (file 0x6C17, $AC07, 110 bytes) = 12 counts + 12 zero-terminated move
  lists exactly delimited by MoveListPtr entries; count == 4 x list length for every level (L005).
- Reference scans (r1-a1): no word/immediate-pair/indexed-base reference to $AE80-$AEA2 other
  than DrawPadMarkers' pointer, none to $F840-$F858 other than the jsr PlayDmcSample entry.
- SessionFlags bits 4/3: no direct writer in source (only tested).

### Lead outcomes
Updated L001 (ready, observed), L002 (L002a ready; $AEA2 blocked), L003 (blocked), L004 (ready,
provenance), L005 (ready, move-list split), L006 (verified), L007 (verified); new L008 (commentary
corrections). Rejection review for $AEA2/$F858: analysis/handoffs/round-001-redirect.md.

## Round 2 disassembly

- Pipeline: analysis/tools/annotate.py rebuild from regions_data.py (round-1 copy kept as
  analysis/evidence/round-002/regions_data.round1.py) + static traversal + observed set
  analysis/evidence/round-002/observed.json (= r1-a1 observed_merged.json; copy to scratch/observed.json
  before re-running). Rebuild diff vs pass-001: +11 newly classified bytes, 626 bytes Code Static->Observed,
  no lost or re-kinded byte.
- L001: $B14E-$B154 (file 0x715E-0x7164) now Code/Observed, banks [2,3,6,7], inside region file 0x700F
  (342 bytes). Structural: SessionEnd pushes $B14D before RTS dispatch; observed: r1-a1 run4.out.
- L002a: PadMarkerSprite $AE9E-$AEA1 (file 0x6EAE, 4 bytes) Data/Static, consumer WritePiece reads
  +0..+3 (r1-a1 run5.out). $AEA2 left unknown.
- L005: old data region file 0x6B06 (401 bytes, $AAF6-$AC86) split into $AAF6-$ABEC (sequencer
  index/dispatch tables), MoveListPtr $ABED-$AC06 (13 words; checked: lda $ABED,x at $A9FF, $ABEE,x
  at $AA04), RoutineCounts $AC07-$AC12 (lda $AC07,x at $A682), MoveList_L0..L11 $AC13-$AC74 (each
  bounded by consecutive MoveListPtr words and ending in $00; lengths x4 == counts, rechecked against
  ROM bytes), and $AC75-$AC86 (lda $AC75/$AC76,x at $AA0F/$AA14). All Data/Static.
- L004: residual Static code 1602 bytes: RTS-dispatch entries/branches not taken in any scenario and
  caller-less $FD41/$F99A/$FA5B. Reachability unresolved; structural classification unchanged.
- No new gameplay this pass: redirect r1-a1 already visited natural level-1 clear, failure, ending and
  return to title; the remaining levels share engine/handlers with data now bounded by L005.

## Round 2 redirect (r2-a1)

- Residual review: whole-PRG word/immediate-pair rescan (refscan.out) and $60-context survey
  (survey60.out) found no reference or comparable pattern for $AEA2/$F858; DMC index domain reaches
  $F823 only; no alignment role. Both stay unknown (rejection review: analysis/handoffs/round-002-redirect.md).
- Level 3: ClassRepeat[6]=$80 doubles each move (mirrored); natural run exp2.log shows RoutinesLeft
  16->0 with MoveIndex 0/1 for 8 routines each -> map evidence "4 x length" wrong for L3 (lead L009).
- MoveVariantPtrs[0]: 0 reads over the Level-0 class end (exp3.log run 2); MoveListPtr[12] needs Level 12
  (no known writer). Lead L010 verified (documentation only).

## Round 3 disassembly

- L009 verified: ROM re-read confirms ClassRepeat (file 0x6BA6) even entries 0,0,0,$80,0,... (index
  Level*2 -> $80 only for Level 3), MoveList_L3 = 03 06 00, RoutineCounts[3] = $10 = 8 x 2. Evidence text
  for RoutineCounts (file 0x6C17-0x6C22) and MoveList_L3 (file 0x6C2B-0x6C2D) corrected in
  analysis/tools/regions_data.py (round-2 copy: analysis/evidence/round-003/regions_data.round2.py);
  runtime evidence analysis/redirect/r2-a1/exp2.log. Rebuild diff vs pass-002: those two evidence
  strings only. Checkpoint pass-003 byte-identical; classification unchanged (98318/98320, 2 unknown).
- No new gameplay or static investigation this pass; $AEA2/$F858 rejection review unchanged.

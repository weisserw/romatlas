# Round 2 redirect handoff

- Scope: redirect after round-2 commentary. Input checkpoint pass-002 (map sha256 779fda29...,
  byte-identical), 100.00% classified (98318/98320; unknown $AEA2 file 0x6EB2 PRG3, $F858 file 0xF868
  PRG7). Map/state/source/ROM unchanged by this phase (research and lead records only).
- Attempt dir: analysis/redirect/r2-a1/ (survey60.py/.out, refscan.py/.out, exp2.py/exp2b.py/exp2c.py +
  exp2.log, exp3.py + exp3.log, 2 PNGs, leads.before.json). r1-a1 untouched.
- Artificial vs natural: menu/stamp choices use injected Power Pad bytes; Start is real controller
  input; `$2A`=10 every 100 frames (MistakesLeft refresh) is a RAM patch. No other patches.

## Findings
1. MoveList_L3 / RoutineCounts (commentary Q1): the map evidence "length x 4 = RoutineCounts[i]" is
   false for Level 3. Static: ClassRepeat (index ClassOfs = Level*2, file 0x6BA6) is $80 only at index
   6 (Level 3); PhaseEnd_RoutineDone toggles DanceFlags bit 7 and repeats the move mirrored. Runtime
   (exp2.log, natural Level-3 class): RoutinesLeft 16 -> 0; MoveIndex 0 for 8 routines, 1 for 8
   routines, reaches the terminator (2) exactly at RoutinesLeft 0; "CONGRATULATIONS ... PASS 7 CLASS 4"
   (r2a1_l3_result.png). So count = 8 x length for Level 3, 4 x length for the other 11 levels.
   Commentary (game.asm:3961-3966) is already correct; only map evidence strings are wrong -> L009.
2. MoveVariantPtrs entry 0 (commentary Q2): 0 ROM reads of file 0x6C85-0x6C86 in a bounded Read trace
   over the Level-0 class end (frames 14563-14963, MoveIndex reaching the terminator; exp3.log run 2).
   PickMoveVariant skips code 0 statically. MoveListPtr word 12: needs Level 12; known Level writers
   give 0-11 (Dance inc capped below 7, Studio 8-11); StampCount bound not proven. Both bytes are
   already Data; documentation only (L010 verified). Scenario-limited negative, not "unused" proof.
3. Residual review (below): no corrected inference resolves $AEA2/$F858.
4. Gameplay: new milestone, natural Level-3 (repeat class) completion; scenarios.json updated.
   Run-1 of exp3 missed its window (MoveIndex hit the terminator and reset within one 100-frame step);
   run 2 fixed the trigger. ROM Read tracing runs ~1 fps (consistent with TK-003); no new toolkit issue.

## Ready leads (analysis/leads.json)
| ID | Evidence | Recipe | Effect |
|---|---|---|---|
| L009 | ClassRepeat bytes; exp2.log; r2a1_l3_result.png | regions_data.py: fix RoutineCounts evidence (line ~36) and the MoveList_L{i} f-string (line ~40) for i==3 ("8 x length, ClassRepeat repeat; r2-a1 exp2.log"); copy analysis/evidence/round-002/observed.json to scratch/observed.json; rerun annotate.py; validate; checkpoint | map evidence text only; 0 byte/kind changes. **Requires a map change -> disassembly.** |

L010 (verified, optional commentary wording). L002b/L003 remain blocked.

## Deferred avenues
- Full natural play of Levels 1, 2, 4-6, Studio 8-11: same engine/handlers; lists differ only in
  bounded data (L005/L009); Level 0, 3 natural and Level 7 end (r1-a1 shortcut) are representative.
  Diminishing value, not missing facts.
- Static caller-less code ($FD41/$F99A/$FA5B, L004): no new caller/selector evidence; classification
  already complete for them; reachability only.
- L005 optional sub-structure (sound data, Pose_Table end, bank 4/5 graphics): readability only, no
  classification impact, no new consumer evidence.
- StampCount upper bound (would settle MoveListPtr[12] statically): documentation only, no byte impact.

## Rejection review ($AEA2 file 0x6EB2, $F858 file 0xF868; single $60 each)
- Candidate claims re-tested: (i) generic data/padding from boundary/context patterns; (ii) dead RTS
  (code) at end of a routine; (iii) alignment filler; (iv) out-of-range indexed data read.
- Decisive artifacts: r1-a1 run5.out (0 reads/fetches of both bytes; WritePiece reads PadMarkerSprite
  +0..+3 only); r2-a1 refscan.out (whole-PRG: no absolute word, no lda/ldx/ldy-immediate lo/hi pair for
  $AEA1/$AEA2/$F857/$F858); r2-a1 survey60.out ($F857-$F858 is the ROM's only RTS;RTS pair; no other
  inline data block is followed by a stray byte); DmcSfxSample domain max $20 -> DMC_SampleTable,y
  reaches $F823 only (rules out (iv) for $F858); $AEA3 and $F859 unaligned and DelayLoop's branches stay
  in page $F8 either way (rules out (iii) as a timing/page reason).
- What remains: both bytes have value $60 (an opcode), are single, follow a non-fallthrough
  predecessor (data $03 / RTS) and precede code. (i) has no uniform run, repeated record or
  fill-value precedent (the only comparable unused byte, $F83E inside DMC_SampleTable, is $00 and
  belongs to a table region); (ii) is equally consistent but an unreferenced return opcode alone is
  insufficient for code (evidence-policy). Strongest competing interpretation: leftover RTS of removed
  code vs stray byte; both predict zero references, so no runtime or static test discriminates them.
- Result: ambiguity is material to the code-vs-data decision; no supported proposal or revised test.
  Keep both unknown. Reopen only if a new reference/consumer or a comparable pattern elsewhere appears.

## Recommendation
(a) Another disassembly cycle with ready lead L009 (map evidence-text correction, no byte change),
then commentary (optional L010 wording) and redirect, which may reuse this rejection review. If the
coordinator declines a text-only cycle, the classification work is otherwise terminal-incomplete with
the 2 residual bytes above.

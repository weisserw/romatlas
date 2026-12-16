# Round 1 redirect handoff

- Scope: redirect after round-1 commentary. Input checkpoint pass-001 (map sha256 e21613d3...,
  byte-identical), classification 99.99% (98307/98320; 13 unknown). Map/state/source/ROM unchanged
  by this phase (research and lead records only).
- Attempt dir: analysis/redirect/r1-a1/ (exp1.py scenarios, rdsrc.py, cmp_static.py, logs
  run2-5.out + exp1.log, rdsrc.out, cmp_static.out, cov_union.json, observed_merged.json, 4 PNGs,
  leads.before.json). Ledger: analysis/investigation.md "Round 1 redirect".
- Artificial vs natural: menu choices and stamps use injected Power Pad bytes (no pad device);
  Select/Start are real controller input. `$2A`=10 refresh and `$44`=15 are RAM patches (artificial).

## Findings
1. $B14E-$B154 (L001) executes: SessionEnd -> SessionResultHandlers[GameMode] -> handler RTS ->
   $B14E/$B150/$B152/$B154 fetched with prg_banks [2,3,6,7] in 7 scenarios (sel_dance/antics/
   studio, natural_l1, fail_l1, end_sel, end_mi). Combined with the pushed-$B14D stack contract.
2. $AE9E-$AEA1 (L002a): bounded Read capture shows WritePiece ($FAF1/$FB09/$FB1B/$FB25) reading
   exactly +0..+3 when pad markers draw; other $AE9E reads are the RTS dummy read at $AE9D.
   $AEA2: 0 reads/fetches. $F858: 0 reads/fetches anywhere.
3. Gameplay milestones (scenarios.json): Select ends any session (mode 0 counts as passed, Level+1);
   natural level-1 clear after ~15600 frames ("CONGRATULATIONS! YOU COMPLETED THIS LEVEL", pass
   stamp); failure -> replay; ending "HERE IS YOUR AEROBIC SUPERSTAR CROWN!" at Level 7 (via Select,
   or natural class end after MoveIndex patch); ending persists until Select -> title; no credits.
4. The class ends at the move-list terminator, not at RoutinesLeft=0 (display-only, wraps).
5. RoutineCounts region ($AC07, 110 bytes) = 12 counts + 12 zero-terminated move lists bounded
   by MoveListPtr; counts = 4 x list length for all 12 levels.
6. Menu mapping resolved: ModeChoiceLevel/Scene indexed by GameMode; buttons 1-4 = Dance /
   Pass Stamp / Pad Antics / Studio. Commentary's conflict was a misreading.
7. 309 newly observed instruction starts, all in Code/Static regions or L001 (no data conflict).
8. Toolkit: TK-004 (trace.query returns `events`, not documented items/total) added.

## Ready leads (analysis/leads.json)
| ID | Evidence | Recipe | Expected effect |
|---|---|---|---|
| L001 | stack contract + observed fetches (run4.out, cov_union.json) | annotate file 0x715E len 7 Code/Observed, cpu $B14E, prg_banks [2,3,6,7], label SetStateFromA (or rebuild with observed_merged.json) | +7 bytes |
| L002a | DrawPadMarkers pointer + WritePiece reads +0..+3 (run5.out, rdsrc.out) | annotate file 0x6EAE len 4 Data/Static, label PadMarkerSprite; leave 0x6EB2 unknown | +4 bytes |
| L004 | cmp_static.out, observed_merged.json | copy observed_merged.json to scratch/observed.json, rerun annotate.py | provenance Static->Observed, no byte gain |
| L005 | MoveListPtr endpoints + terminators + count=4x length | split file 0x6C17 into RoutineCounts (12) + MoveList_L0..L11 labels | readability |
| L008 | static ModeChoice indexing, runtime routes | commentary fixes via cm_notes.txt + cm_build.py | semantic correctness |

Verified/closed: L006 (milestones visited), L007 (frame IRQ inhibited, no CLI). Blocked: L003, L002b.
After L001 + L002a: 13 - 7 - 4 = 2 unknown bytes would remain ($AEA2, $F858).

## Deferred / rejected avenues
- Full natural play of levels 2-8 (64 routines at level 8, >30000 frames): same engine and handlers;
  move lists differ only in data now bounded by L005. Diminishing value; representative ends done.
- Caller-less $FD41/$F99A/$FA5B (L004): no caller in any new scenario; no new fact. Stay Static.
- Other L005 sub-structure (sound data, Pose_Table end, bank 4/5 graphics): optional readability,
  no classification impact; no new evidence this round.
- SessionFlags bits 4/3: no writer found; documentation only (L008).

## Rejection review ($AEA2 file 0x6EB2, $F858 file 0xF868 — single $60 bytes)
- Claim needed: code (orphan RTS entry) or data (generic byte) for each single byte.
- Decisive evidence: (a) r1-a1 scans: no word $AEA1/$AEA2/$F857/$F858 (RTS-dispatch target-1 or
  JMP/JSR operand), no immediate lo/hi pair, no indexed base in $AE80-$AEA2 or $F840-$F858 other
  than the known pointer/entry; (b) runtime: 0 fetches in all scenario coverage (3852 union starts)
  and 0 reads in the bounded Read capture (run5.out); (c) PadMarkerSprite's only consumer
  (DrawOnePiece/WritePiece) stops at +3; DrawPieceList format does not apply (it would read $60 as
  a 96-piece count); (d) both bytes follow non-fallthrough predecessors (data $03; RTS at $F857).
- What it rules out: any known code entry or data consumer. It does not discriminate an
  assembler-leftover RTS (code) from a stray/pad data byte: both predict zero references.
- Independent constraints considered together: neither byte is part of a uniform run or repeated
  record (single byte, value is an opcode), no alignment boundary ($AEA2/$F858 not aligned), no
  table extent ends there.
- Strongest competing interpretation: unreferenced dead RTS left from removed code vs padding byte.
- Result: no supported proposal and no discriminating test remains (evidence-policy: an
  unreferenced return opcode alone is insufficient for code; non-code is not "reasonably
  identified"). Keep both unknown (2 bytes). Revisit only if a new consumer/entry appears.

## Recommendation
(a) Another disassembly -> commentary -> redirect cycle with ready leads L001, L002a (+11 bytes,
expected 98318/98320 classified, 2 unknown), L004, L005, L008. The two residual bytes ($AEA2, $F858) are
expected to remain unknown with the rejection review above; the next redirect may reuse it unless
premises change.

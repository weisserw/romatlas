# Round 4 redirect handoff (attempt analysis/redirect/r4-d9)

- Input checkpoint: pass-004 (maps/current.json == maps/pass-004.json), commentary round 4 complete
  (commentary/audit.json ok, editorial_audit true, 1,710/1,710 regions). ROM classification
  100.00% (262160 / 262160; 0 unknown). Redirect changed only research records (analysis/leads.json,
  scenarios.json, investigation.md, progress.md pass record, this file, analysis/redirect/r4-d9/).
  Map, state, source, commentary, ROM, toolkit untouched; r1-a7/r2-b3/r3-c5 untouched. All servers
  started by this attempt exited (each script owns and closes its `run.py serve`).
- Proposed bytes: 0. Accepted bytes: n/a. Ready leads: none. New deferred-optional lead L-022
  (provenance/evidence only, 0 classification bytes).

## (a) Regression re-run on pass-004 (all clean)
| Script | Result vs previous |
|---|---|
| r2-b3/audit.py -> r4-d9/audit.txt | 17,542 fetched offsets all Code starts; 0 nonterminal runs (183 runs); 0 unofficial/BRK; 0 data reads into code; only the known L-018 $9B99->$9B2E quirk |
| r3-c5/codescan{,_relaxed,_islands,_small}.py -> r4-d9/codescan*.txt | identical to r3 minus the now-applied $AE62 candidate; remaining 7 = previously rejected tables |
| r2-b3/wordrefs.py + r4-d9/wordmix.py | 1,165 symbolic .word refs / 62 tables: 34 all-Code, 28 all-Data, **0 mixed** (no code-pointer table lands in data) |

## (b) Progression review and bounded tests (artificial; evidence in r4-d9/)
- E1 Seq-1 handlers 1-8 (question: does the natural selector reach them?). PlaceSequenceRunners
  counts SavedRunners ($8C-$8E): <3 runners -> players 0..n random; 3 runners (@Xge05) -> players
  0-4 forced, 5-7 random; slot 8 ($04A0 = Runners+0) never set there (loop ends x<$80) and zeroed by
  SetupSequence1. Test: pass-002 forced-HR route + SavedRunners:=1,1,1 (e1_hr_runners.py seed 1).
  Result: flags [1,1,1,1,1,0,1,0,0,1]; Seq1Handler1,2,3,4,6 executed through SeqStepN/jmp
  (SeqHandlerSlots), 10/10 starts each; @Xge05 path fetched. Seed 2 stopped by the time limit (no
  result; not retried - 5/7 differ only by the index immediate). Handler 8: no setter found;
  reachability open (needs a play-logic write to runner 0 during sequence 1; ~19 Runners writers not
  gated individually - diminishing value, classification unaffected).
- E2 scene $0F: static scan of all 31 Code writers of SceneInitRequest ($28) plus the 6 callers of
  RequestSceneClearQueue ($80F9, bank 1): immediates $01-$0E only (scene0f_writers.txt) -> no natural
  producer of request $0F found. Forced $28:=$0F at title: InitScene_0F runs (graphics set 7,
  CpuFieldSideMenuInput far call, no screen builder), SceneId stays $0F, SceneFrame_0F RTS each
  frame; screen = stale nametable under another CHR set (e2_scene0f.png). Mechanics only.
- E3 later-game milestone loss_game_over (amazons_bot1 + $033F:=12, $B0:=3): score sign 0-12 ->
  local-rules sign -> lineup -> Amazons game replays from top 1st 0-0. 14 Static code regions
  fetched (artificial), incl. CheckGameOver home-lead branch and SceneFrame_ScoreSign retry branch.
  A first attempt from game1_start was aborted (A presses swapped players on the change screen).
- Not attempted, with reasons: $AE62 fragment and *_Unref routines (no caller/selector exists, so
  any run would be a forced PC = mechanics only, no discriminating question); lone RTS bytes
  (single byte, nothing to execute meaningfully); tournament games 3-5, wrong/Amazons-team
  password (same scene/mode/password code already visited; no open structural question).

## (c) Compact rejection / exhaustion review
| Candidate claim | Decisive evidence | What it rules out | Strongest competitor | Disposition |
|---|---|---|---|---|
| Seq1Handler1-8 are not code / not reachable | e1_s1_111.json: 1-4,6 executed via natural selector (artificial HR); 5,7,8 byte-identical form; SetupSequence1 immediate stores | data reading of handlers 1-8 | none (no reader) | retained Code; 1-7 reachable through selector (5/7 random); 8 reachability open |
| scene $0F slot is live | scene0f_writers.txt (31 writers + 6 calls, all constant ≠ $0F) | natural request via constant writes | computed/indexed write (none found; @storeSceneInitRequest only 8/9) | Code by ModeHandlerTable/SceneFrameTable entry 15 contract; natural reachability unsupported, not claimed dead |
| *_Unref routines / $AE62 fragment should be data/unknown | audit.py (no data reads), codescan, complete rts/jmp contracts, L-019 fall-through integration | data role (no consumer) | generic data (no evidence) | retained; reachability unknown; no discriminating test without a selector |
| 9 lone RTS bytes (L-013) | lone_rts_refs.py: no jsr/jmp/word/word-1/imm-pair refs (10 byte matches are lda $0598 / cmp #$80 operands) | RTS-trick or pointer use | generic data (equally unsupported) | retained as reviewed (conf 0.6); weakest accepted code, nominal for 1 unread byte each |
| remaining generic data hides code | codescan x4 on pass-004 | integrated hidden code | — | none |
| generic data needs semantics (L-005) | commentary round 4 layouts | — | — | semantic only; L-005 ready -> deferred |

No revised inference or test survives that would change classification. Exact residuals: 0 unknown
bytes; reachability-only unknowns (Seq1Handler5/7 random, Seq1Handler8, FormationStep9/Handler9,
InitScene_0F/SceneFrame_0F, *_Unref list in commentary/uncertainties.md, $AE62 fragment, 9 lone RTS).

## Recommendation
Final acceptance; no further disassembly round is needed. L-022 (artificial observed provenance
for the r4-d9 fetched starts, plus commentary notes: scene $0F has no natural producer, Seq-1
handlers reached via the runner-count selector, handler 8 apparently unselectable) is optional and
only worth folding into a round run for other reasons.

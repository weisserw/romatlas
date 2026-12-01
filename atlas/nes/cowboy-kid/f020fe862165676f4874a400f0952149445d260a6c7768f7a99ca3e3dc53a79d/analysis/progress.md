# Disassembly progress

Workspace initialized. Baseline verified 2026-11-29 (maps/baseline.json, analysis/baseline-verification.json). Round 1 disassembly results below.

## Coordinator log

Coordinator: goal.md orchestration (disassembly -> commentary -> redirect, sequential workers).
Phase handoffs live in analysis/handoffs/round-NN-<phase>.md.

| Round | Phase | Status | Input checkpoint | Output checkpoint | Verification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | incomplete (easy gains exhausted) 2026-11-29 | baseline | pass-001 | byte_identical true | consumed none / produced L001-L006 | analysis/handoffs/round-01-disassembly.md |
| 1 | commentary | complete (2 worker sessions; gate checked by coordinator) | pass-001 | commentary source sha 41ab3244 | commentary/verification.json ok, byte-identical | produced L007, L008 | analysis/handoffs/round-01-commentary.md |
| 1 | redirect | complete (attempt r01-a; proposals cover all 2934 unknown B) | pass-001 + commentary | analysis/redirect/r01-a/proposals.json | no map change | consumed L001-L008; produced L009,L010, updated L001,L002,L004,L008 | analysis/handoffs/round-01-redirect.md |
| 2 | disassembly | complete: 100.00% classified (0 unknown) | pass-001 | pass-002 | ok, byte_identical | consumed L001,L002,L008,L009,L010 (L005/L006 superseded); L004 deferred (S19) | analysis/handoffs/round-02-disassembly.md |
| 2 | commentary | complete; final audit passed (round-1 commentary preserved in analysis/round-01/commentary) | pass-002 | commentary source sha 1b245ed2 | commentary/audit.json ok, byte_identical, editorial_audit true | raised Q4,Q5; TK-004 | analysis/handoffs/round-02-commentary.md |
| 2 | redirect | complete (attempt r02-a; final boss, last boss, ending/credits visited via RAM shortcuts; no contradictions) | pass-002 + commentary | analysis/redirect/r02-a | no map change; coverage 13458 offsets all in Code | consumed L004 (verified), Q4, Q5; produced L011 (deferred), L012, L013 (ready) | analysis/handoffs/round-02-redirect.md |
| 3 | disassembly | complete: 100.00% (annotation-only: 238 artificial-execution evidence notes) | pass-002 | pass-003 | ok, byte_identical | consumed L013, L011 (stage 2/4 bosses visited; stage 5 fight deferred) | analysis/handoffs/round-03-disassembly.md |
| 3 | commentary | complete; final audit passed (round-2 commentary preserved in analysis/round-02/commentary) | pass-003 | commentary/source/game.asm | commentary/audit.json ok, byte_identical, editorial_audit true | consumed L012 | analysis/handoffs/round-03-commentary.md |
| 3 | redirect | complete (attempt r03-a; stage-5 boss + stage-8 pitfall trigger visited; AreaRecordPtr premise corrected) | pass-003 + commentary | analysis/redirect/r03-a | no map change | produced L014 (disasm), L015 (commentary) | analysis/handoffs/round-03-redirect.md |
| 4 | disassembly | complete: 100.00% (script-block splits in banks 3,16,17 + 6 evidence notes; byte counts unchanged) | pass-003 | pass-004 | ok, byte_identical | consumed L014 (narrowed), L015 item 4 | analysis/handoffs/round-04-disassembly.md |
| 4 | commentary | complete; final audit passed (round-3 commentary preserved in analysis/round-03/commentary) | pass-004 | commentary/source/game.asm | commentary/audit.json ok, byte_identical, editorial_audit true | consumed L015 | analysis/handoffs/round-04-commentary.md |
| 4 | redirect | complete (attempt r04-a; text-table extents for stages 3/4/5/8 proven; stage-3/7 boss code exercised) | pass-004 + commentary | analysis/redirect/r04-a | no map change | produced L016 (ready); L003 superseded | analysis/handoffs/round-04-redirect.md |
| 5 | disassembly | complete: 100.00% (L016 text-table/string extents; byte counts unchanged) | pass-004 | pass-005 | ok, byte_identical | consumed L016 | analysis/handoffs/round-05-disassembly.md |
| 5 | commentary | complete; final audit passed (round-4 commentary preserved in analysis/round-04/commentary) | pass-005 | commentary/source/game.asm | commentary/audit.json ok, byte_identical, editorial_audit reviewed | closed text-table + exit-byte uncertainties | analysis/handoffs/round-05-commentary.md |
| 5 | redirect | complete (attempt r05-a; corrected script-table premises reopen 7 entries; static only) | pass-005 + commentary | analysis/redirect/r05-a | no map change | produced L017 (ready); L014 updated | analysis/handoffs/round-05-redirect.md |
| 6 | disassembly | complete: 100.00% (L017 script/text extents for entries 0,1,5,6,8,9,10; byte counts unchanged) | pass-005 | pass-006 | ok, byte_identical | consumed L017 | analysis/handoffs/round-06-disassembly.md |
| 6 | commentary | complete; final audit passed (round-5 commentary preserved in analysis/round-05/commentary) | pass-006 | commentary/source/game.asm | commentary/audit.json ok, byte_identical, editorial_audit true | noted F2 used in stage-6/interior scripts | analysis/handoffs/round-06-commentary.md |
| 6 | redirect | complete (attempt r06-a; F2 reads exit bytes 4/5 via ExitSearchMode list - commentary error; no boundary change) | pass-006 + commentary | analysis/redirect/r06-a | no map change | produced L018 (commentary-only, ready) | analysis/handoffs/round-06-redirect.md |
| 7 | commentary (L018 only; no disassembly needed: no map change) | complete; final audit passed; TERMINAL after coordinator rejection review | pass-006 | commentary/source/game.asm | audit ok, byte_identical, editorial_audit true | consumed L018 | analysis/handoffs/round-07-commentary.md |

## Round 1 disassembly

ROM classification: 99.44% (521370 / 524304 bytes classified; 2934 bytes unknown).

- Checkpoints: pass-001-wip (intermediate, code-only map) and **pass-001** (final this round):
  maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json
  (`ok: true`, `byte_identical: true`, map sha256 cf42b0a2...). maps/current.json == pass-001 map.
- By kind: Code 72475 B (1,500+ regions; Observed where every opcode fetch was traced, else
  Static), Data 186751 B, Image (CHR ROM) 262144 B, header 16 B (Data). Unknown 2934 B.
- Execution coverage (separate metric): 11,006 distinct observed ROM instruction starts
  across scenarios S01-S14 (traces/round1-observed-contexts.json.gz); all lie on the static
  instruction grid; no observed context ever changed fixed banks 30/31 in merged runs.
- Status: INCOMPLETE. 2934 bytes remain unknown (code-like fragments without entry evidence;
  leads L001/L002/L005). Commentary/labels not yet done (only 3 labels).
- Toolkit findings: analysis/toolkit-issues.md - TK-001 confirmed bug (NES emulator.input
  ignores documented button/pressed form), TK-002 doc mismatch + missing feature (discover
  budget name; MMC3 static discovery stops at every JSR/indexed store), TK-003 missing
  feature (trace-enabled speed ~3.5 fps). No blockers.
- Method, evidence rules and residual list: analysis/investigation.md. Scripts used:
  analysis/tools-round1/ (paths inside refer to the deleted scratch dir /root/rascratch).

### Per-bank classified/unknown bytes (pass-001)
| Bank | CPU window | Code | Data | Unknown |
|---|---|---|---|---|
| header | - | 0 | 16 | 0 |
| PRG 0 | $8000 | 0 | 8058 | 134 |
| PRG 1 | $A000 | 0 | 8192 | 0 |
| PRG 2 | $8000 | 0 | 8170 | 22 |
| PRG 3 | $A000 | 0 | 8130 | 62 |
| PRG 4 | $8000 | 0 | 8126 | 66 |
| PRG 5 | $A000 | 0 | 8192 | 0 |
| PRG 6 | $8000 | 0 | 8192 | 0 |
| PRG 7 | $A000 | 0 | 8192 | 0 |
| PRG 8 | $8000 | 0 | 8146 | 46 |
| PRG 9 | $A000 | 0 | 8003 | 189 |
| PRG 10 | $8000 | 2189 | 5865 | 138 |
| PRG 11 | $A000 | 0 | 8114 | 78 |
| PRG 12 | $8000 | 295 | 7865 | 32 |
| PRG 13 | $A000 | 0 | 8192 | 0 |
| PRG 14 | $8000 | 0 | 8192 | 0 |
| PRG 15 | $A000 | 0 | 8137 | 55 |
| PRG 16 | $8000 | 943 | 6829 | 420 |
| PRG 17 | $A000 | 2916 | 5184 | 92 |
| PRG 18 | $8000 | 6106 | 1617 | 469 |
| PRG 19 | $A000 | 3475 | 4377 | 340 |
| PRG 20 | $8000 | 3 | 8189 | 0 |
| PRG 21 | $A000 | 337 | 7830 | 25 |
| PRG 22 | $8000 | 5848 | 2344 | 0 |
| PRG 23 | $A000 | 4016 | 4123 | 53 |
| PRG 24 | $8000 | 6667 | 1510 | 15 |
| PRG 25 | $A000 | 1975 | 6198 | 19 |
| PRG 26 | $8000 | 6289 | 1739 | 164 |
| PRG 27 | $A000 | 5969 | 2179 | 44 |
| PRG 28 | $8000 | 7456 | 649 | 87 |
| PRG 29 | $A000 | 2732 | 5428 | 32 |
| PRG 30 | $C000 fixed | 7606 | 266 | 320 |
| PRG 31 | $E000 fixed | 7653 | 507 | 32 |
| CHR (32 x 8 KiB) | PPU | 0 | 262144 | 0 |


## Round 1 commentary

Status: INCOMPLETE (interrupted by context budget; resume the commentary phase).
- Input pass-001 (maps/current.json == maps/pass-001.json; analysis/state.json unchanged).
  Prepared commentary/ with scripts/commentary.py prepare (verified baseline).
  No structural classification changed.
- Commentary is generated reproducibly: commentary/tools/annot.py + commentary/notes/*.txt
  -> commentary/source/game.asm (see commentary/progress.md for the workflow).
- Whole-source mechanical layer done (labels for every control-flow target / code-read table,
  symbolic hardware, MMC3, RAM and object/entity-field operands, JV_/JT_ entry names,
  bank banners, data-region and UNKNOWN boundary notes).
- Routine-level naming/explanation complete: PRG banks 22, 24, 25, 26, 27, 28, 29, 30, 31 and
  bank 23 $A000-$A800 (~44 KB of the 72.5 KB of code); review.json has 1049 reviewed units.
- Remaining exact ranges: PRG banks 10, 12, 16, 17, 18, 19, 20 (JMP stub), 21, and bank 23
  $A801-$BFFF (physical 190465..196623). Listed in analysis/handoffs/round-01-commentary.md.
- Verification: commentary/verification.json ok true, byte_identical true
  (game.asm sha256 7326e30f...744). Reading copy refreshed: commentary/reading-after.asm.
- Lead raised: L007 ($D27B/JV $C0AE is a CHR R0/R1 select, not PRG; check any static context
  derived from it). Toolkit: no toolkit issues found in this phase (analysis/toolkit-issues.md
  unchanged).
- Handoff: analysis/handoffs/round-01-commentary.md

### Round 1 commentary - continuation (resumed)
Status: COMPLETE (commentary readability for all currently classified source).
- Finished banks 10, 12, 16, 17, 18, 19, 20 (stub), 21 and bank 23 $A801-$BFFF with routine
  names/explanations (sound driver, ride section, pickups/area entry, bonus games, HUD, boss
  movement calls); no SubNN_/EntNN_/LNN_/TblNN_ or <Routine>_<ADDR> labels remain (older
  banks' branch labels got control-flow role names via annot.py describe_locals).
- Corrected CameraTarget/ScriptedScrollActive -> BgChrAnim/BgChrAnimActive.
- review.json 1451 units; verification ok, byte_identical true (game.asm sha256 41ab3244...eb73);
  reading copy commentary/reading-after.asm refreshed.  New lead L008 (bank-10 RTS-table
  handler targets left UNKNOWN).  No structural changes; toolkit untouched.


## Round 1 redirect

Status: COMPLETE (attempt r01-a, analysis/redirect/r01-a/). Input pass-001; no map/state/
source change (redirect edits research/lead records only).
- Exact unknown complement (2934 B, 95 ranges) given dispositions: 41 code proposals
  (1011 B, Static structural evidence; reachability not claimed except L008 RTS tables) and
  63 data proposals (1923 B; 659 B with consumer-proven extents). proposals.json +
  tools/checkprop.py (partition/decode/target checks pass).
- Leads: ready L001, L002, L004, L008, L009 (new), L010 (new); L007 verified (no impact);
  L005/L006 folded into L009/L010. analysis/leads.json pass record "r01-a".
- Gameplay: S15 final stage start (artificial), S16 stage-2 boss AI, S17 final room
  (entry $A8, area $83; boss not placed), S18 ending not reached (frontier in L004).
- Toolkit: no new toolkit issues (TK-001 workaround used; local stdlib-shadowing of a
  script named dis.py was a workspace-script mistake, not a toolkit issue).
- Handoff: analysis/handoffs/round-01-redirect.md. Recommendation: disassembly cycle.


## Round 2 disassembly

Status: COMPLETED pass (input pass-001 -> output checkpoint pass-002).

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

- Reviewed all redirect r01-a proposals independently (decode with context, checkprop.py
  re-run) and applied them with map.annotate (Static provenance, neighbour bank context):
  40 code proposals accepted (1010 B; 30:$CB82, 17:$B3A8, 17:$B9BD accepted as weak code,
  conf 0.6); 18:$992F lone RTS rejected as code -> 1-byte generic data (conf 0.5);
  60 data proposals accepted (659 B consumer-proven extents conf 0.9, rest generic conf 0.7).
- Reachability: only bank-10 RTS-table handlers (L008) are statically reachable; other new
  code has no known caller (not claimed reachable, not claimed dead).
- Totals: Code 73485 B, Data 188675 B (incl. 16-B header), Image 262144 B; unknown 0 in every bank.
  Per-bank table and changed-range list: analysis/handoffs/round-02-disassembly.md.
- Verification: analysis/pass-002-verification.json ok true, byte_identical true;
  map.validate ok; analysis.unknown total 0; state.json == current.json == pass-002.json.
- Leads: L001/L002/L008/L009/L010 verified; L005/L006 superseded; L004 deferred (S19, missing
  boss-start contract). No gameplay scenarios run this round.
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md, TK-001..TK-003 unchanged).
- Handoff: analysis/handoffs/round-02-disassembly.md

## Round 2 commentary

Status: COMPLETE (pass-002; readability complete; final editorial audit passed).

- Round-1 commentary preserved at analysis/round-01/commentary/; fresh baseline from pass-002;
  notes/annot.py carried forward and source regenerated; review.json rebuilt (1888 regions,
  2470 units, all reviewed).
- 40 new code regions and new data ranges named/explained. Editorial fixes include StagesCleared,
  CheckStageTimeUp (m:ss timer to JT_GameOver), ExitFreeze, symbolic scratch, and less misleading
  derived branch names.
- `commentary.py audit`: ok, byte_identical true, editorial_audit true; reading copy
  commentary/reading-after.asm refreshed.
- Leads: Q4/Q5 optional (commentary/notes/questions.md); TK-004 minor (no commentary rebase path).
- Handoff: analysis/handoffs/round-02-commentary.md

## Round 2 redirect

Status: COMPLETE (attempt r02-a, input pass-002; no map, state, source or ROM change).

- The final-boss frontier is closed. The r01-a premise was wrong: PauseFlag=1 in its final-room
  snapshot was the user's Start-pause. After unpausing, AreaA8ExitCheck (24:$817B) started
  the final-room boss naturally at page 6, X>=$3A.
- Artificial shortcuts reached the following: final-room boss defeat -> key -> stage-8
  building; last boss Boss8 in kind-7 area $88 via entry $BA (pitfall trap, then the fight
  with SeqTimer bit 4); and ending/credits ("the END") through entries $FE -> $FC.
  These are recorded as scenarios S20-S24.
- Q4 confirmed (time-up -> JT_GameOver -> title). Q5 resolved ($0139 is the frame phase
  counter written by UpdatePlayers).
- Coverage replay found 13458 executed offsets and 0 outside Code. The stubs were not
  executed, so there are no correction leads.
- Leads: L004 verified; L012 (commentary facts) and L013 (optional provenance) ready;
  L011 (stage 2-7 real arenas) deferred.
- Research: analysis/redirect/r02-a/. Handoff: analysis/handoffs/round-02-redirect.md


## Round 3 disassembly

Status: COMPLETED pass (input pass-002 -> output checkpoint pass-003). Classification work
is complete (0 unknown); this pass was lead/evidence bookkeeping plus bounded gameplay.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

- Per bank: every PRG bank 0-31 (8192 B each) and the CHR image are fully classified, with 0 unknown
  in every bank. By kind: Code 73485 B, Data 188675 B (includes the 16-B header), Image 262144 B.
  These match pass-002.
- Map change is annotation-only. Evidence strings were appended on 238 Static code regions
  (L013). Region boundaries, kinds, provenance, confidence, labels and views are unchanged.
  This was checked against pass-002: 0 regions differ outside the evidence field.
- L013 verified. Observed fetches in artificial-state scenarios were recorded for 238 Static
  code regions: the 219 listed, 5 more from the r02-a runs and 14 from the round-3 arena runs.
  Provenance stays Static because these scenarios do not show natural reachability. 0 executed
  offsets fall outside Code.
- L011 verified. Exit-record entry points came from StageExitTables (28:$AF2B), and warps
  reached three kind-7 arenas:
  - S25: area $51, stage 2. Boss fight, BossPhase 2.
  - S26: area $2D, stage 4. Script $0D dialogue, then the boss (BossPhase 4).
  - S27: area $3C, stage 5. Dialogue only; the tent fight was not started.
  In total the arena runs executed 631 ROM offsets that the redirect runs had not, all of them inside Code.
- Verification: analysis/pass-003-verification.json has ok true and byte_identical true
  (map sha256 3def28c5...). map.validate ok. state.json == maps/current.json == maps/pass-003.json.
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md, TK-001..TK-004 unchanged).
- Handoff: analysis/handoffs/round-03-disassembly.md

## Round 3 commentary

Status: COMPLETE. Checkpoint pass-003 (100% classified). Final audit passed.

- Sync: the pass-003 map change is annotation-only, and the generated source was identical.
  The round-2 commentary was preserved intact at analysis/round-02/commentary/. A fresh
  baseline was then prepared (byte-identical). notes, annot.py and review.json were carried over
  with all review credit; only the phase1 metadata of 238 entries was refreshed.
- L012 applied and marked consumed (status verified):
  - FramePhase ($0139); KeyCount/GiveKey/UseKey.
  - AreaEnterKind7 = boss arenas, with stage-8 pitfall/Boss8 script selection by SeqTimer bit 4.
  - The final-room gate: AreaA8ExitCheck, PlayerPastA8Gate and PushPlayerThroughGate.
  - The ending path: BossFightCleared -> EntrySpecialSetup_EntryFE -> AreaAC.
  - Stage8EventScriptPtrs at 17:$A9EB.
  - CheckStageTimeUp -> JT_GameOver confirmed.
- L011 applied: StageExitTables (29:$AF2B) format and the boss-arena entries.
- Consistency renames: AreaSoundA -> AreaEventScript, ReadAreaHeaderSound -> ReadAreaEventAndSpawnList,
  LookupSoundPointerB -> LookupTextScriptPtr.
- Audit: ok, byte_identical, 1888 regions / 2474 units reviewed, editorial_audit true.
  The reading copy was refreshed. Source game.asm sha256 7b34fa0c...
- Handoff: analysis/handoffs/round-03-commentary.md

## Round 3 redirect

Status: COMPLETE (attempt r03-a, input pass-003, 100% classified). No map, state, source, ROM
or toolkit change.

- Stage-5 boss fight reached. AreaRecordPtr ($D3) is the matched exit record, and its byte 4
  gives the destination event script. With $D3/$D4 set to record $B741, script $0D ran and
  BossPhase reached 4. S27 is now visited.
- Stage-8 pitfall-off trigger: exit records with script 9 (entry $B9 or $BD) start script 9 in
  area $87. Its box wait is followed by EvtCmd_F9, which set SeqTimer to $10 in run p8b. S28 is new.
- Static extent proof for the event-script blocks of ObjectPairTable entries 2, 3, 4 and 7. The
  stage-8 scripts span $AA0B-$AAF5, and the text table starts at $AAF6.
- Coverage: 362 new executed offsets, all in Code. The stubs were not executed. 6 more Static
  regions now have artificial-scenario execution.
- Leads:
  - Ready: L014 (annotation-only labels and extents) and L015 (commentary facts).
  - L011 updated.
- Recommendation: one short annotation and commentary cycle, then terminal acceptance.
- Handoff: analysis/handoffs/round-03-redirect.md


## Round 4 disassembly

Status: COMPLETED pass (input pass-003 -> output checkpoint pass-004). Annotation-only
(region splits of already-classified Data plus evidence notes); no byte or kind change.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

- Per bank: every PRG bank 0-31 (8192 B each) and the CHR image are fully classified, with 0
  unknown in every bank. By kind: Code 73485 B, Data 188675 B (includes the 16-B header), Image
  262144 B. These counts are unchanged from pass-003. There are now 1894 regions.
- L014 verified and narrowed. Event-script pointer tables and contiguous script blocks were
  split out for stages 3/4 (bank 3), 5 (bank 16) and 8 (bank 17). A region now starts at each
  text-script table; only its start is claimed. The replaced byte set equals the new byte set
  (9480 B). Details: analysis/investigation.md, analysis/handoffs/round-04-disassembly.md.
- L015 item 4 verified. L015 evidence notes were appended to 6 Static Code regions (r03-a s5a
  artificial run). L015 items 1-3 remain ready for commentary.
- Verification: analysis/pass-004-verification.json has ok true and byte_identical true (map
  sha256 d78b72a0...). map.validate ok. state.json == maps/current.json == maps/pass-004.json.
  input/game.nes is unchanged.
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round-04-disassembly.md

## Round 4 commentary

Status: COMPLETE on pass-004 (100% classified). The round-3 commentary is preserved at
analysis/round-03/commentary/. A fresh baseline was prepared and notes, tools, uncertainties
and review credit were carried over.

- L014 labels and notes: Stage3/4/5/8 EventScriptPtrs, EventScripts and TextScriptPtrs.
- L015 applied and consumed:
  - AreaRecordPtr -> ExitRecordPtr, with the exit-record byte 4/5 contract.
  - EvtCmd_DE_StartBossPhase.
  - Stage-5 tent trigger and stage-8 pitfall-off chain documented; the uncertainties are
    resolved.
- verify byte-identical. The reading copy is refreshed. The final audit is ok (1894 regions,
  2484 units, editorial_audit true).
- Handoff: analysis/handoffs/round-04-commentary.md

## Round 4 redirect

Status: COMPLETE (attempt r04-a, input pass-004, 100% classified, 0 unknown). This was a
closing review of the round-3 rejections. No map, source, ROM or toolkit change.

- New ready lead **L016** (annotation-only, 0 B). It bounds the text-script pointer tables and
  $80-terminated text-string blocks for ObjectPairTable entries 2, 3, 4 and 7. Three independent
  constraints agree:
  - the lowest target equals the table end;
  - the $04E2 message-id domain decoded from the L014 script blocks, following the FC/FD
    branch-position bytes, is 0..N-1;
  - the strings tile the block with no gaps up to a known boundary.

  It corrects the pass-004 premise that the index range was unknown and that the outside words
  were counterexamples: those words are shared messages.
- ExitSearchMode question resolved statically for the SearchAreaExit path: mode != 0 gives
  AreaEntryMode 2, which skips the bytes 4/5 read. Only EvtCmd_F2 remains, and it is not used in
  the bounded scripts.
- Gameplay:
  - S29: stage-3 boss handler executed (entry $DB warp with ExitRecordPtr).
  - S30: stage 7 started naturally from the stage-select state; Boss7 AI ran only artificially.
  - S31: stage-6 bosses deferred.
  - All new fetches are in Code.
- Stubs, the pad byte, the other script blocks and the editorial backlog were re-reviewed with
  no new discriminating method. L003 is superseded.
- Recommendation: one short annotation-only cycle for L016. After it, terminal.
- Handoff: analysis/handoffs/round-04-redirect.md

## Round 5 disassembly

Status: COMPLETED pass (input pass-004 -> output checkpoint pass-005). Annotation-only:
region splits of already-classified Data, with no byte or kind change.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

- Per bank: every PRG bank 0-31 (8192 B each) and the CHR image are fully classified, with 0
  unknown in every bank. By kind: Code 73485 B, Data 188675 B (includes the 16-B header), Image
  262144 B. These counts are unchanged from pass-004. There are now 1903 regions.
- L016 verified and applied (Static, rationale A+B+C). Text-script pointer tables now have
  exact extents: stage 3 = 30 words, stage 4 = 17, stage 5 = 28, stage 8 = 27. Their
  $80-terminated text-string blocks are split out. Also split out: the bank-3 $FF tail
  (generic uniform run) and the shared string 16:$99D3 (12 B). 7231 B were re-annotated;
  the replaced byte set equals the new byte set.
- The ExitSearchMode / 4-byte exit-record finding was re-checked in source and recorded in
  investigation.md: bytes 4/5 are not read on the SearchAreaExit path.
- Gameplay: no new runs. All bytes were already classified. The ending and credits were
  visited earlier (S23), and S31 stays deferred.
- Verification: analysis/pass-005-verification.json has ok true and byte_identical true (map
  sha256 87f59469...). map.validate ok. state.json == maps/current.json == maps/pass-005.json.
  input/game.nes is unchanged.
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round-05-disassembly.md

## Round 5 commentary

Status: COMPLETE (pass-005, 100% classified).

- Synced by the round-4 route. The round-4 commentary was preserved intact at
  analysis/round-04/commentary/. `commentary.py prepare` made a fresh byte-identical baseline
  (1903 regions). Notes, annot.py and uncertainties were carried over, and review.json was
  rebuilt with prior credit kept.
- New labels and notes:
  - Stage3/4/5/8TextScriptPtrs (30/17/28/27 words).
  - Stage3/4/8TextStrings, and Stage5TextStrings/Part2 across the bank-16/17 seam.
  - SharedTextString at 16:$99D3.
  - Stage-4 word 14 reuses stage-3 $BC77.
  - The bank-3 $FF tail and the generic remainders.
- RAM $04E2 is now MessageId (event-script bytes < $D0). The 4-byte ExitSearchMode behaviour is
  documented. Both round-4 open uncertainties are resolved.
- Verify: byte_identical. Reading copy refreshed. Audit: ok, 1903 regions / 2490 units
  reviewed, editorial_audit true. input/game.nes is unchanged.
- Handoff: analysis/handoffs/round-05-commentary.md

## Round 5 redirect

Status: COMPLETE (r05-a; input pass-005, 100% classified). Recommendation: one short
annotation-only cycle for **L017**, then terminal.

- The round-5 MessageId and FC/FD-position corrections, combined with constraint-A table
  lengths, reopen the failed event-script extents.
  - The r03-a failure rested on two premises: 16-word tables and linear $FF scanning.
  - New handler facts: the E7, E8 and FA argument layouts; DF termination; the hard-wired
    position $14 in PlayersSelectButtons_Loop; and entry 11 sharing StageMapTextLists.
- Result: the script/text tables of entries 0, 1, 5, 6, 8, 9 and 10, plus StageMapTextLists,
  bound exactly by constraints A, B and C and decoded tiling. Pair 8 16:$9775-17:$B259 is now
  fully tiled. 16:$99D3 is stage-1 message 3.
- Byte change 0. No map, state, source or ROM change. No server was run.
- Re-reviewed with no change: the three stubs, 18:$992F, the naming backlog and S31. S31's
  cited obstacle is removed but it stays deferred.
- Handoff: analysis/handoffs/round-05-redirect.md. Leads: L017 added (ready), L014 updated.
  scenarios.json: S31 note.

## Round 6 disassembly

Status: COMPLETED pass (input pass-005 -> output checkpoint pass-006). Annotation-only:
L017 region splits of already-classified Data, with no byte or kind change.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

- Per bank: every PRG bank 0-31 (8192 B each) and the CHR image are fully classified, with 0
  unknown in every bank. By kind: Code 73485 B, Data 188675 B (includes the 16-B header), Image
  262144 B, unchanged from pass-005. Regions: 1928 (was 1903).
- L017 verified and applied in full (Static, Data, conf 0.9; generic remainders 0.8). The r05-a
  tools were re-run with outputs identical to the saved JSON. An independent re-check
  (analysis/round-06/tools/l017check.py) and a source re-read of the handlers both pass; see
  investigation.md "Round 6 disassembly". 14162 B were re-annotated (7187 B of L017 structure
  plus re-covered generic remainders). The replaced byte set equals the new byte set.
- Changed regions: 75, 88, 112, 113, 115, 1905, 1906, 1907 (changed); 114, 1885, 1886
  (removed); 1908-1935 (new). The exact ranges are in analysis/handoffs/round-06-disassembly.md.
- Gameplay: no new runs, because all bytes were already classified and L017 is static.
  scenarios.json is unchanged (S31 stays deferred).
- Verification: analysis/pass-006-verification.json has ok true and byte_identical true (map
  sha256 646e019a...). map.validate ok. state.json, maps/current.json and maps/pass-006.json
  are the same export. input/game.nes is unchanged.
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md).
- Handoff: analysis/handoffs/round-06-disassembly.md

## Round 6 commentary
- Synced to pass-006 (round-5 commentary preserved at analysis/round-05/commentary/; fresh
  byte-identical baseline, 1928 regions; notes/tools/uncertainties carried).
- L017 structures labelled consistently (Stage1/2/6/7, Interior, Entry9/10, StageMap*);
  SharedTextString -> Stage1Msg03_SharedText; event-interpreter commentary checked in code
  (DF/E7/E8/FA/D6, position $14, ObjectPairTable selection).
- verify byte_identical; reading copy refreshed; final audit ok (1928 regions, 2521 units,
  editorial_audit true). Handoff: analysis/handoffs/round-06-commentary.md

## Round 6 redirect
- **Attempt:** r06-a. Input pass-006 (100.00% classified, 0 unknown). Proposed 0 bytes.
- **Changes:** research and lead records only. The map, state, source, ROM and toolkit are
  unchanged, and the emulator servers are stopped.
- **The F2 question is resolved:**
  - ExitSearchMode is a per-entry, 1-based fixed list selector.
  - EvtCmd_F2_TakeExit takes the first record of that list. It ignores a failed lookup, and its
    destination reads bytes 4/5 after that record. This is observed in artificial stage-6
    warps (S32): $7A goes through F2 to $BA50 and entry $34 with script $10; $71 goes through
    F2 to $B8DD with script $FF.
  - The round-5 statement "bytes 4/5 are never read in search mode" holds only for
    SearchAreaExit.
  - No classification boundary is affected. Every byte read is inside classified Data
    29:$AE6A-$BF39.
- **Lead:** L018 is ready. It is a commentary-only correction with 0 bytes, because the current
  source's ExitSearchMode and F2 contract is wrong.
- **Scenarios:** S32 added; S31 updated (partly visited).
- **Rejection review of all other avenues:** in the handoff. None has a credible prospect, so
  the workflow is terminal after L018.
- **Handoff:** analysis/handoffs/round-06-redirect.md

## Round 7 commentary
- No new checkpoint; commentary stays on pass-006. L018 applied (consumed): ExitSearchMode is a
  per-entry 1-based fixed exit-list selector; EvtCmd_F2_TakeExit takes the first record of that
  list (ignoring lookup failure) and the destination reads the next two bytes (artificial-run
  observations labelled). Round-5 bytes-4/5 uncertainty superseded; round-6 F2 item closed.
- verify byte_identical; reading copy refreshed; final audit ok (1928 regions, 2521 units,
  editorial_audit true). Handoff: analysis/handoffs/round-07-commentary.md

## Coordinator terminal summary (2026-11-29)
Terminal handoff: analysis/handoffs/final-handoff.md. Final checkpoint pass-006 (verified byte-identical);
commentary audit passed on pass-006 after round 7. ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).
Round-6 redirect rejection review inspected by coordinator: sound; no ready leads remain.
archive-options.json written (archive not executed). Orchestration complete; ROM classification
completeness is reported by the metric above, not certified by orchestration completion.

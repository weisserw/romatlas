# Disassembly progress

Workspace initialized. Baseline and classification have not run (at coordinator start).

## Coordinator log (goal.md orchestration)

| Round | Phase | Status | Input checkpoint | Output checkpoint | Verification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | done | baseline | pass-001 | byte-identical ok (analysis/pass-001-verification.json) | produced L-001..L-008; 94.69% (248233/262160; 13927 unknown) | analysis/handoffs/round-1-disassembly.md |
| 1 | commentary | done (readability complete; audit deferred) | pass-001 | commentary/reading-after.asm | byte-identical ok | produced L-009 | analysis/handoffs/round-1-commentary.md |
| 1 | redirect | done (ready proposals) | pass-001 + commentary | - (research only) | n/a | consumed L-001..L-005,L-009; produced L-010..L-016 (13276 of 13927 unknown B proposed; residual 651) | analysis/handoffs/round-1-redirect.md |
| 1 | disassembly | completed (incomplete ROM) 2026-12-07 | baseline | pass-001 | ok, byte_identical | produced L-001..L-008 | analysis/handoffs/round-1-disassembly.md |
| 2 | disassembly | done (all bytes classified; commentary pending) | pass-001 | pass-002 | ok, byte_identical (analysis/pass-002-verification.json) | consumed L-010..L-016 (all verified); produced L-017; 100.00% (262160/262160; 0 unknown) | analysis/handoffs/round-2-disassembly.md |
| 2 | commentary | done (readability complete; audit deferred) | pass-002 | commentary/reading-after.asm | byte-identical ok | consumed L-017 | analysis/handoffs/round-2-commentary.md |
| 2 | redirect | done (no corrections; recommend final acceptance) | pass-002 + round-2 commentary | - (research only) | n/a | consumed none; produced none (L-007/L-011 notes); soundness review clean; S14 guild level-up + S15 area $8B visited (artificial) | analysis/handoffs/round-2-redirect.md |
| 2 | final acceptance | done (audit passed; editorial review recorded) | pass-002 + round-2 commentary | pass-002 (unchanged) + commentary/reading-after.asm | audit ok, byte_identical; pass-002 re-verified byte_identical, maps validate | consumed none; produced none; 100.00% classification unchanged | analysis/handoffs/final-acceptance.md |

## Round 1 disassembly pass (2026-12-07)

- Baseline created: maps/baseline.json, generated/baseline, analysis/baseline-verification.json (ok, byte_identical).
- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json: ok, byte_identical true,
  map sha256 8ffa8221bfde71eb6f488c964407e2b1dbbdb08b7d0e3e98aca989ebd8d169b9). State: analysis/state.json; export: maps/current.json.

ROM classification: 94.69% (248233 / 262160 bytes classified; 13927 bytes unknown).

Status: incomplete (13927 PRG bytes unknown). Execution coverage (separate metric): 7290 unique observed ROM opcode addresses;
code bytes 25284 (14563 Observed, 10721 Static). Kinds: Code 25284, Data 65995, Text 7758, Padding 18124, Image 131072.

| Segment | Code | Data | Text | Padding | Image | Classified | Unknown |
|---|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 16 | 0 |
| PRG8K-00 | 4 | 3740 | 0 | 3297 | 0 | 7041 | 1151 |
| PRG8K-01 | 1705 | 2902 | 0 | 3467 | 0 | 8074 | 118 |
| PRG8K-02 | 4 | 6984 | 0 | 271 | 0 | 7259 | 933 |
| PRG8K-03 | 0 | 3247 | 0 | 130 | 0 | 3377 | 4815 |
| PRG8K-04 | 216 | 4219 | 275 | 2868 | 0 | 7578 | 614 |
| PRG8K-05 | 2904 | 3484 | 0 | 1473 | 0 | 7861 | 331 |
| PRG8K-06 | 4 | 6490 | 0 | 0 | 0 | 6494 | 1698 |
| PRG8K-07 | 1797 | 5137 | 0 | 380 | 0 | 7314 | 878 |
| PRG8K-08 | 420 | 3226 | 1382 | 2912 | 0 | 7940 | 252 |
| PRG8K-09 | 0 | 7299 | 0 | 893 | 0 | 8192 | 0 |
| PRG8K-10 | 201 | 2804 | 4017 | 945 | 0 | 7967 | 225 |
| PRG8K-11 | 0 | 4218 | 2084 | 1488 | 0 | 7790 | 402 |
| PRG8K-12 | 3194 | 4004 | 0 | 0 | 0 | 7198 | 994 |
| PRG8K-13 | 0 | 7064 | 0 | 0 | 0 | 7064 | 1128 |
| PRG8K-14 | 7568 | 509 | 0 | 0 | 0 | 8077 | 115 |
| PRG8K-15 | 7267 | 652 | 0 | 0 | 0 | 7919 | 273 |
| CHR | 0 | 0 | 0 | 0 | 131072 | 131072 | 0 |

Evidence/method: analysis/investigation.md. Scenarios: analysis/scenarios.json (boot, title/menu, new game, town, icon menus,
forest [artificial], encounter [artificial HP], death/game over, ending [artificial $02=5]). Leads: analysis/leads.json L-001..L-008.
Toolkit findings: analysis/toolkit-issues.md (TK-001 confirmed bug: NES emulator.input ignores button/pressed; TK-002 trace
slowdown; TK-003 MMC1 discovery limits). Handoff: analysis/handoffs/round-1-disassembly.md.

## Round 1 commentary (2026-12-07)

Commentary prepared (commentary/) from pass-001 and brought to the naming/comment standard for all classified
source; review.json fully reviewed (1373 entries, 893 units; editorial audit pending). Fresh verify:
byte_identical=true. Reading copy: commentary/reading-after.asm. Handoff: analysis/handoffs/round-1-commentary.md.
New redirect lead L-009 (indirect-table targets in unclassified bytes; $ECF5-$ECFF text classified as Code).
Classification unchanged: 94.69% (13927 bytes unknown).

## Round 1 redirect (2026-12-07, attempt analysis/redirect/r1-a1)

Research only; map/source unchanged (94.69%, 13927 unknown). Ready leads L-010..L-016 would resolve 13276 unknown
bytes (+21 generic-Data bytes found to be code, $ECF5-$ECFF text). Generic-data heuristic reviewed (blind spot: code
islands <12 B; 2 counterexamples). Area/building entry contract verified artificially: other town, dungeon $80, areas
$89/$40, weapon shop, item shop, guild. Residual ledger: analysis/redirect/r1-a1/residual.json. Handoff:
analysis/handoffs/round-1-redirect.md. Recommendation: new disassembly round.

## Round 2 disassembly pass (2026-12-07)

- Input pass-001 restored from analysis/state.json (backup analysis/r2/state.pass-001.json); all prior regions preserved
  except documented corrections: ids 901, 955, 1014 (generic Data -> Code), id 566 shrunk by 3 bytes (Code -> Text $ECF5-$ECF7).
- Checkpoint: pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json: ok, byte_identical true,
  map sha256 1089e01ac776fd62f421ea2e86e19baab41ce0a90a80d13bd6fb3e06ed665605). Export maps/current.json validated.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Segment | Code | Data | Text | Padding | Image | Classified | Unknown |
|---|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 16 | 0 |
| PRG8K-00 | 4 | 4891 | 0 | 3297 | 0 | 8192 | 0 |
| PRG8K-01 | 1705 | 3020 | 0 | 3467 | 0 | 8192 | 0 |
| PRG8K-02 | 4 | 7917 | 0 | 271 | 0 | 8192 | 0 |
| PRG8K-03 | 0 | 8062 | 0 | 130 | 0 | 8192 | 0 |
| PRG8K-04 | 216 | 4826 | 275 | 2875 | 0 | 8192 | 0 |
| PRG8K-05 | 3215 | 3504 | 0 | 1473 | 0 | 8192 | 0 |
| PRG8K-06 | 4 | 8188 | 0 | 0 | 0 | 8192 | 0 |
| PRG8K-07 | 1964 | 5848 | 0 | 380 | 0 | 8192 | 0 |
| PRG8K-08 | 424 | 3474 | 1382 | 2912 | 0 | 8192 | 0 |
| PRG8K-09 | 0 | 7299 | 0 | 893 | 0 | 8192 | 0 |
| PRG8K-10 | 201 | 3029 | 4017 | 945 | 0 | 8192 | 0 |
| PRG8K-11 | 402 | 4218 | 2084 | 1488 | 0 | 8192 | 0 |
| PRG8K-12 | 3314 | 4878 | 0 | 0 | 0 | 8192 | 0 |
| PRG8K-13 | 0 | 8192 | 0 | 0 | 0 | 8192 | 0 |
| PRG8K-14 | 7626 | 566 | 0 | 0 | 0 | 8192 | 0 |
| PRG8K-15 | 7508 | 673 | 11 | 0 | 0 | 8192 | 0 |
| CHR | 0 | 0 | 0 | 0 | 131072 | 131072 | 0 |

Kinds: {'Data': 78601, 'Code': 26587, 'Padding': 18131, 'Text': 7769, 'Image': 131072}

Status: every byte has an evidence-backed structural classification (structural, not semantic, completion). Residual/L-015 generic
Data has confidence 0.6; L-011 fragments are Static code with unresolved reachability. Commentary for new regions still pending.
Lead outcomes: L-010..L-016 verified (details in analysis/leads.json, analysis/investigation.md). Gameplay S14: inn save + battle victory
reached artificially; guild level-up not reached. Toolkit: TK-003 addendum (analysis/toolkit-issues.md); no toolkit changes.

## Round 2 commentary (2026-12-08)

Round-1 commentary preserved in analysis/round-1/; fresh baseline prepared from pass-002 and names/comments carried by
physical range via the spec files. All pass-002 code named/commented (L-017), 330 gap-fill data regions annotated, word
tables rendered as .addr, several round-1 naming defects corrected (sound $FC-$FE, SpendHp/EffectFailed, MusicDoneFlag).
review.json fully reviewed (1380 entries, 957 units; editorial audit pending). Fresh verify: byte_identical=true.
Reading copy: commentary/reading-after.asm. Handoff: analysis/handoffs/round-2-commentary.md. Classification 100.00%.

## Round 2 redirect (2026-12-08, attempt analysis/redirect/r2-a1)

Research only; map/source unchanged (100.00%). Soundness review of weak classifications (generic Data 0.6, L-011 Code 0.55,
Data 0.5, reset stubs): no control flow into non-code, no code region ending mid-instruction, all indirect-jump tables and sound
effect pointers land on code starts, strict code-island scan of low-confidence data found no plausible code, all observed
fetches (round-1 + r2-a1) on code starts. No ready leads. Gameplay: guild level-up and final area $8B visited artificially.
Handoff: analysis/handoffs/round-2-redirect.md. Recommendation: final editorial audit and final acceptance.

## Final acceptance (2026-12-08)

Editorial gaps fixed by scripted scans (279 label comments, 7 auto names, 400 data-region notes, raw RAM operands, stale
comment symbols); review.json 1380/963 reviewed, editorial_audit reviewed. commentary.py audit passed; fresh verify
byte_identical; pass-002 checkpoint re-verified and maps validate. Reading copy: commentary/reading-after.asm.
Handoff: analysis/handoffs/final-acceptance.md. Classification 100.00% (unchanged).

## Coordinator terminal handoff (2026-12-08)

- Workflow reached its documented terminal handoff: whole-ROM classification complete with final editorial audit passed.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Final checkpoint: pass-002 (maps/pass-002.json = maps/current.json; analysis/pass-002-verification.json byte_identical).
- Commentary: commentary/source/game.asm, reading copy commentary/reading-after.asm; `commentary.py audit` re-run by coordinator: ok, byte_identical, 1380 regions / 963 units reviewed, editorial_audit true.
- Round-2 redirect rejection review (analysis/handoffs/round-2-redirect.md) inspected by coordinator: no ready leads; soundness checks (direct/indirect flow targets, region ends, runtime fetches, code-in-data scan) support stopping. Residual uncertainty: 68 KB generic Data at confidence 0.6, 12 callerless static code fragments (reachability unresolved, not claimed unused), game-level meanings in commentary/uncertainties.md.
- Gameplay: 14/15 milestones visited (several via RAM edits, artificial); boss fight and natural ending not reached; continue/save path deferred (analysis/scenarios.json).
- Toolkit issues TK-001..TK-003 recorded in analysis/toolkit-issues.md; toolkit unmodified.
- Archive document selection: archive-options.json (no archive executed; none authorized).

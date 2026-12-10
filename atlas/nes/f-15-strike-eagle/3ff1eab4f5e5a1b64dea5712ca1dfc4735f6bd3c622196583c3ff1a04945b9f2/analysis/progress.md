# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator state (goal.md orchestration)

| Round | Phase | Status | Input checkpoint | Output checkpoint | Handoff | Notes |
|---|---|---|---|---|---|---|
| 1 | disassembly | complete 2026-12-09 | baseline | pass-001 (ok, byte-identical) | analysis/handoffs/round-1-disassembly.md | ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). Leads produced L001-L006; consumed none. 13951 static-only code bytes (incl. ~30 conf-0.75 gap roots) need confirmation. |
| 1 | commentary (part 1) | gaps remain 2026-12-09 | pass-001 | commentary verify byte-identical | analysis/handoffs/round-1-commentary.md | header-only routines (b1 A5EE-A852,B1C5-B432,BDBE-BFDB; b3 A000-BF65; b5 A183-A690; b17 B6DB,B910-BBED), numeric record fields $0421-$04EF -> gate not met; resumed |
| 1 | commentary (parts 2-3) | complete 2026-12-09 | pass-001 | commentary verify byte-identical; reading-after.asm refreshed | analysis/handoffs/round-1-commentary.md | readability complete per Part 3; optional polish (42 routines 40+ instr, menu screens) deferred to final acceptance |
| 1 | redirect | complete 2026-12-09 | pass-001 + commentary | (research only; analysis/redirect/r1-a/) | analysis/handoffs/round-1-redirect.md | ready leads L002 (static-only code evidence upgrade), L007 (data consumers/extents, 3 region splits), L008 (label fixes); L001/L006 verified; landing/carrier/promotion/credits/final mission reached via RAM patches; no classification byte changes proposed |
| 2 | disassembly | complete 2026-12-09 | pass-001 | pass-002 (ok, byte-identical) | analysis/handoffs/round-2-disassembly.md | ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). L002 verified (67 regions now Observed-artificial), L007 verified (splits, labels), L008 partial (renames to commentary). 983 regions. |
| 2 | commentary | complete 2026-12-09 | pass-002 | commentary verify byte-identical; reading copy refreshed | analysis/handoffs/round-2-commentary.md | round-1 commentary preserved at analysis/round-1/; L008 applied+verified; 983/983 reviewed; 35 routines 30-39 instr header-only (optional polish) |
| 2 | redirect | complete 2026-12-09 | pass-002 + round-2 commentary | research analysis/redirect/r2-a/ | analysis/handoffs/round-2-redirect.md | soundness audit: no code/data reversal; ready lead L009 (7 regions/118 B observed from natural run, bank-1 $B3D5 table targets evidence, commentary fixes); L002/L003/L005/L007 updated |
| 3 | disassembly | complete 2026-12-09 | pass-002 | pass-003 (ok, byte-identical) | analysis/handoffs/round-3-disassembly.md | ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). L009 map part verified (7 regions/162 B Observed-natural; bank-1 table targets; DmcSampleA observed). No boundary/kind/label changes. |
| 3 | commentary | complete 2026-12-09 | pass-003 | commentary verify byte-identical; reading copy refreshed | analysis/handoffs/round-3-commentary.md | round-2 commentary preserved at analysis/round-2/; L009 commentary applied; several name corrections; 18 routines 25-29 instr header-only (optional) |
| 3 | redirect | complete 2026-12-09 | pass-003 + round-3 commentary | research analysis/redirect/r3-a/ | analysis/handoffs/round-3-redirect.md | ready lead L010 (missile/combat/pause/bail-out runs: 1004 code bytes static->executed, 46 natural; commentary fixes); not terminal |
| 4 | disassembly | complete 2026-12-09 | pass-003 | pass-004 (ok, byte-identical) | analysis/handoffs/round-4-disassembly.md | ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). L010 map part verified: 40 regions Observed (6 natural, 34 artificial); static-only code 10767 B. Provenance only. |
| 4 | commentary | complete 2026-12-09 | pass-004 | commentary verify byte-identical; reading copy refreshed | analysis/handoffs/round-4-commentary.md | round-3 commentary preserved at analysis/round-3/; L010 commentary applied; readability complete; audit pending (final acceptance) |
| 4 | redirect | complete, TERMINAL 2026-12-09 | pass-004 + round-4 commentary | research analysis/redirect/r4-a/ | analysis/handoffs/round-4-redirect.md | no ready leads; rejection review present (§Rejection review). Coordinator inspected it: claims scoped to code/data decision; no unsupported prerequisite; independent coordinator check found 1 JSR/JMP-to-fixed-bank-entry pattern in ~100 KB non-PCM data (chance level) -> accepted. L011 = editorial items for final acceptance. |
| final | acceptance (editorial audit) | complete 2026-12-09 | pass-004 + round-4 commentary | pass-004 map validate ok; commentary verify byte-identical (game.asm c9ac1efa...); audit ok (983 regions, 963 units, editorial_audit reviewed; commentary/audit.json) | analysis/handoffs/final-acceptance.md | L011 applied+verified; coordinator re-ran verify+audit: ok |

### Coordinator terminal handoff (2026-12-09)

- Workflow reached its documented terminal handoff: round-4 redirect terminal (rejection review inspected and accepted), every byte classified, final editorial audit and byte-identical verification passed.
- ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).
- Final checkpoint: pass-004 (maps/pass-004.json = maps/current.json; analysis/pass-004-verification.json). Commentary: commentary/source/game.asm, reading copy commentary/reading-after.asm, commentary/audit.json, commentary/editorial-audit.md.
- Execution coverage (separate metric): static-only code 10767 B; remaining bytes of code observed (mix of natural and RAM-patched artificial scenarios).
- Residual risks (see round-4-redirect.md §Residual risk): 4 callerless/entry-unconfirmed routines (251 B); generic data formats not decoded (L003-L005, semantic only); DmcSampleB extent computed not observed.
- Leads: L001-L011 recorded in analysis/leads.json; no ready leads remain.
- Toolkit issues: TK-001 (confirmed bug, emulator.input button/pressed form ignored), TK-002..TK-004 (missing features / minor); none blocking. See analysis/toolkit-issues.md.
- Archive preparation: archive-options.json written after inspecting /root/romatlas/scripts/archive.py contract. documents = 13 phase handoffs + per-round commentary progress/uncertainties records (historical); omitted_documents = per-round copies of toolkit-generated commentary AGENTS/prompt/workflow.md (byte-identical boilerplate). All Markdown in analysis/ and commentary/ accounted for. Archive NOT executed; no cleanup performed (not authorized).


## Pass pass-001 (round 1 disassembly, 2026-12-09)

Baseline created (maps/baseline.json, generated/baseline, analysis/baseline-verification.json: byte_identical true).
Checkpoint **pass-001**: maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json
(ok true, byte_identical true, map sha256 7e4beed13f43803da55c46ce38b27b6b6609f25b4ffa736dfb2123198685588a).
Internal store analysis/state.json (976 regions), export maps/current.json, map.validate ok.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Execution coverage (separate metric): 10950 observed opcode offsets, 22532 code bytes in observed
instruction runs; 13951 code bytes static-only. Commentary/editorial review not yet done.

| Bank | Classified | Unknown |
|---|---|---|
| PRG00 | Data 8192 | 0 |
| PRG01 | Code/Observed 4674, Code/Static 3442, Data 76 | 0 |
| PRG02 | Data 8192 | 0 |
| PRG03 | Code/Observed 2414, Code/Static 1915, Data 3863 | 0 |
| PRG04 | Data 8192 | 0 |
| PRG05 | Code/Observed 1147, Code/Static 456, Data 6589 | 0 |
| PRG06 | Data 8192 | 0 |
| PRG07 | Code/Static 87, Data 8105 | 0 |
| PRG08 | Data 8192 | 0 |
| PRG09 | Data 8192 | 0 |
| PRG10 | Data 8192 | 0 |
| PRG11 | Data 8192 | 0 |
| PRG12 | Data 8192 | 0 |
| PRG13 | Data 8192 | 0 |
| PRG14 | Data 8192 | 0 |
| PRG15 | Data 8192 | 0 |
| PRG16 | Code/Observed 114, Code/Static 714, Data 7364 | 0 |
| PRG17 | Code/Observed 1181, Code/Static 1813, Data 5198 | 0 |
| PRG18 | Code/Observed 4729, Code/Static 2974, Data 489 | 0 |
| PRG19 | Data 8192 | 0 |
| PRG20 | Data 8192 | 0 |
| PRG21 | Data 8192 | 0 |
| PRG22 | Data 8192 | 0 |
| PRG23 | Data 8192 | 0 |
| PRG24 | Data 8192 | 0 |
| PRG25 | Data 8192 | 0 |
| PRG26 | Data 8192 | 0 |
| PRG27 | Data 8192 | 0 |
| PRG28 | Data 8192 | 0 |
| PRG29 | Data 8192 | 0 |
| PRG30 | Code/Observed 3477, Code/Static 1745, Data 2970 | 0 |
| PRG31 | Code/Observed 4796, Code/Static 805, Data 2591 | 0 |
| header | Data 16 | 0 |
| CHR00-31 | Image 262144 | 0 |

Evidence: see analysis/investigation.md (method, roots, tables, data rationale), analysis/scenarios.json
(routes, snapshots), traces/run1-3/log.txt. Leads produced L001-L006 (analysis/leads.json); none consumed.
Toolkit: 3 findings (1 confirmed bug TK-001, 2 missing features TK-002/TK-003) in analysis/toolkit-issues.md; none blocking.
Status: incomplete as a project (structural classification complete, but static-only code reachability,
data formats, commentary and editorial gates remain).

## Round 1 commentary (2026-12-09)

Prepared commentary/ from pass-001.  All 976 regions are named and commented in
commentary/source/game.asm: 398 named routines, 1605 symbolic branch labels, 125 RAM symbols,
and notes for every data block.  The block-level depth is uneven; see the handoff for the gaps.
Verification: commentary.py verify gives byte_identical true.  The reading copy is
commentary/reading-after.asm.  The generator and notes are in analysis/commentary-generator/.
Handoff: analysis/handoffs/round-1-commentary.md.  Classification is unchanged (pass-001).

## Round 1 redirect (attempt r1-a, 2026-12-09)

Input pass-001 + round-1 commentary; classification unchanged (100.00%, 0 unknown). Research in
analysis/redirect/r1-a/ (experiments.json, exp_*.json, snaps/, shots/). Results: banks 0/2/4 identified
as horizon art (31:$EEE6 record table, observed contexts + Read trace); 106 Static code regions
(5711 bytes) and 15/29 conf-0.75 roots observed in artificial landing/promotion/password/final-mission
scenarios; $800F at $E2C5 runs with bank 18 (observed); $A27E/$A396 bank 5 observed; decoy/gun confirmed;
"PromotionScreen" is the pilot-code display; password codec reproduced. Progression: landing (carrier and
runway), mission success, promotion, medals, pilot code, high score/credits, password entry, bonus missions
6-11 and final-mission success visited; no separate ending exists. Leads: L001/L006 verified; L002, L007,
L008 ready (labels/evidence/provenance and commentary fixes; no byte-kind changes). Toolkit: TK-004 added.
Handoff: analysis/handoffs/round-1-redirect.md.

## Pass pass-002 (round 2 disassembly, 2026-12-09)

Input pass-001 state (analysis/state.json restored via map.load; backup scratch/pass002/state.pass-001.backup.json).
Checkpoint **pass-002**: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json
(ok true, byte_identical true, map sha256 dc2c3f54290bf94ebfe184d5c0678213e2151b0788888d02cea8ec17e7a14557).
Internal store analysis/state.json (983 regions), export maps/current.json, map.validate ok, analysis.unknown total 0.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Byte kinds unchanged (Code 36483, Data 225677, Image 262144). Execution coverage (separate metric): Code/Observed
24550 bytes (543 regions; was 22532), Code/Static 11933 bytes (306 regions; was 13951). Of the newly Observed regions,
67 (1694 bytes) + 4 (36 bytes) come from ARTIFICIAL RAM-patched scenarios (r1-a saved contexts; pass-002 two-player
patch) and 5 (288 bytes) from a NATURAL options-screen run; evidence text states which. Reachability claims stay separate.

Per bank (bytes split at bank boundaries):
| Bank | Classified | Unknown |
|---|---|---|
| header | Data 16 | 0 |
| CHR00-31 | Image 262144 | 0 |
| PRG00 | Data 8192 | 0 |
| PRG01 | Code/Observed 4738, Code/Static 3378, Data 76 | 0 |
| PRG02 | Data 8192 | 0 |
| PRG03 | Code/Observed 2582, Code/Static 1747, Data 3863 | 0 |
| PRG04 | Data 8192 | 0 |
| PRG05 | Code/Observed 1275, Code/Static 328, Data 6589 | 0 |
| PRG06 | Data 8192 | 0 |
| PRG07 | Code/Observed 87, Data 8105 | 0 |
| PRG08 | Data 8192 | 0 |
| PRG09 | Data 8192 | 0 |
| PRG10 | Data 8192 | 0 |
| PRG11 | Data 8192 | 0 |
| PRG12 | Data 8192 | 0 |
| PRG13 | Data 8192 | 0 |
| PRG14 | Data 8192 | 0 |
| PRG15 | Data 8192 | 0 |
| PRG16 | Code/Observed 118, Code/Static 710, Data 7364 | 0 |
| PRG17 | Code/Observed 1630, Code/Static 1364, Data 5198 | 0 |
| PRG18 | Code/Observed 5305, Code/Static 2398, Data 489 | 0 |
| PRG19 | Data 8192 | 0 |
| PRG20 | Data 8192 | 0 |
| PRG21 | Data 8192 | 0 |
| PRG22 | Data 8192 | 0 |
| PRG23 | Data 8192 | 0 |
| PRG24 | Data 8192 | 0 |
| PRG25 | Data 8192 | 0 |
| PRG26 | Data 8192 | 0 |
| PRG27 | Data 8192 | 0 |
| PRG28 | Data 8192 | 0 |
| PRG29 | Data 8192 | 0 |
| PRG30 | Code/Observed 3737, Code/Static 1485, Data 2970 | 0 |
| PRG31 | Code/Observed 5078, Code/Static 523, Data 2591 | 0 |

Changes: L002 provenance/evidence upgrade (reused r1-a exp_*.json without replay); L007 data labels/extents
(7 new regions from splits of 18:$9F1D, 17:$B586, 17:$BE2F, 30:$C000); natural run scratch/pass002/opt_run
(GameMode cycling) and artificial run scratch/pass002/twop_run ($0110=3 crash). Leads: L002, L007 verified;
L008 map part applied, commentary part pending. No new toolkit issues (TK-001..TK-004 unchanged; see
analysis/toolkit-issues.md). Handoff: analysis/handoffs/round-2-disassembly.md.
Status: incomplete as a project (structural classification complete; 11933 static-only code bytes,
generic-data formats and commentary/editorial gates remain).

## Round 2 commentary (2026-12-09)
Map changed (pass-002), so the round-1 commentary was preserved whole under analysis/round-1/
(commentary/ and commentary-generator/) and commentary/ was re-prepared from pass-002.  Names,
comments and review carried by (bank, CPU address) / physical start through the generator
(new analysis/commentary-generator/notes_r2.py); L007/L008 commentary applied; round-1
header-only backlog (42 routines of 40+ instructions) given block comments.  Verify
byte_identical = true (game.asm sha256 c89b13e5...), reading copy refreshed, 983/983 review
entries reviewed, audit not run.  Classification unchanged (100%, 0 unknown).  Handoff:
analysis/handoffs/round-2-commentary.md.  No toolkit issues found in this phase.

## Pass pass-003 (round 3 disassembly, 2026-12-09)

- Input pass-002; L009 map part applied after independent re-check of saved r2-a evidence (no replay, no gameplay).
- 7 Code regions Static -> Observed from the NATURAL take-off run (162 bytes; 446,448,450,452,454,455,608); partial counts for
  445/456; bank-1 RTS-table handlers 119/121/122/123 conf 0.9; consumer evidence for 430/490/704; DmcSampleA (639) Data/Observed
  (721 natural DMC reads); notes on 982 and 630. No boundary/kind/label changes.
- Checkpoint pass-003 byte-identical (map sha256 b9c0394c...ec45); validate ok; 0 unknown.
- Code/Observed 24712, Code/Static 11771, Data 225677 (320 Observed), Image 262144. Per-bank table:
  analysis/handoffs/round-3-disassembly.md (also scratch/pass003/perbank.json). Status: incomplete.
- No toolkit issues found this pass (TK-001..TK-004 unchanged; analysis/toolkit-issues.md).

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Round 3 commentary (2026-12-09)

- Map changed (pass-003, b9c0394c...ec45): round-2 commentary preserved in analysis/round-2/commentary/ (+ generator snapshot
  analysis/round-2/commentary-generator/); fresh `commentary.py prepare` baseline (byte-identical, 983 regions).
- Carried over via analysis/commentary-generator + new notes_r3.py. L009 commentary part applied; concrete defects fixed
  (PlanesDowned/ShootDownObject, debrief captions, GunTracerFrames, RollSceneryKind, Debrief_LandingScore); block comments for
  the 30-39 instruction header-only routines.
- Fresh verify byte_identical = true (game.asm sha256 4d4bbb98...785b); reading copy refreshed; review.py 983/983 reviewed,
  442 units; editorial_audit pending. Classification unchanged (100%, 0 unknown). Handoff: analysis/handoffs/round-3-commentary.md.
  No toolkit issues found in this phase.

## Pass pass-004 (round 4 disassembly, 2026-12-09)

- Input pass-003. The L010 map part was applied after an independent re-check of the saved r3-a coverage. There was no replay and no gameplay (scratch/pass004/review.py: all counts match, no misaligned fetches, no fetches in Data/Image, banks match every run context).
- 6 Code regions (46 bytes) went Static -> Observed on NATURAL evidence (missile_nat). 34 regions (958 bytes) went Static -> Observed with evidence marked ARTIFICIAL or artificial ancestry (lowB/lowctl/pause_alt/pause_alt2). 16 partial regions (1477 bytes) stay Static with fetched counts recorded. No boundary, kind or label changed.
- Checkpoint pass-004 is byte-identical (map sha256 23fd78f6...2be5). validate ok; 0 unknown; 983 regions.
- Code/Observed 25716, Code/Static 10767, Data 225677 (320 Observed), Image 262144. The per-bank table is in analysis/handoffs/round-4-disassembly.md (also scratch/pass004/perbank.json). Status: incomplete.
- L010 verified (map part); its commentary items are listed in the handoff for the commentary phase. L003-L005 are still open.
- No toolkit issues found this pass (TK-001..TK-004 unchanged; analysis/toolkit-issues.md).

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Round 4 commentary (2026-12-09)
- Map changed (pass-004, 23fd78f6...e5): round-3 commentary preserved in analysis/round-3/commentary/ (+ generator snapshot
  analysis/round-3/commentary-generator/); fresh `commentary.py prepare` baseline (byte-identical, 983 regions).
- Carried over via analysis/commentary-generator + new notes_r4.py (only 40 provenance markers changed). L010 commentary part
  applied (missile launch/low-altitude crash, WSO screen + BAIL OUT, debrief picture/TARGET VALUE, flares, short-press polling);
  Debrief_SkillBonus -> Debrief_TargetValue; header defects fixed; optional 25-29-instruction polish done.
- Verify byte-identical (game.asm 18d186d6...31c5); reading copy refreshed; 983/983 reviewed, 445 units; editorial_audit pending.
  Classification unchanged (100%, 0 unknown). Handoff: analysis/handoffs/round-4-commentary.md.

## Final acceptance: commentary editorial audit (2026-12-09)
- Input pass-004 (unchanged, map validate ok; no new checkpoint). L011 applied and marked verified (notes_final.py);
  uncertainties.md resolved items updated; 17 raw-RAM prose references symbolized, SetVisitedTargetBit wording fixed,
  WSO/pause wording aligned; review.py splits spanning routine units (983 entries / 963 units reviewed).
- commentary.py verify byte-identical (game.asm c9ac1efa...c2de8), read ok, audit ok (commentary/audit.json);
  editorial_audit reviewed (commentary/editorial-audit.md). Handoff: analysis/handoffs/final-acceptance.md.
- ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

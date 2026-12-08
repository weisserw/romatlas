# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log

- 2026-12-06: Coordinator started (goal.md). Round 1, phase: disassembly (prompts/disassembly.txt). Input checkpoint: none (fresh workspace). Status: launched.

## Round 1 disassembly pass (2026-12-06)

- Baseline: `python3 run.py baseline` -> maps/baseline.json, generated/baseline, byte_identical true.
- Game: Dragon Spirit: The New Legend (MMC3). Scenarios S01-S08 in analysis/scenarios.json (boot/title/story/prologue,
  Gold-Dragon area 1, all 9 areas by RAM warp, death/respawn, game over; bosses/ending deferred).
- Method: traced windows (tracing ~10x slower) -> observed contexts/edges; custom bank-aware closure
  (analysis/tools/closure.py) seeded by observed code plus executed dispatch tables; whole-bank generic data for
  banks with no code evidence; CHR as Image.
- Checkpoints: pass-001 (90.68%), pass-002 (current). Verification: analysis/pass-002-verification.json,
  ok=true, byte_identical=true, map sha256 72c54984432045738910af27e85e3e264441b6c238c2106d12a0b584550a33d9.
- Regions: 458 (Code 16509 B, Data 91240 B, Image 131072 B).

ROM classification: 91.10% (238821 / 262160 bytes classified; 23339 bytes unknown).

| Area | classified | code | data/image | unknown |
|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 |
| PRG 0 | 8192 | 0 | 8192 | 0 |
| PRG 1 | 2409 | 1385 | 1024 | 5783 |
| PRG 2-10 | 9 x 8192 | 0 | 73728 | 0 |
| PRG 11 | 1724 | 1724 | 0 | 6468 |
| PRG 12 | 8192 | 0 | 8192 | 0 |
| PRG 13 | 5018 | 5018 | 0 | 3174 |
| PRG 14 | 6084 | 6002 | 82 | 2108 |
| PRG 15 | 2386 | 2380 | 6 | 5806 |
| CHR | 131072 | 0 | 131072 | 0 |

- Execution coverage (separate metric): 7426 unique executed ROM opcode addresses (analysis/traces/trace_r1b.json).
- Leads consumed: none (fresh). Produced: L001-L007 (analysis/leads.json).
- Toolkit findings: 2 confirmed/suspected bugs (TK-001 input params, TK-002 budget param, TK-005 kinds null) and
  2 missing features (TK-003 JSR stop on MMC3, TK-004 trace speed); none blocking. See analysis/toolkit-issues.md.
- Status: incomplete (23339 bytes unknown). Handoff: analysis/handoffs/round1-disassembly.md.
- Round 1 disassembly: finished. Output checkpoint pass-002 (verified byte-identical). ROM classification: 91.10% (238821 / 262160 bytes classified; 23339 bytes unknown). Leads produced L001-L007. Handoff: analysis/handoffs/round1-disassembly.md. Coordinator review note: whole-bank generic Data for banks 0,2-10,12 rests partly on absence of execution while bosses/ending were not reached; redirect must review this (code-vs-data scan of those banks, bank-switch targets) under evidence-policy.md.
- Round 1 commentary: launched (input checkpoint pass-002).
- Round 1 commentary: finished (current-source readability complete). Input checkpoint pass-002 (no map change). Prepared commentary/ (prepare ok, byte-identical); all 611 review entries reviewed, 586 units; source commentary/source/game.asm built via analysis/tools/cmtbuild.py+cmtnotes.py. Verification: commentary.py verify ok=true byte_identical=true (analysis/round1-commentary-verification.json); reading-after.asm refreshed. ROM classification unchanged 91.10% (23339 B unknown). Leads: produced L008, updated L001/L007. Toolkit: TK-006. Handoff: analysis/handoffs/round1-commentary.md.
- Round 1 commentary: finished (coordinator accepted gate). Checkpoint pass-002 unchanged; fresh verify ok byte-identical (analysis/round1-commentary-verification.json); reading copy commentary/reading-after.asm. All 611 review entries covered. Deferred to final acceptance: 610 address-only local branch labels, sparse inline comments. New lead L008 (dispatch-table targets into unknown; analysis/commentary-table-targets.json). Handoff: analysis/handoffs/round1-commentary.md.
- Round 1 redirect: launched (input checkpoint pass-002).
- Round 1 redirect: finished. Attempt id r1-a1 (analysis/redirect/r1-a1/). Input checkpoint pass-002 (unchanged; ROM and map untouched). Leads consumed: L001, L002, L003, L004, L006, L008 (superseded by combined proposals); updated: L005 (invulnerability contract $4D/$50, area-1 boss killed by bombs, area-9/ending frontier), L007 (review item 1: no code in data banks 0,2-10,12; Data stands). Produced ready leads: L009 (7655 B Static code from extended bank-aware closure: complete dispatch tables + proven callee return contracts), L010 (15502 B data in 64 ranges), L011 (178 B unreferenced pad-2 routine $D9D9, code+tables). Proposed total 23335 of 23339 unknown bytes; 4 B left ambiguous (bank 13 $B618-$B61A, bank 14 $C15C). Runtime validation: boss/clear traces executed 740 new opcode addresses inside L009 proposals, all at predicted instruction starts, none in proposed data. Scenarios S09 (boss defeated), S10/S11 (area 9, ending attempted). Handoff: analysis/handoffs/round1-redirect.md.
- Round 1 redirect: finished (attempt analysis/redirect/r1-a1/). Ready leads L009 (~7655 B code, high), L010 (~15502 B data, high), L011 (178 B debug routine, medium); 4 B ambiguous (bank13 $B618, bank14 $C15C). Coordinator review item (whole-bank data) resolved: no code evidence in banks 0,2-10,12 (L007 verified). Boss area 1 reached/killed with $4D=$1F,$50=$80 survival patch; ending not reached. Handoff: analysis/handoffs/round1-redirect.md.
- Round 2 disassembly: launched (input checkpoint pass-002; leads L009-L011).

## Round 2 disassembly pass (2026-12-07)

- Input checkpoint pass-002 (map sha256 72c549...33d9, 23339 B unknown); state.json restored via map.load; all prior classifications preserved (only previously unknown bytes annotated). commentary/ (source, review.json) untouched.
- Leads consumed (all verified, applied): L009 code 7655 B (closure2.py re-run reproduced closure2.json byte-identically; 211 regions: 46 Observed sub-runs from r1-a1 artificial traces S09/S11, rest Static), L010 data 15502 B (64 ranges, Static, per-range rationale in evidence), L011 bank 14 $D9D9 pad-2 debug routine (153 B Code Static conf 0.7 + 25 B tables; structural only, reachability unknown).
- Independent verification (analysis/round2/verify_proposals.py/.json, verify_targets.py): proposals only in unknown bytes, no overlap; every code run decodes exactly on the closure grid; 694 traced instruction starts at predicted starts with matching bank context, 0 mid-instruction, 0 in proposed data; no JSR/JMP/branch target into proposed data; only data read on new code = RTS dummy read $A953.
- Residual 4 B kept Unknown (lead L012): bank 13 $B618-$B61A, bank 14 $C15C (no reference; code-vs-data ambiguous).
- Gameplay: ending probe (L005/S11) - maiden text in state 12 hangs even without the $47 patch; joypad is polled ($2A); exit condition unknown -> redirect. No other productive gameplay remaining for classification (no unknown bytes depend on it).
- Checkpoint pass-003: analysis/pass-003-verification.json ok=true, byte_identical=true, map sha256 38ea1bdfe1f6e41d028f48ec3242c47f8c4a284c064c08853f8801ea025e2604; map.validate ok; state.json == maps/current.json.
- Regions: 735 (Code 24317 B, Data 106767 B, Image 131072 B).

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

(Rounded figure; exact 99.9985%. Not complete: 4 bytes unknown.)

| Area | classified | code | data/image | unknown |
|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 |
| PRG 0, 2-10, 12 | 8192 each | 0 | 8192 each | 0 |
| PRG 1 | 8192 | 1385 | 6807 | 0 |
| PRG 11 | 8192 | 2172 | 6020 | 0 |
| PRG 13 | 8189 | 6351 | 1838 | 3 |
| PRG 14 | 8191 | 7161 | 1030 | 1 |
| PRG 15 | 8192 | 7248 | 944 | 0 |
| CHR | 131072 | 0 | 131072 | 0 |

- Leads: consumed L009, L010, L011 (verified); updated L005; produced L012 (4 B residual).
- Toolkit: no new toolkit issues found this pass; existing TK-001..TK-006 unchanged (analysis/toolkit-issues.md).
- Status: incomplete (4 bytes unknown; commentary for the ~23.3 KB new regions pending). Handoff: analysis/handoffs/round2-disassembly.md.
- Round 2 disassembly: finished. Checkpoint pass-003 verified byte-identical. ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown) — exact 99.9985%, NOT complete. L009/L010 applied, L011 applied (structure only, reachability unknown). New L012 (4 ambiguous bytes bank13 $B618-$B61A, bank14 $C15C). Ending (L005) still unreached. Handoff: analysis/handoffs/round2-disassembly.md.
- Round 2 commentary: launched (input checkpoint pass-003).
- Round 2 commentary: finished (current-source readability complete). Input checkpoint pass-003 (map changed since round 1: round-1 commentary preserved under analysis/round-1/, fresh baseline prepared, names carried by address). All 737 review entries reviewed (460 with carried round-1 credit), 1199 units; 0 mechanical placeholders, 0 address-only labels (276 hand-named + 604 role-scheme local labels), inline comments 108. New L009/L010/L011 code and data documented (object VM handlers, spawn/drop chain, stage ops, player sequences, player effects, debug routine). Verification: commentary.py verify ok=true byte_identical=true (analysis/round2-commentary-verification.json, source sha256 99088e8a...550e); reading-after.asm refreshed. ROM classification unchanged 262156/262160 (4 B unknown, L012). Leads: no new ids; L005 and L012 notes added. Toolkit: no new issues (TK-006 workaround still used). Handoff: analysis/handoffs/round2-commentary.md.
- Round 2 commentary: finished (gate accepted). Checkpoint pass-003; verify ok byte-identical (analysis/round2-commentary-verification.json); reading copy refreshed; round-1 commentary archived at analysis/round-1/. 737/737 review entries; no address-only labels/placeholder summaries remain. Handoff: analysis/handoffs/round2-commentary.md. No new leads (L005, L012 annotated).
- Round 2 redirect: launched (input checkpoint pass-003; focus L012 4 B, L005 ending).

## Round 2 redirect (attempt r2-a1, 2026-12-07)
- Input checkpoint pass-003 (map sha256 38ea1bdf...2604, 262156/262160). ROM/map/state/commentary unchanged.
- L012 (4 B): reopened with combined constraints -> ready: $B618-$B61A and $C15C proposed Code (Static, reachability unknown):
  orphaned `stx $0F; rts` slot-cursor save after a jsr->jmp tail call, and a `tay` A-entry of NtAddr_Step (ROM-wide tay-dispatch idiom,
  LoadPalette dual-entry precedent). Conflict check: no reads/coverage/indexed bases.
- L005: VERIFIED - ending reached (artificial survival patch). Text-scene hang was input (needs A then B); stone rooms are contact warps
  (type $8B, Col_PlayerOnly). Route area 8 -> castle sub-stages 9,10,11,13,12 -> gargoyle, multi-head dragon, sorcerer, final boss $DC ->
  MainState $1A ending + credits to "PRESENTED BY NAMCO". Scenarios S10/S11 visited, new S12.
- New L013 (ready, 0 B): $D2DE/$D4C9 Data blocks are exact length-prefixed PPU blocks read by PpuBuf_AppendBlock (commentary fix).
- Records: analysis/redirect/r2-a1/ (notes.md, tools/, snapshots/, logs/, frames/). Handoff: analysis/handoffs/round2-redirect.md.
- Recommendation: another round (disassembly review of L012 -> possibly 100% classification; commentary for L012/L013 and new gameplay facts).
- Round 2 redirect: finished (attempt analysis/redirect/r2-a1/). L012 made ready (4 B as Code/Static: bank13 $B618 dead tail `stx $0F; rts`, bank14 $C15C `tay` alternate entry; reachability not claimed). L013 commentary fix (readers of $D2DE/$D4C9 = PpuBuf_AppendBlock). L005: ending + credits reached via patched route (scenarios S10-S12). Handoff: analysis/handoffs/round2-redirect.md.
- Round 3 disassembly: launched (input checkpoint pass-003; lead L012).

## Round 3 disassembly pass (2026-12-07)

- Input checkpoint pass-003 (map sha256 38ea1bdf...2604, 262156/262160). state.json restored via map.load (pre-pass copy analysis/round3/state.before.json); all prior classifications preserved; only the 4 unknown bytes annotated. commentary/ untouched. ROM unchanged (sha256 7cde9880...6f72).
- Lead L012 (consumed, verified/accepted, each piece evaluated independently under evidence-policy.md):
  - bank 13 $B618-$B61A (file 0x1b628, 3 B, ctx [-,13,14,15]) `86 0F 60` = stx $0F; rts -> Code, Static, conf 0.6. Exact gap between Player_FireSpecial's jmp Shot_SpawnPattern and Shot_SpawnPattern; operand = shot-slot cursor saved exactly like Shot_Spawn's exit $B6C4 (only other `86 0F` in bank 13); consistent with a jsr->jmp edit. Data competitor has no support.
  - bank 14 $C15C (file 0x1c16c, 1 B, ctx [-,-,14,15]) `A8` = tay -> Code, Static, conf 0.5 (weaker). Precedes Y-only dispatcher NtAddr_Step; matches the ROM's tay+table+jmp() dispatcher idiom (Player_Special, ShotsUpdate_Next, ObjOp/ObjOpX, Text_DispatchOp) and LoadPalette/LoadPaletteY dual entry; not a fill byte, no alignment role.
  - Reachability NOT claimed for either (no caller known; not Observed; not claimed dead). l012_check.py reproduced: no trace coverage/reads; only bank-15 `lda $B600,y` (reads bank 11).
- Trace conflict check (bounded): all saved traces (trace_r1b, r1-a1 trace_bt0, trace_end1) vs current map: 0 executed offsets outside Code, 0 mid-instruction (analysis/round3/trace_conflicts.json). Ending route S10-S12 was untraced in round 2; not repeated (no unknown bytes depend on it).
- Gameplay: none run this pass (no unknown bytes remain that gameplay could resolve; ending already visited in r2-a1).
- Checkpoint pass-004: analysis/pass-004-verification.json ok=true, byte_identical=true, map sha256 19e7ad9c755c5cc818c66e0ba176c103da29ad5fb63e5e31bbca75d8bdb37d9b; map.validate ok; maps/current.json == maps/pass-004.json.
- Regions: 737 (Code 652 regions / 24321 B, Data 84 / 106767 B, Image 1 / 131072 B).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Area | classified | code | data/image | unknown |
|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 |
| PRG 0, 2-10, 12 | 8192 each | 0 | 8192 each | 0 |
| PRG 1 | 8192 | 1385 | 6807 | 0 |
| PRG 11 | 8192 | 2172 | 6020 | 0 |
| PRG 13 | 8192 | 6354 | 1838 | 0 |
| PRG 14 | 8192 | 7162 | 1030 | 0 |
| PRG 15 | 8192 | 7248 | 944 | 0 |
| CHR | 131072 | 0 | 131072 | 0 |

- Leads: consumed L012 (accepted); produced none. L013 (commentary refinement) remains open for commentary.
- Toolkit: no toolkit issues found this pass; existing TK-001..TK-006 unchanged (analysis/toolkit-issues.md).
- Status: all bytes structurally classified, but NOT declared complete: commentary for the 4 new bytes and L013, and the final editorial audit / byte-identical verification of the commentary source, are still pending. Handoff: analysis/handoffs/round3-disassembly.md.
- Round 3 disassembly: finished. Checkpoint pass-004 verified byte-identical. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). L012 accepted (bank13 $B618-$B61A conf 0.6; bank14 $C15C conf 0.5; Code/Static, no reachability claim). Saved traces: no conflicts; ending route was never traced (coordinator: redirect should trace it). Handoff: analysis/handoffs/round3-disassembly.md.
- Round 3 commentary: launched (input pass-004; L013 + new bytes + remaining editorial issues).
- Round 3 commentary: finished (current-source readability complete). Input checkpoint pass-004 (262160/262160 classified, 0 unknown). Map changed since round 2: round-2 commentary preserved under analysis/round-2/ (identical copy), fresh baseline prepared, names/comments carried by address; review credit carried for 541/737 entries with unchanged region text, 196 round-3. L012 bytes documented (Player_FireSpecial_OrphanTail, NtAddr_StepA; no caller known, no reachability claim); L013 applied (PictureScreenPpuBlock/TextScreenPpuBlock read by PpuBuf_AppendBlock; lead -> verified); r2-a1 route facts applied (castle sub-stages, $8B contact warp, A/B text scene, ending MS19_EndingInit -> $1A). ~395 generic branch labels hand-named; 158 (+48 Return) remain in short routines; 0 mechanical summaries / address-only labels. Verification: commentary.py verify ok=true byte_identical=true (analysis/round3-commentary-verification.json, source sha256 fbbe5805...f423); reading-after.asm refreshed. Final audit not run (ready for final acceptance). Toolkit: no new issues. Handoff: analysis/handoffs/round3-commentary.md.
- Round 3 commentary: finished (gate accepted). pass-004; verify byte-identical (analysis/round3-commentary-verification.json); round-2 commentary saved analysis/round-2/; 737/737 entries; L013 verified; uncertainties in commentary/uncertainties.md. Handoff: analysis/handoffs/round3-commentary.md.
- Round 3 redirect: launched (input pass-004; tasks: trace ending route vs map, review uncertainties, terminal/final-acceptance recommendation).
- Round 3 redirect (r3-a1): finished. Input pass-004 (0 unknown); ROM/map/state/commentary unchanged. Late-game route TRACED for the first time (castle 9-13, dragon boss, sorcerer, final boss, blue ending/credits, gold route end + gold ending, prologue -> new-game screens): 8 runs, 6964 fetched opcodes, 18888 ROM read offsets; 0 fetches in Data/Image, 0 mid-instruction, 0 bank-context mismatches, 0 unexplained data reads in Code (legacy traces also clean). Whole-bank data: 0 fetches, reads in banks 0,2-4,7-10,12. Findings: NextAreaGold has 7 entries (gold route 0->2->3->6->12, runtime-confirmed); gold ending visited; MS0E observed as the post-prologue new-game picture screen. Leads: L014 ready (commentary-only), L015 optional (provenance upgrade of 191 Static code regions). Scenarios S13/S14 added. Recommendation: final acceptance (editorial audit with L014 + byte-identical verification). Handoff: analysis/handoffs/round3-redirect.md.
- Round 3 redirect: finished (analysis/redirect/r3-a1/). First traced late-game/ending runs (8 runs, 6964 distinct fetch PCs): 0 conflicts with pass-004 map. Ready L014 (comments only: gold-route table has 7 entries). L015 optional provenance upgrade (191 regions Static->Observed) — coordinator decision: deferred (no classification change; would alter map/checkpoint). Recommendation: final acceptance. Handoff: analysis/handoffs/round3-redirect.md.
- Final acceptance (commentary phase, final audit): launched (input pass-004).
- Final acceptance: finished. pass-004 unchanged (262160/262160, 0 unknown). L014 applied (comments only) -> verified; 141 generic local labels renamed; editorial_audit recorded reviewed. commentary.py audit ok=true byte_identical=true, 737 regions / 1203 units (analysis/final-audit.json); fresh verify byte-identical (analysis/final-verification.json, game.asm sha256 1b7a0545...); reading-after.asm refreshed. Residual: tentative semantic meanings (commentary/uncertainties.md); L015 optional/deferred. Handoff: analysis/handoffs/final-acceptance.md.
- Final acceptance: finished. Final editorial audit passed (analysis/final-audit.json: 737/737 regions, 1203/1203 units, editorial_audit true); fresh verify byte-identical (analysis/final-verification.json); reading copy refreshed. archive.editorial_status (read-only check by coordinator): complete=true. L014 verified; L015 deferred (optional provenance upgrade). Handoff: analysis/handoffs/final-acceptance.md.
- Archive preparation: archive-options.json written after inspecting toolkit scripts/archive.py contract. documents = all analysis/handoffs/*.md, analysis/redirect/r*-a1/notes.md, historical commentary progress/uncertainties under analysis/round-1/, round-2/. omitted_documents = generated boilerplate copies (AGENTS.md, prompt.md, workflow.md) in analysis/round-1/commentary and round-2/commentary. Every unrecognized Markdown file in analysis/ and commentary/ is accounted for. Archive NOT executed (not authorized).

## Terminal coordinator handoff (2026-12-07)

- Workflow state: TERMINAL — whole-ROM classification reached and final acceptance passed. Rounds run: 3 (disassembly → commentary → redirect each), plus final acceptance.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Final checkpoint pass-004 (maps/pass-004.json = maps/current.json), byte-identical.
- Lowest-confidence classifications: bank13 $B618-$B61A (Code/Static, conf 0.6) and bank14 $C15C (Code/Static, conf 0.5); no reachability claimed. Late-game trace (r3-a1) found 0 conflicts.
- Gameplay: all areas, bosses, final boss, normal and gold endings/credits visited (RAM-patched routes; analysis/scenarios.json).
- Residual editorial uncertainty (tentative game meanings): commentary/uncertainties.md. Open optional lead: L015.
- Toolkit issues: analysis/toolkit-issues.md (TK-001..TK-006, none blocking).

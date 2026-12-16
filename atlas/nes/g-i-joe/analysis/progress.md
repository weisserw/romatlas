# Progress (coordinator ledger)

## Coordinator
- Round: 3
- Phase 1 disassembly: accepted after coordinator review (one correction cycle). Output checkpoint pass-001-r2.
- Phase 2 commentary: accepted after coordinator review (one resume for branch-level gaps). Byte-identical; editorial audit pending by design.
- Phase 3 redirect (round 1): accepted. Filler rule and $BFDF reversal independently re-checked by coordinator. 30 proposal groups ready.
- Round 2 disassembly: accepted. Output checkpoint pass-002.
- Round 2 commentary: accepted. All routines, overlays and main data types checked against bytes; byte-identical.
- Round 2 redirect: accepted. 107 border/label groups ready (r2-a), no kind change.
- Round 3 disassembly: accepted. Output checkpoint pass-003.
- Round 3 commentary: accepted after coordinator sampling (banks 7, 10, 12, 14, 15). Byte-identical.
- Round 3 redirect: accepted. No structural proposal; no disassembly round justified. Fresh-reader sample: 7 of 64 routines had a wrong statement (estimate about 60 of 590 routines of 8+ instructions in banks 6-15, range 5-21%).
- Current phase: commentary correction pass on unchanged pass-003 (no disassembly needed). Full read of every routine against its instructions, sequential parts, log analysis/reading-pass.md:
  - Part A banks 6-8: done (29 of 170 routines had a wrong statement, corrected)
  - Part B banks 9-11: done (24 of 169 wrong, corrected)
  - Part C banks 12-13: done (25 of 145 wrong, corrected)
  - Part D banks 14-15 and overlays: done (40 of 276 routines and 3 of 24 overlays wrong, corrected). Coordinator checked from the worker logs that all source of Parts C and D was displayed in full.
  - Blind re-measurement with a new seed, including a run for raster lines: done (2 of 64 wrong, corrected; raster lines hold in 24 modes; analysis/redirect/r3-b/report.md)
  - Final acceptance: done by the coordinator. Editorial audit in commentary/editorial-audit.md.
- TERMINAL: whole-ROM complete. ROM classification 100.00% (393232 / 393232 bytes classified; 0 bytes unknown), checkpoint pass-003, final commentary audit passed, byte-identical. No ready lead. Open meanings: commentary/uncertainties.md; L-5 stays partly verified (behaviour under RAM patches, no effect on the map).
- Nothing was archived or published. Selection for the archive step: archive-options.json.
- Round 1 redirect queue (done): L-7..L-11, L-4 Roadpig, L-5 freeze, x-1 bosses, vehicles, game over, quest 2/3, terminal rejection review (L-1).
- Release year 1991 confirmed by coordinator search: Giant Bomb releases page and Wikipedia both date the NA release January 1991.


## Round 1, disassembly
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Per bank: PRG 0-15 and CHR 0-31 each 8192 classified / 0 unknown; header 16 / 0.
- Includes one judgement call, 13:$BFDF (BRK, confidence 0.6); see investigation.md I-4.
- Checkpoint: pass-001-final, byte-identical rebuild. pass-001 is an earlier one from the same pass with six weaker evidence notes.
- Runtime: 13209 PRG opcodes observed, none outside static code.
- Leads: L-1 to L-3 and L-6 verified, L-4 blocked, L-5 ready. Scenarios: analysis/scenarios.json.
- Toolkit: 1 suspected bug, 3 missing features, none blocking (analysis/toolkit-issues.md).

## Round 1, disassembly: evidence corrections (2026-12-15)
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Checkpoint pass-001-r2, byte-identical; map.validate ok; 13209 observed opcodes, none outside static code. Older checkpoints kept.
- Per bank unchanged: PRG 0-15 and CHR 0-31 each 8192 / 0 unknown; header 16 / 0. No byte changed between code and data.
- 17 unreferenced runs cut to 272 bytes; live bodies split off with their callers (investigation.md I-7). 8:$B02D settled (I-6).
- No new gameplay; observed.json unchanged.

## Round 2, disassembly (2026-12-15)
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Checkpoint pass-002, byte-identical; map.validate ok; 15618 observed opcodes, none outside static code.
- Per bank: PRG 0-15 and CHR 0-31 each 8192 classified / 0 unknown; header 16 / 0.
- 30 proposal groups: 28 accepted as proposed, 2 adjusted (P-01, P-28), none rejected. Nine tables merged. 2551 regions became 2598.
- One byte changed kind: 13:$BFDF, Code to Data (0.95).
- Leads: L-1, L-2, L-3, L-7, L-10, L-12 and L-14 updated; L-13 partly verified (stages 10 and 14 not traced).
- No gameplay. Toolkit: no new issues (analysis/toolkit-issues.md).
- Handoff with the list of changed regions: analysis/handoff-round2-disassembly.md.

## Round 2, commentary (2026-12-15)
- Commentary rebuilt on pass-002; all regions reviewed, editorial_audit pending. Byte-identical. Map unchanged.
- About 430 routines read against their code, 38 had a wrong statement; all corrected.
- Second part: the 247 routines not shown in the first part were read, 16 had a wrong statement. All 24 CHR overlays were compared with their disassembly, 4 were wrong. 1,208 script-named regions of seven types were checked by script: 25 metasprite counts were wrong, the object list and scene record notes were incomplete or misleading; generators fixed.
- Leads: L-16 to L-20 added, L-11 and L-13 updated. Handoff: analysis/handoff-round2-commentary.md.

## Round 3, disassembly (2026-12-15)
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Checkpoint pass-003, byte-identical; map.validate ok; 15618 observed opcodes, none outside static code.
- Per bank: PRG 0-15 and CHR 0-31 each 8192 classified / 0 unknown; header 16 / 0.
- 107 proposal groups: 86 accepted as proposed, 21 accepted with corrected role or evidence text, none rejected; all borders as proposed. 38 relabels and 7 comments applied, 6 texts updated for L-13. 2598 regions became 2896. No byte changed kind.
- Leads: L-13, L-16, L-17, L-19 to L-24 updated; L-21 to L-24 closed.
- No gameplay. Toolkit: no new issues (analysis/toolkit-issues.md).
- Handoff with the list of changed regions: analysis/handoff-round3-disassembly.md.

## Round 3, commentary (2026-12-15)
- Commentary rebuilt on pass-003; 2,896 regions reviewed, editorial_audit pending. Byte-identical after the last edit. Map unchanged.
- An interrupted worker's edits were checked in part and kept; details in the handoff.
- All 577 long runs read, 771 block notes added, 198 runs remain without one. 4 wrong statements found and corrected (bank 6: 2, 7: 1, 12: 1).
- Leads: L-25 added (ready). Handoff: analysis/handoff-round3-commentary.md.

## Round 3, redirect (2026-12-15)
- No map, state or commentary change. Runs are RAM-patched.
- L-25 verified: Raptor's bird rises. 13:$B850 and 9:$AADF also behave as commented.
- Accuracy sample (fixed seed): 64 routines, 352 notes; 7 wrong statements, 7 imprecise. 20 data regions, none wrong. Corrections are listed in the handoff, not applied.
- pass-003 borders: no overlooked reference found.
- Verdict: no further disassembly round; commentary corrections needed.
- Handoff: analysis/handoff-round3-redirect.md.

## Reading pass, part A: banks 6, 7, 8 (2026-12-15)
- Commentary only; map and state unchanged, nothing run. Corrections of the round 3 redirect handoff applied.
- 170 routines read in full (27, 60, 83); 28 had a wrong statement (6, 10, 12), 18 more were tightened. Log: analysis/reading-pass.md.
- Rebuilt source byte-identical; editorial_audit pending.

## Reading pass, part B: banks 9, 10, 11 (2026-12-15)
- Commentary only; map and state unchanged, nothing run.
- 169 routines read in full (78, 85, 6); 24 had a wrong statement (13, 9, 2), 14 more were tightened. Data notes of banks 6-11 checked. Log: analysis/reading-pass.md.
- Rebuilt source byte-identical; editorial_audit pending. Banks 12-15 still to be read.

## Round 3, re-measurement (2026-12-15)
- Reported only; commentary, map and state unchanged. No lead added or changed. Report: analysis/redirect/r3-b/report.md.
- Accuracy: new draw (seed 20261216), 64 routines of banks 6-15 and 4 overlays, none from r3-a. 2 wrong statements (12:$92D9, 14:$C143), 3 imprecise (6:$9EB3, 9:$BA7B, 10:$99F5), no wrong name. r3-a had 7 of 64; the intervals overlap.
- Raster: 24 split modes with stated lines measured, most of them RAM-patched, in one emulator. All agree except one value: 15:$F7B8 (mode 6), the background stays off for CutParam8 + 1 lines.
- The five corrections and the raster correction are proposals and still to be applied.

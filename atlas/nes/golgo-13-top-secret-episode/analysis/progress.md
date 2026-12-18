# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator state
- Round 1, phase: disassembly (pass 1) STARTED. Input checkpoint: none (baseline not run).
- Phase handoffs live in analysis/handoffs/rNN-<phase>.md.

## Round 1, disassembly pass 1: finished, checkpoint pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification covers every byte. Commentary, readability and editorial gates have not run, so the ROM is not complete.

| Bank | Code | Data | Text | Padding | Image | Classified | Unknown |
|---|---|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 | 16 | 0 |
| PRG 0 | 9 | 16294 | 0 | 81 | 0 | 16384 | 0 |
| PRG 1 | 6915 | 8265 | 931 | 273 | 0 | 16384 | 0 |
| PRG 2 | 2139 | 14226 | 0 | 19 | 0 | 16384 | 0 |
| PRG 3 | 3706 | 2806 | 9826 | 46 | 0 | 16384 | 0 |
| PRG 4 | 8037 | 8001 | 236 | 110 | 0 | 16384 | 0 |
| PRG 5 | 5380 | 10240 | 0 | 764 | 0 | 16384 | 0 |
| PRG 6 | 6204 | 9367 | 0 | 813 | 0 | 16384 | 0 |
| PRG 7 | 11151 | 4891 | 16 | 326 | 0 | 16384 | 0 |
| CHR (32 x 4 KiB) | 0 | 0 | 0 | 0 | 131072 | 131072 | 0 |
| Total | 43541 | 74106 | 11009 | 2432 | 131072 | 262160 | 0 |

- Map: 1,674 regions (1,160 code, 444 data, 5 text, 33 padding, 32 image). Provenance: 204 regions (5,285 bytes) Observed, where the toolkit traced every instruction; the other 1,470 Static.
- Execution coverage (separate metric): workspace helper interpreter 17,843 of 20,356 mapped instructions; toolkit traces 6,370 ROM opcode addresses in 19 scenes. 182 code regions (4,120 bytes) were not executed anywhere.
- Evidence: analysis/evidence/ (helper-cdl-r01.pkl, toolkit-coverage-r01.json, toolkit-scenes-r01.json), analysis/captures/, method and checks in analysis/investigation.md.
- Lead outcomes: no leads existed at the start. Seven new ones, L-001 to L-007, in analysis/leads.json; none blocks classification.
- Verification: `python3 run.py checkpoint pass-001` returned ok true and byte_identical true (analysis/pass-001-verification.json, map SHA-256 7a37dcca...029f3a). Input SHA-256 unchanged.
- Toolkit findings: TK-001 (missing feature, slow NES execution) and TK-002 (minor documentation mismatch), see analysis/toolkit-issues.md. Neither blocked the pass.

## Coordinator state
- Round 1, phase: commentary STARTED. Input checkpoint: pass-001. Input handoff: analysis/handoffs/r01-disassembly.md.

## Round 1, commentary: finished
- 1,674 of 1,674 regions and 1,160 of 1,160 code units named, explained and marked reviewed. Verify byte identical, reading copy refreshed, audit ok (analysis/r01-commentary-audit.json).
- Large data tables are explained by format and reader, not record by record.
- New structural leads L-008 to L-016 for redirect; the map was not changed. Handoff: analysis/handoffs/r01-commentary.md.

## Coordinator state
- Round 1 commentary ACCEPTED (1,674/1,674 regions, verify+audit ok; coordinator sampled five source areas).
- Round 1, phase: redirect STARTED. Input checkpoint: pass-001 + commentary r01.

## Round 1, redirect (attempt r01-a1): finished
- Classification unchanged: 100.00%, 0 unknown bytes gained. 19 boundary or kind corrections are ready (8,807 bytes covered, 37 change kind). Tested on a scratch map: valid and byte identical.
- Leads: L-008 to L-014 and new L-017 to L-019 ready; L-005, L-006, L-007 and new L-020 resolved; L-004, L-015 and L-016 rejected; new L-021 open.
- Sniper hit, final boss, END, maze message, continue limit and the $44 door freeze were reproduced in the toolkit from patched states.
- Comment corrections are listed in analysis/handoffs/r01-redirect.md. Next: a disassembly pass for the proposals, then commentary.

## Coordinator state
- Round 1 redirect ACCEPTED (19 proposals, 16 editorial corrections). Round 2 justified: apply the batch.
- Round 2, phase: disassembly STARTED. Input: pass-001, analysis/handoffs/r01-redirect.md.

## Round 2, disassembly pass 2: finished, checkpoint pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Text | Padding | Image | Classified | Unknown |
|---|---|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 | 16 | 0 |
| PRG 0 | 9 | 16294 | 0 | 81 | 0 | 16384 | 0 |
| PRG 1 | 6915 | 8265 | 931 | 273 | 0 | 16384 | 0 |
| PRG 2 | 2139 | 14226 | 0 | 19 | 0 | 16384 | 0 |
| PRG 3 | 3706 | 2806 | 9826 | 46 | 0 | 16384 | 0 |
| PRG 4 | 8037 | 8005 | 236 | 106 | 0 | 16384 | 0 |
| PRG 5 | 5380 | 10244 | 0 | 760 | 0 | 16384 | 0 |
| PRG 6 | 6204 | 9367 | 0 | 813 | 0 | 16384 | 0 |
| PRG 7 | 11151 | 4891 | 16 | 326 | 0 | 16384 | 0 |
| CHR (32 x 4 KiB) | 0 | 0 | 0 | 0 | 131072 | 131072 | 0 |
| Total | 43541 | 74114 | 11009 | 2424 | 131072 | 262160 | 0 |

- Map: 1,676 regions (1,160 code, 448 data, 5 text, 31 padding, 32 image); 204 Observed, 1,472 Static. 10 bytes change kind.
- Proposals: 17 applied as proposed; P-05 applied with an extra split; P-10 applied with Data instead of Code. Two more splits (L-022).
- Leads: L-008 to L-014 and L-017 to L-019 verified; L-021 narrowed, still open; L-022 added and verified.
- Verification: `python3 run.py checkpoint pass-002` returned ok true and byte_identical true (analysis/pass-002-verification.json). Input SHA-256 unchanged.
- Execution coverage unchanged; no emulator run in this pass. Commentary has not yet been carried over to the new regions.
- Toolkit: no new issue; TK-001 and TK-002 stand (analysis/toolkit-issues.md).
- Handoff with the exact region changes: analysis/handoffs/r02-disassembly.md.

## Coordinator state
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Round 2 disassembly ACCEPTED, checkpoint pass-002.
- Round 2, phase: commentary STARTED. Includes accuracy reread of code not checked by r01 redirect (16 errors were found in the ~1/3 that was).

## Round 2, commentary: finished
- Round 1 commentary preserved in analysis/round-1/; names and comments carried to pass-002 and the changed regions described.
- Accuracy reread of all 1,160 code regions in banks 0 to 7; tables checked against their readers, large ones by format and sample.
- 199 corrections (129 false or incomplete statements, 42 names, 16 table or string formats, 12 unclear wordings), listed in analysis/evidence/r02-comment-fixes.tsv. Redirect's corrections applied; two rows answered in the handoff.
- verify: byte identical. read: refreshed. audit: ok, 1,676 regions, 1,160 units (analysis/r02-commentary-audit.json).
- No new structural lead; L-021 open. Handoff: analysis/handoffs/r02-commentary.md.

## Coordinator state
- Round 2 commentary ACCEPTED subject to independent accuracy sampling. Sample fixed by coordinator: analysis/evidence/r02-accuracy-sample.json (120 random code regions >=20 bytes).
- Round 2, phase: redirect STARTED. Input: pass-002 + commentary r02.

## Round 2, redirect (attempt r02-a1): finished
- ROM classification unchanged: 100.00%. No map proposal.
- Accuracy sample, 120 of 120 regions judged: 12 errors (6 wrong facts, 1 misleading name, 5 unclear). 10.0% of regions, 95% interval 5.8 to 16.7%; wrong facts 5.0%.
- Eleven largest tables decoded: no boundary error. Leftover parts without a reader recorded as L-024.
- L-021 resolved (premise wrong), L-006 closed. L-023 added: suspected game mistake in the shot damage loop. The seven earlier suspected mistakes are confirmed by reading, two of them also in the helper.
- scenarios.json: three visits added. No practical shortcut to an unvisited milestone remains.
- Recommended: apply the corrections and make one targeted commentary pass over the 500 unsampled code regions, then sample again.
- Handoff: analysis/handoffs/r02-redirect.md.

## Coordinator state
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown), unchanged.
- Round 2 redirect ACCEPTED. No map proposals, so round 3 skips an empty disassembly pass.
- Round 3, phase: commentary STARTED (known corrections + targeted accuracy pass; measured error rate 12/120 regions). A fresh independent sample follows it.

### Round 3 commentary: interrupted, resumed 2026-12-16
- The session stopped after 210 logged corrections (analysis/evidence/r03-comment-fixes.tsv), already in commentary/annotations/. Banks 1 to 6 have corrections over their whole range; bank 7 was not reread. source/ and review.json are still the round 2 build.
- Remaining: bank 7, problems in shared symbols (g.txt), one label error (7:C010), rebuild, verify, read, audit, handoff analysis/handoffs/r03-commentary.md.

## Round 3, commentary: finished
- ROM classification unchanged: 100.00%. Map and baseline identical to pass-002.
- 258 corrections (115 wrong facts, 93 incomplete, 28 names, 20 wordings, 2 format), listed in analysis/evidence/r03-comment-fixes.tsv. All corrections of the round 2 redirect are applied.
- Bank 7 read in full by the second worker. Banks 1 to 6 corrected by the first worker, whose range notes are lost; a random check of 30 further regions there found no error.
- verify: byte identical. read: refreshed. audit: ok, 1,676 regions, 1,160 units (analysis/r03-commentary-audit.json).
- No new structural lead. Accuracy not measured yet: a fresh independent sample should follow. Handoff: analysis/handoffs/r03-commentary.md.

## Coordinator state
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown), unchanged.
- Round 3 commentary ACCEPTED (check 0 errors, verify and audit ok).
- Round 3, phase: redirect STARTED. Coordinator drew a fresh random sample: analysis/evidence/r03-accuracy-sample.json (100 code regions >=20 bytes outside the r02 sample, 30 shorter, 40 data).

## Round 3, redirect (attempt r03-a1): finished
- ROM classification unchanged: 100.00%. No map proposal.
- Accuracy sample, 170 of 170 regions judged: 4 errors (1 wrong fact, 1 misleading name, 2 unclear). Code of 20 bytes or more: 3.0% (95% interval 1.0 to 8.5%), wrong facts 1.0% (0.2 to 5.4%); round 2 had 10.0% and 5.0%. Shorter code 0 of 30, data 1 of 40.
- Scenes $27, $28, $34, $35 and $4B have no entry through any known path (L-025, new). The unread table parts of L-024 are identified and stay Data. L-016 re-derived, still rejected.
- Level select without a patch confirmed on the toolkit emulator; added to scenarios.json and gameplay.md.
- Rejection review: all five rejections sound; the search for L-004 was widened to nearby indexed reads.
- Recommended: apply five small corrections and two uncertainty entries, then the final audit.
- Handoff: analysis/handoffs/r03-redirect.md.

## Coordinator state
- Round 3 redirect ACCEPTED, rejection review checked (L-016 bytes and L-004 start pointers re-read from the ROM; sound). No map proposals, no ready lead, so no further disassembly pass.
- Round 4, phase: final commentary acceptance STARTED: apply F01-F04, G01 and two uncertainty entries from analysis/handoffs/r03-redirect.md, scan names and comments, rebuild, verify, read, audit. Then coordinator writes archive-options.json.

## Round 4, final commentary acceptance: finished
- ROM classification unchanged: 100.00%. Map and baseline identical to pass-002.
- F01 to F04, G01 and the two uncertainty entries applied. Scans for stale names, address-like names, symbols with changing use and thin comments led to 13 more corrections. Log: analysis/evidence/r04-comment-fixes.tsv (18 rows).
- verify: byte identical. read: refreshed. audit: ok, 1,676 regions, 1,160 units, editorial audit reviewed (analysis/r04-commentary-audit.json).
- Accuracy as measured on the round 3 build: 3 of 100 larger code regions with an error (95% interval 1.0 to 8.5%). The round 4 corrections were not sampled again.
- Handoff: analysis/handoffs/r04-commentary.md.

## Coordinator state: terminal handoff
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Final checkpoint pass-002; maps/current.json, maps/pass-002.json and commentary/baseline.json are identical.
- Final commentary acceptance (round 4) ACCEPTED. Coordinator reran the audit: ok, byte identical, 1,676 regions and 1,160 units reviewed. archive.py's editorial check reports complete; map and store validate; the editorial recipe builds. The archive itself was not run.
- Outcome: whole-ROM complete. Every byte classified, commentary reviewed, source rebuilds byte identical.
- Limits: 3 of 100 sampled larger code regions had a comment error (95% interval 1.0 to 8.5%), so some errors remain in unsampled regions. Open meanings: commentary/uncertainties.md. L-001 to L-003 stay open for meaning or reachability only. No full play-through without patches.
- archive-options.json written; every Markdown file in analysis/ and commentary/ is accounted for.

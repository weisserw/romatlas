# Disassembly progress

Baseline and pass-001 are complete. See the entries below.


## Coordinator log

- Round 1, phase 1 (disassembly): started. Input checkpoint: none (baseline not yet run). Handoff target: analysis/handoff-r1-disassembly.md

## Round 1, pass-001 (disassembly)

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The percentage is rounded; one byte (file 0x1C2E5) is still unknown, so classification is not complete.

- Checkpoint: maps/pass-001-final.json (same bytes as maps/current.json, SHA-256 8d3b3d53...199ba), byte_identical true (analysis/pass-001-final-verification.json).
- maps/pass-001.json is the earlier checkpoint of this pass, also byte identical. The final one only refines evidence wording, confidence and 12 text regions. Resume from the final one.
- Totals: code 25024, data 69744, text 420, padding 35899, CHR image 131072, unknown 1.
- Static walk: 12132 instructions, no overlaps, no illegal opcode reached. Observed fetches: 6262 instruction addresses, all on static instruction starts. The rest of the code is static evidence only.
- Gameplay: natural play reached GAME OVER; later phases and all report endings needed RAM patches (analysis/scenarios.json).
- Next: LEAD-01 and LEAD-02 (analysis/leads.json).
- Toolkit: one confirmed bug, one suspected bug, one missing feature, none blocking (analysis/toolkit-issues.md).

### Coordinator: round 1, phase 1 accepted; phase 2 (commentary) started

Coordinator independently recomputed the counts and gap (only 0x1C2E5) and confirmed all padding is uniform $FF. Input checkpoint for commentary: maps/pass-001-final.json = maps/current.json. Handoff target: analysis/handoff-r1-commentary.md

## Round 1, commentary

- Finished for the current map: 1917 of 1917 region records and 838 units reviewed. Final editorial audit still pending.
- Commented source rebuilds byte-identically (commentary/verification.json). Naming check clean. Map, state and ROM unchanged.
- INV-03 and INV-05 are explained, and several map labels or boundaries should be corrected: see analysis/handoff-r1-commentary.md.
- File 0x1C2E5 is still unknown.

### Coordinator: round 1, phase 2 accepted; phase 3 (redirect) started

Coordinator re-ran commentary verify (byte identical, game.asm SHA-256 5e60cc70...) and sampled source. ROM classification unchanged: 100.00% (262159 / 262160; 1 unknown). Attempt directory: analysis/redirect/r1-a1/. Handoff target: analysis/handoff-r1-redirect.md

## Round 1, redirect (attempt r1-a1)

- Input checkpoint: maps/current.json = maps/pass-001-final.json, SHA-256 8d3b3d53...199ba. Map, state, source, ROM and toolkit unchanged.
- Classification: still 262159 of 262160 bytes. File 0x1C2E5 reviewed and left unknown (analysis/redirect/r1-a1/unknown-byte-review.md).
- Ready: LEAD-06 (223 replacement regions, no byte gain) and LEAD-07 (evidence wording). Closed: LEAD-01 to LEAD-05.
- Gameplay: Training, Target and Jupiter completed with button input only, the last two with the TOTAL VICTORY report.
- Corrected during the pass: the first Target and Jupiter input lists did not replay, because the search script reused snapshot slots. Both were searched again with a replay check after each stage. The first Training list was not affected.
- Toolkit: no new issues found.
- Next: disassembly applies LEAD-06 and LEAD-07, then commentary refreshes the affected regions. Handoff: analysis/handoff-r1-redirect.md.

### Coordinator: round 1, phase 3 accepted; round 2, phase 1 (disassembly) started

Coordinator inspected unknown-byte-review.md against the primary bytes and source: sound, byte 0x1C2E5 stays unknown (reuse this review unless new evidence appears). Leads consumed next: LEAD-06 (map corrections, no byte gain), LEAD-07 (evidence wording). Input checkpoint: maps/pass-001-final.json. Handoff target: analysis/handoff-r2-disassembly.md

## Round 2, disassembly (pass-002)

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The percentage is rounded; file 0x1C2E5 is still unknown, so classification is not complete.

- Checkpoint: maps/pass-002.json = maps/current.json = analysis/state.json, SHA-256 85acbef2...917ec, byte_identical true (analysis/pass-002-verification.json). maps/pass-001-final.json is unchanged.
- LEAD-06 applied: all 223 proposals accepted. LEAD-07 applied, with the callerless total corrected to 568 bytes plus 309 reached only through them.
- Also corrected: 10 pointer-list labels, 7 record tables cut between fields, 8 other labels or descriptions (investigation.md INV-10 to INV-12).
- Regions: 1916 to 2100, plus the unknown byte. Kinds and byte counts are unchanged.

| Bank | Code | Data | Text | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 |
| 0 | 1681 | 12608 | 0 | 2095 | 0 | 0 |
| 1 | 0 | 14520 | 0 | 1864 | 0 | 0 |
| 2 | 1366 | 4289 | 420 | 10309 | 0 | 0 |
| 3 | 0 | 12233 | 0 | 4151 | 0 | 0 |
| 4 | 3120 | 7504 | 0 | 5760 | 0 | 0 |
| 5 | 4195 | 6799 | 0 | 5390 | 0 | 0 |
| 6 | 4288 | 9227 | 0 | 2869 | 0 | 0 |
| 7 | 10374 | 2548 | 0 | 3461 | 0 | 1 |
| CHR | 0 | 0 | 0 | 0 | 131072 | 0 |

- No gameplay was run. No new toolkit issues found (analysis/toolkit-issues.md lists the three earlier ones).
- Next: commentary carries names and comments over. Handoff: analysis/handoff-r2-disassembly.md.

### Coordinator: round 2, phase 1 accepted; phase 2 (commentary) started

Coordinator recomputed pass-002: no byte changed kind, single unknown byte 0x1C2E5. Input checkpoint: maps/pass-002.json. Previous commentary is to be preserved under analysis/round-1/. Handoff target: analysis/handoff-r2-commentary.md

## Round 2, commentary

- Prepared again from maps/pass-002.json; round 1 commentary and tables are preserved in analysis/round-1/.
- Regions reviewed: 2101 of 2101 (1894 carried by range, 207 new ranges reviewed again). Code units: 640 of 640.
- 129 notes added in 51 long routines. Several round 1 comments corrected, including two operands named after the wrong bank.
- Fresh rebuild byte identical; naming check clean; reading copy refreshed. Final audit still pending. Maps and state unchanged.
- Handoff: analysis/handoff-r2-commentary.md (three structural questions with tests).

### Coordinator: round 2, phase 2 accepted; phase 3 (redirect) started

Coordinator re-ran commentary verify (byte identical) and sampled source. Attempt directory: analysis/redirect/r2-a1/. Main question: effective $8000 bank context of the 283 bank 7 code views. Handoff target: analysis/handoff-r2-redirect.md

## Round 2, redirect (attempt r2-a1)

- Input checkpoint: maps/pass-002.json, SHA-256 85acbef2...917ec. Map, state, source, ROM and toolkit unchanged. Classification still 262159 of 262160 bytes.
- Ready: LEAD-08, bank context for the 283 bank 7 code regions (209 views change, no byte gain). Static flow agrees with traces at 3,520 instructions; the changed map rebuilds byte identical in scratch.
- Closed: LEAD-09 (a fourth searchlight can get the sniper shot at unseen, not at Lieutenant) and LEAD-10 (no tile lost at 7:$DD24; the leftover is in $63).
- File 0x1C2E5: not reopened, the r1-a1 review stands.
- Gameplay: Ultimatum at Commander rank completed with buttons only and replayed from power-on (SC-25).
- Next: disassembly applies LEAD-08. Nothing else is ready. Handoff: analysis/handoff-r2-redirect.md.

### Coordinator: round 2, phase 3 accepted; round 3, phase 1 (disassembly) started

Lead consumed next: LEAD-08 (effective bank contexts of bank 7 views; no byte gain). Rejection review for 0x1C2E5 reused on unchanged premises. Input checkpoint: maps/pass-002.json. Handoff target: analysis/handoff-r3-disassembly.md

## Round 3, disassembly (pass-003)

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The percentage is rounded; file 0x1C2E5 is still unknown, so classification is not complete.

- Checkpoint: maps/pass-003.json = maps/current.json = analysis/state.json, SHA-256 e470f321...3a65a, byte_identical true (analysis/pass-003-verification.json). maps/pass-002.json is unchanged.
- LEAD-08 applied: views of 209 bank 7 code regions changed, evidence of 284 regions rewritten. Labels, kinds, boundaries and confidence are unchanged, and generated/pass-003/game.asm equals the pass-002 file.
- Reviewed with a second analyzer, analysis/r3/bankcheck.py. It gives the same bank set for every region both cover and no conflict with 3,453 traced instructions.
- Amended: 7:$E600 gets bank 6 instead of unspecified; bank wording corrected in 17 other regions; largest room view is 58, not 59.
- Per-bank counts are the same as in the pass-002 table above.
- No gameplay was run. No new toolkit issues found (analysis/toolkit-issues.md lists the three earlier ones).
- No ready lead remains. Next: commentary carry-over. Handoff: analysis/handoff-r3-disassembly.md.

### Coordinator: round 3, phase 1 accepted; phase 2 (commentary) started

Input checkpoint: maps/pass-003.json. Previous commentary to be preserved under analysis/round-2/. Handoff target: analysis/handoff-r3-commentary.md

## Round 3, commentary (maps/pass-003.json)

- Prepared again from the new map; round 2 commentary and tables are preserved in analysis/round-2/. Regions 2101 of 2101, code units 640 of 640, nothing dropped.
- All code reread once in order (12,132 instructions). 55 headers, 8 notes, 1 branch label and 61 operands changed, including ten wrong comments and five places with RAM names from another screen.
- Bank rules, never-reached code, the fourth searchlight and 7:$DD24 are now explained in the source.
- Two behaviors found while reading were confirmed with RAM-patched runs: doubled window silhouettes, and enemies that stand still after a rescuer is lost.
- The .snap files in scratch/ were deleted by mistake and made again from the route scripts and saved inputs (see the handoff).
- Fresh rebuild byte identical; naming check clean; reading copy refreshed. Final audit still pending. Maps and state unchanged. No structural question.
- Handoff: analysis/handoff-r3-commentary.md.

### Coordinator: round 3, phase 2 accepted; phase 3 (redirect, closing pass) started

Coordinator re-ran commentary verify (byte identical). During phase 2 the 17 scratch/*.snap files were deleted by mistake and regenerated from routes; they are equivalent by construction, not verified identical. Attempt directory: analysis/redirect/r3-a1/. Handoff target: analysis/handoff-r3-redirect.md

## Round 3, redirect (attempt r3-a1, closing pass)

- Input checkpoint: maps/pass-003.json, SHA-256 e470f321...3a65a. Map, state, commentary, ROM and toolkit unchanged. Classification still 262159 of 262160 bytes.
- Result: terminal, incomplete. File 0x1C2E5 was reviewed again from the ROM bytes and stays unknown. No ready lead, no proposal.
- Weak classifications rechecked: no map label or evidence claims too much.
- Gameplay: Captain/Trigger reached the TOTAL VICTORY report (RAM-patched after the street), the attract loop and the pause were visited (SC-24, SC-27, SC-28).
- Snapshots: all 17 regenerated .snap files load; the six on the natural Training route equal a power-on replay. The Training input list still clears the mission.
- Mistake: a machine-wide `pkill -f 'run.py serve'` may have stopped a server of the other batch on this machine. No sign of damage was found.
- No new toolkit issues found. Next: final editorial audit. Handoff: analysis/handoff-r3-redirect.md.

### Coordinator: round 3, phase 3 accepted as terminal incomplete; final editorial acceptance started

- Rejection reviews r1-a1 and r3-a1 inspected against the ROM bytes and source: sound. 0x1C2E5 stays unknown. Residual: 1 byte. No ready leads.
- The phase 3 worker ran a machine-wide `pkill -f 'run.py serve'` at about 20:52 UTC. Coordinator check (read-only) of the other batch: it continued normally afterwards and no failure was found; an interrupted server call there cannot be fully excluded.
- Final audit handoff target: analysis/handoff-final-audit.md. The coordinator writes archive-options.json.

## Final editorial audit (maps/pass-003.json)

- All 640 code regions read once; data checked by sample and by script. 24 headers, 1 note, 7 operands and 61 RAM descriptions changed.
- Most useful find: 5:$9262 tests A instead of Y for "no rescuer"; harmless, now explained. Five statements were wrong, mostly about timing.
- Corrected stale statements in uncertainties.md, gameplay.md, investigation.md, leads.json and toolkit-issues.md.
- `audit` and `verify` pass, byte identical. Source SHA-256 4b40f154...952ad8b8. Map, state and ROM unchanged; one byte unknown.
- Handoff: analysis/handoff-final-audit.md.


## Terminal handoff (coordinator)

- Outcome: workflow finished after three rounds, terminal INCOMPLETE. ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown). Rounded; the ROM is not complete.
- Residual: file 0x1C2E5 (bank 7 CPU $C2D5, $60). Rejection reviews: analysis/redirect/r1-a1/unknown-byte-review.md and analysis/redirect/r3-a1/unknown-byte-review-r3.md, both inspected and accepted.
- Checkpoint: maps/pass-003.json = maps/current.json = analysis/state.json. Commentary: commentary/source/game.asm; editorial audit passed; verification byte identical.
- US release year 1990 rechecked: VGCollect item 5665 (NES-HZ-USA) and nesguide.com both say January 1990. VGChartz also lists 12/01/89 without a region.
- archive-options.json written. Archive, cleanup and publication not run.
- Toolkit: one confirmed bug, one suspected bug, one missing feature, none blocking (analysis/toolkit-issues.md).
- Final source SHA-256 7aea04869421d17f85824eb84c803b5ea5bd15a9f036f9a88474094217b2ace9: after the audit, quoted ROM text became hexadecimal bytes so that the archive recipe accepts it (dry run in memory: recipe and exact round trip pass). Audit and verify repeated, byte identical.

## Resumed: round 4, phase 1 (user-authorized generic data fallback) started

- Coordinator recomputed the unknown complement of maps/current.json and analysis/state.json (both SHA-256 e470f321...3a65a): exactly [[115429,1]], no overlaps. It matches the authorized residual.
- Input checkpoint: maps/pass-003.json. Output checkpoint: maps/pass-004.json. Handoff target: analysis/handoff-r4-disassembly.md.
- Scope: only this annotation. No redirect research is reopened.

## Round 4, disassembly (pass-004)

- Range: file offset 115429, length 1 (0x1C2E5, bank 7 CPU $C2D5, value $60). It was the whole unknown complement of maps/current.json and analysis/state.json before the edit.
- Prior ambiguity: a leftover RTS or a stray data byte, with no reference of any kind. Reviews: analysis/redirect/r1-a1/unknown-byte-review.md and analysis/redirect/r3-a1/unknown-byte-review-r3.md.
- User authorization: only for [[115429,1]], a batch exception to structural proof. The byte is now generic Data with unknown meaning.
- Provenance: Manual, confidence 0.0, no label, no views (region id 2157).
- Counts: 262159 of 262160 bytes evidence-backed; 1 byte by authorized fallback; 0 bytes unknown.
- Checkpoint: maps/pass-004.json = maps/current.json = analysis/state.json, SHA-256 46b00dd458d477900cb70f7768408eb593d7ec2e0c42daaf6cc14292db77bf55. Rebuild byte identical. The only changes from pass-003 are the added region and next_id (2157 to 2158).
- No gameplay, discovery or redirect research. Handoff: analysis/handoff-r4-disassembly.md.

### Coordinator: round 4, phase 1 accepted; phase 2 (commentary) started

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). 262159 bytes are evidence-backed; 1 byte is classified only by the user-authorized fallback. Coordinator confirmed that pass-004 differs from pass-003 by that one region. Input checkpoint: maps/pass-004.json. Previous commentary is to be preserved under analysis/round-3/. Handoff target: analysis/handoff-r4-commentary.md (includes the final editorial audit).

## Round 4, commentary and final audit (pass-004)

- Round 3 commentary and its tools preserved in analysis/round-3/ and checked by hash; fresh baseline prepared from maps/pass-004.json.
- Only the byte at file 0x1C2E5 changed in the source: 5 lines removed, 7 added. Its header says that the meaning is unknown and that it is data by the user's decision, not by proof. All other names, comments and review records carried over.
- 2101 of 2101 regions and 640 of 640 code units reviewed. The source was not reread in full; mechanical checks over the whole file found no other gap.
- `audit` (editorial_audit true) and `verify` pass, byte identical. The archive recipe round trips exactly in memory. Source SHA-256 eb7ab567ba33ec137a38de3cc29b80f89dd9583b749cfe7c5d774f21cdb51f34.
- archive-options.json was left to the coordinator. No archive or publication. Handoff: analysis/handoff-r4-commentary.md.

### Coordinator: round 4 accepted; phase 3 (redirect) not run

- Audit and verify repeated by the coordinator: both pass, byte identical. The source differs from round 3 only at file 0x1C2E5.
- Redirect was not run: no unknown byte and no ready lead remain, and the user's authorization excludes further redirect research. The sound rejection reviews (r1-a1, r3-a1) are reused.

## Terminal handoff, round 4 (coordinator; replaces the round 3 terminal handoff)

- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Of these, 262159 are evidence-backed and 1 is classified by fallback, not proven.
- Fallback record: exact range [[115429,1]] (decimal offset, length), generic Data, Manual, meaning unknown. Before: unknown, a leftover RTS or a stray data byte. Basis: explicit user authorization for this byte only.
- Checkpoint: maps/pass-004.json = maps/current.json = analysis/state.json, rebuild byte identical (analysis/pass-004-verification.json).
- Commentary: 2101 regions and 640 code units reviewed, strict editorial audit passed, source SHA-256 eb7ab567ba33ec137a38de3cc29b80f89dd9583b749cfe7c5d774f21cdb51f34.
- archive-options.json updated: round 4 handoffs selected, round 3 commentary copies omitted, fallback record added, game object unchanged. Archive, cleanup and publication were not run.

# Disassembly progress

## Round 1 - disassembly (2026-12-28)

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

| Section | Code | Data/Text/Image | Padding | Unknown | Observed code bytes |
|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | - |
| PRG 0 | 2918 | 6579 | 6887 | 0 | 1290 |
| PRG 1 | 3095 | 6086 | 7203 | 0 | 1661 |
| PRG 2 | 2217 | 5915 | 8252 | 0 | 885 |
| PRG 3 | 3241 | 6145 | 6998 | 0 | 1954 |
| PRG 4 | 4151 | 7717 | 4516 | 0 | 3074 |
| PRG 5 | 2865 | 11664 | 1855 | 0 | 0 (duplicate of 6) |
| PRG 6 | 2865 | 11664 | 1855 | 0 | 1463 |
| PRG 7 | 7846 | 4638 | 3900 | 0 | 6577 |
| CHR 0-7 | 0 | 32768 | 0 | 0 | - |

Execution coverage (separate metric): 16904 of 29198 code bytes observed, partly in patched states.
Verification: baseline, pass-001 and pass-002 rebuild byte-identical (analysis/pass-002-verification.json). Use pass-002; pass-001 is superseded (see investigation.md).
State: analysis/state.json equals maps/current.json and maps/pass-002.json (2239 regions).
Toolkit: 3 findings, none blocking (toolkit-issues.md): two confirmed parameter mismatches, one missing feature.
Status: byte classification complete; labels, commentary and editorial review not started, so the ROM is not "complete" under workflow.md.

## Coordinator log (goal.md)

- Round 1, phase disassembly: started 2026-12-28 from initialized workspace (no baseline yet). Handoff file: analysis/handoff-disassembly-r1.md
- Round 1 disassembly accepted by coordinator: pass-002, 163856/163856 classified (independent recount: every byte covered exactly once, padding uniform, state equals current map). ROM is not declared complete: commentary and audit pending.
- Round 1, phase commentary: started from pass-002. Handoff file: analysis/handoff-commentary-r1.md

## Round 1 - commentary (2026-12-28)

Scope: all classified code and data of pass-002. Classification unchanged at 163856/163856 bytes.
Source: named and commented, rebuilds byte-identical. Reading copy refreshed.
Review: 2239 of 2239 regions reviewed. Bank 5 rests on byte identity with bank 6. The editorial audit is pending and `audit` was not run.
Open points: commentary/uncertainties.md. Handoff: analysis/handoff-commentary-r1.md.
- Round 1 commentary accepted by coordinator after source and review sampling. Audit still pending.
- Round 1, phase redirect: started from pass-002 plus commentary/source. Handoff file: analysis/handoff-redirect-r1.md, attempt directory analysis/redirect/r1/

## Round 1 - redirect (2026-12-28)

Maps, state, commentary and toolkit unchanged; no bytes proposed for reclassification with certainty.
Closed: bank 5 selection, $057F, unrequested effects, caller search (negative). New: a Match Play crash cell and a note-table over-read.
Milestones reached with RAM patches: SKY HIGH, multiball, extra ball, ball saver, kickback, full staff roll.
Leads: L4-L9 ready (evidence text and comments), L10 closed. Handoff: analysis/handoff-redirect-r1.md.
- Round 1 redirect accepted. Outcome: no classification errors, map evidence-text corrections and seven commentary corrections proposed (leads L4-L9 ready).
- Round 2, phase disassembly: started from pass-002. Handoff file: analysis/handoff-disassembly-r2.md

## Round 2 - disassembly (2026-12-28)

ROM classification: 100.00% (163853 / 163856 bytes classified; 3 bytes unknown).
The percentage is rounded from 99.998%. Classification is incomplete by 3 bytes: 5:A931, 6:A931, 7:F0BD.

| Section | Classified | Unknown |
|---|---|---|
| Header | 16 | 0 |
| PRG 0-4 (each) | 16384 | 0 |
| PRG 5 | 16383 | 1 |
| PRG 6 | 16383 | 1 |
| PRG 7 | 16383 | 1 |
| CHR 0-7 | 32768 | 0 |

Changes: 147 of 2239 regions. 3 became Unknown, 135 got a lower confidence and weak-evidence text, 9 got corrected text only. No boundary or id changed.
Verification: pass-003 rebuilds byte-identical (analysis/pass-003-verification.json). State, current map and maps/pass-003.json are equal.
Leads: L4 and L5 verified. L6-L9 passed to commentary.
Gameplay: not repeated; scenarios.json unchanged. Execution coverage unchanged.
Toolkit: no new issues; NES-1 to NES-4 stand (toolkit-issues.md).
Handoff: analysis/handoff-disassembly-r2.md.
- Round 2 disassembly accepted: pass-003, 163853/163856 classified, 3 bytes unknown (6:A931 and bank 5 copy, 7:F0BD).
- Round 2, phase commentary: started from pass-003. Handoff file: analysis/handoff-commentary-r2.md
- Previous commentary (pass-002) preserved in analysis/round-1/commentary before the round 2 baseline.
- Round 2 commentary done on pass-003: seven redirect corrections applied, 299 -> 0 labels without comment, 2072 -> 1336 plain immediates. Verification byte-identical, audit not run.
- Round 2 commentary accepted by coordinator pending final audit.
- Round 2, phase redirect: started from pass-003 plus round 2 commentary. Handoff file: analysis/handoff-redirect-r2.md, attempt directory analysis/redirect/r2/

## Round 2 - redirect (2026-12-28)

Input pass-003. Maps, state, commentary and toolkit unchanged. No byte proposed for classification: 163853 / 163856 stays.
- Unknown bytes: new tests gave no decision. Rejection review in analysis/handoff-redirect-r2.md.
- Bumper limits: confirmed at run time on all five tables. New: a push of -256, also seen in ordinary play.
- Cells with tile $F0: no route in normal play found, and strong evidence against one.
Leads: L11 and L12 added (commentary only), L5 and L6 updated. Scenario bumper-push added.
Next: a short commentary pass for L11 and L12, then the final audit. Classification: justified terminal incomplete, 3 bytes.
- Round 2 redirect accepted. Coordinator inspected the rejection review for 5:A931, 6:A931, 7:F0BD against the ROM bytes, the WipeTextLine caller and an independent raw pointer search: sound, no untested discriminating inference. Classification is at a justified terminal incomplete (3 unknown bytes).
- Final commentary pass and editorial acceptance (map unchanged, pass-003): started. Handoff file: analysis/handoff-commentary-final.md

## Final commentary and editorial acceptance (2026-12-28)

Input pass-003, unchanged. No classification change: 163853 / 163856, 3 bytes unknown.
- L11 and L12 applied and verified.
- All code of banks 0-4, 6 and 7 read again. Fixed: four swapped constant names, four labels, 18 wrong comments besides the leads. Nine comments extended. Plain immediates 1336 -> 1283.
- Commentary verify and audit pass, byte-identical, reading copy refreshed.
Handoff: analysis/handoff-commentary-final.md. Details: commentary/editorial-audit.md.
- Coordinator, after the final pass: text in the source changed from strings to byte values for the archive recipe. Review regenerated, audit passed again.

## Terminal handoff (2026-12-28)

ROM classification: 100.00% (163853 / 163856 bytes classified; 3 bytes unknown). Rounded from 99.998%: the ROM is NOT fully classified.
- Outcome: justified terminal incomplete. Unknown: 5:A931 and 6:A931 ($CA), 7:F0BD ($60). Rejection review: analysis/handoff-redirect-r2.md, inspected by the coordinator.
- Checkpoint: pass-003, byte-identical. Commentary: commentary/source, 2239 regions reviewed, audit passed.
- Execution coverage from round 1: 16904 code bytes observed, partly in patched states. Several gameplay milestones were reached only through RAM patches (scenarios.json).
- Toolkit findings: NES-1 to NES-4 in analysis/toolkit-issues.md, none blocking.
- archive-options.json is written. No archive, publication or cleanup was done.

## Round 3 - disassembly, authorized fallback (2026-12-28)

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).
3 of these bytes are fallback and not proven: 163853 bytes are classified on evidence, 3 bytes are Data by authorized fallback, 0 are unknown.

| Byte | File range [offset,length] | Value | Region id | Prior ambiguity |
|---|---|---|---|---|
| 5:A931 | [92481,1] | $CA | 1576 | copy of 6:A931, bank 5 equals bank 6 |
| 6:A931 | [108865,1] | $CA | 1866 | decodes as DEX, but no caller, pointer or reader; the one caller of A932 does not fit an entry here |
| 7:F0BD | [127181,1] | $60 | 2229 | decodes as RTS after an RTS, but no caller, branch, pointer or reader |

Authorization: the user explicitly allowed a batch exception to structural proof for these three bytes only. They are generic Data, meaning unknown, provenance Manual, confidence 0, no label. Leftover code stays the more likely reading. No new evidence was found or sought.
Before the edit, the unknown complement was recounted from state.json: exactly these three bytes, no gaps or overlaps.

| Section | Code | Data/Text/Image on evidence | Data by fallback | Padding | Unknown |
|---|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 | 0 |
| PRG 0 | 2918 | 6579 | 0 | 6887 | 0 |
| PRG 1 | 3095 | 6086 | 0 | 7203 | 0 |
| PRG 2 | 2217 | 5915 | 0 | 8252 | 0 |
| PRG 3 | 3241 | 6145 | 0 | 6998 | 0 |
| PRG 4 | 4151 | 7717 | 0 | 4516 | 0 |
| PRG 5 | 2864 | 11664 | 1 | 1855 | 0 |
| PRG 6 | 2864 | 11664 | 1 | 1855 | 0 |
| PRG 7 | 7845 | 4638 | 1 | 3900 | 0 |
| CHR 0-7 | 0 | 32768 | 0 | 0 | 0 |

Changes from pass-003: 3 of 2239 regions, only kind, provenance and evidence text.
Verification: map and store validate; pass-004 rebuilds byte-identical (analysis/pass-004-verification.json). State, current map and maps/pass-004.json are equal. The input ROM hash is unchanged.
Leads: outcome added to L5. Execution coverage unchanged. Toolkit: no new issues.
Commentary still refers to pass-003 and calls the bytes unknown; it needs a short update.
Handoff: analysis/handoff-disassembly-r3.md.

## Round 3 - commentary, reconciliation with pass-004 (2026-12-28)

Classification unchanged: 163853 bytes on evidence, 3 as data by authorized fallback (not proven), 0 unknown.
- Previous commentary (pass-003) preserved in analysis/round-2/commentary. New baseline from pass-004.
- Comments and review entries of 5:A931, 6:A931 and 7:F0BD rewritten. No other source line, summary or unit changed. The rest was not read again.
- The commentary tools now take the kind of each item from the map. analysis/regions.json is unchanged.
- Commentary verify and audit pass, byte-identical, reading copy refreshed. An archive trial without archiving matched the source.
Handoff: analysis/handoff-commentary-r3.md. It lists the additions that archive-options.json needs.
- Round 3 disassembly and commentary accepted by the coordinator after checking the map diff, the source diff and the records.
- Round 3 redirect: not run. No byte is unknown, no lead is ready, the rejection review in analysis/handoff-redirect-r2.md stands, and the user excluded further redirect research for the three bytes.

## Terminal handoff, round 3 (2026-12-28)

This replaces the terminal handoff on pass-003 above.

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).
Only 163853 of these bytes are classified on evidence. The other 3 are Data by user-authorized fallback, not proven: file ranges [92481,1], [108865,1], [127181,1] (5:A931, 6:A931, 7:F0BD). Their meaning is unknown. The ROM is therefore not claimed as fully proven.
- Checkpoint: pass-004, byte-identical (analysis/pass-004-verification.json).
- Commentary: commentary/source on pass-004, 2239 regions and 2944 units reviewed, strict audit passed (commentary/audit.json).
- Execution coverage: unchanged since round 1, 16904 code bytes observed, partly in patched states.
- Toolkit findings: NES-1 to NES-4 in analysis/toolkit-issues.md, none blocking, none new.
- archive-options.json: the round 3 handoffs are selected, the preserved round 2 commentary copies are omitted, and the fallback is recorded under `fallback`. No archive, publication or cleanup was done.

# Disassembly progress

## Coordinator status

- TERMINAL HANDOFF: workflow complete after two rounds and final editorial acceptance. See analysis/handoff-final.md.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Checkpoint pass-003, byte-identical.
- Commentary audit passed; no ready lead remains. Ready for archive with archive-options.json. Nothing was archived or published.
- Phase history: disassembly round 1 complete; checkpoint pass-002, byte-identical (pass-001 superseded: same regions, some overstated reachability evidence). Handoff: analysis/handoff-r1-disassembly.md.

## Round 1 disassembly (checkpoints pass-001, pass-002)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is structural classification only. Commentary and editorial review have not been done, so the project as a whole is not complete.

| Bank | Classified | Code | Data | Text | Padding | Image | Unknown |
|---|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 | 0 |
| PRG 00 | 8192 | 1987 | 6145 | 0 | 60 | 0 | 0 |
| PRG 01 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 02 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 03 | 8192 | 0 | 8192 | 0 | 0 | 0 | 0 |
| PRG 04 | 8192 | 2504 | 5688 | 0 | 0 | 0 | 0 |
| PRG 05 | 8192 | 5122 | 2794 | 0 | 276 | 0 | 0 |
| PRG 06 | 8192 | 2734 | 5458 | 0 | 0 | 0 | 0 |
| PRG 07 | 8192 | 1182 | 7010 | 0 | 0 | 0 | 0 |
| PRG 08 | 8192 | 217 | 7975 | 0 | 0 | 0 | 0 |
| PRG 09 | 8192 | 4471 | 3653 | 0 | 68 | 0 | 0 |
| PRG 10 | 8192 | 7535 | 657 | 0 | 0 | 0 | 0 |
| PRG 11 | 8192 | 6643 | 1549 | 0 | 0 | 0 | 0 |
| PRG 12 | 8192 | 5363 | 2829 | 0 | 0 | 0 | 0 |
| PRG 13 | 8192 | 3532 | 4279 | 0 | 381 | 0 | 0 |
| PRG 14 | 8192 | 2766 | 5018 | 408 | 0 | 0 | 0 |
| PRG 15 | 8192 | 6773 | 823 | 16 | 580 | 0 | 0 |
| CHR | 131072 | 0 | 0 | 0 | 0 | 131072 | 0 |

CHR is 16 banks of 8192 bytes, all Image; none unknown.

- Map: 3217 regions, 2090 code regions, 1008 with every instruction observed executing.
- Execution coverage (separate metric): 13,223 of 23,989 classified instructions, 27,675 of 50,829 code bytes. Most scenarios used patched RAM.
- Every observed instruction address was inside the static code set. Static traversal from the CPU vectors, IRQ table and far-call/inline tables reaches 49,392 code bytes.
- 1,437 code bytes have no located caller: 71 whole regions (1,399 bytes), entry prefixes of 7 regions (19 bytes) and two bank 4 header-table targets (19 bytes). 79 code regions carry confidence 0.9.
- Checkpoint: maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json; ok=true, byte_identical=true. A separate `romatlas verify` run was also ok.
- Leads: none consumed (file was empty). Produced R1-L01 to R1-L05 in analysis/leads.json.
- Gameplay checklist: analysis/scenarios.json. Evidence: analysis/evidence-r1/.
- Toolkit findings: one confirmed bug and two missing features, no blockers. See analysis/toolkit-issues.md.

## Round 1 commentary (baseline pass-002, map unchanged)

- 952 global code routines, 1,132 data blocks and 316 RAM variables named and explained; no mechanical label or numeric memory operand remains.
- commentary/review.json: 3,217 of 3,217 regions reviewed, 2,256 units; editorial audit pending.
- Interior notes added to long routines after the coordinator check: 286 notes over 133 of 161 stretches; 28 need none (commentary/progress.md).
- Last `commentary.py verify`: ok=true, byte_identical=true. Reading copy refreshed afterwards.
- Source is rendered from commentary/notes; see commentary/progress.md before editing.
- Two unreferenced code fragments are classified as data (09:ABE4, 0A:916A). Recorded in commentary/uncertainties.md; the map was not changed.
- The archive audit has not been run.

## Round 1 redirect (attempt r1-a, baseline pass-002, map unchanged)

- Phase complete. Handoff: analysis/handoff-r1-redirect.md. Research: analysis/redirect/r1-a/.
- Leads: R1-L01, L03, L04, L05 verified; R1-L02 rejected; R1-L06 (24 bytes data to code) and R1-L07 (commentary corrections) added, both ready.
- Scenarios S21-S23 are now visited; S24-S30 added as visited, S31 deferred.
- Toolkit: TK-004 added, TK-003 extended. No blockers.

## Round 2 disassembly (checkpoint pass-003, input pass-002)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification only. Commentary for the changed regions and the editorial audit are still open, so the project is not complete.

- Lead R1-L06 verified: all three proposals accepted. Reasons are in analysis/investigation.md.
- Map: 3222 regions (was 3217), 2092 code regions (was 2090). Three regions shortened, five added, none removed.
- 24 bytes moved from data to code. Changed banks, as classified / code / data / padding; no bank has unknown bytes:
  - PRG 09: 8192 / 4490 / 3634 / 68 (was 4471 code, 3653 data)
  - PRG 10: 8192 / 7540 / 652 / 0 (was 7535 code, 657 data)
  - PRG 02: 8192 / 0 / 8192 / 0, unchanged; only the region boundaries changed. All other banks are as in round 1.
- Code without a located caller: 1,461 bytes (was 1,437); 81 code regions carry confidence 0.9 (was 79).
- Execution coverage: 13,223 of 24,000 classified instructions, 27,675 of 50,853 code bytes. No gameplay was run; only the totals grew.
- Checkpoint: maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json; ok=true, byte_identical=true. A separate `romatlas verify` was also ok.
- A first checkpoint with this name was built from the unchanged map, because the edit script stopped at an unsupported call before saving.
  It was moved to generated/scratch/pass-003-stale and is not evidence for anything.
- Toolkit: TK-005 added. No blockers.

## Round 2 commentary (baseline pass-003, map unchanged)

- Phase complete. Handoff: analysis/handoff-r2-commentary.md. Round 1 tree: analysis/round-1/commentary.
- R1-L07 verified and applied; no item rejected.
- Second reading finished: 10,224 instructions in round 1 and 13,776 in round 2, together all 24,000. Corrections per bank: commentary/progress.md.
- commentary/review.json: 3,222 of 3,222 regions reviewed, 2,258 units; editorial audit pending.
- Last `commentary.py verify`: ok=true, byte_identical=true. Reading copy refreshed afterwards.
- The archive audit has not been run.

## Round 2 redirect (attempt r2-a, baseline pass-003, map unchanged)

- Phase complete. Handoff: analysis/handoff-r2-redirect.md. Research: analysis/redirect/r2-a/.
- Leads: R2-L01, L02, L03 verified; R2-L04 (commentary corrections) ready. Nothing is left for disassembly.
- Scenarios S32-S36 added as visited. Toolkit: TK-006 added. No blockers.
- Next: apply R2-L04, then the editorial audit. The archive audit has not been run.

## Final commentary and editorial audit (baseline pass-003, map unchanged)

- Phase complete. Handoff: analysis/handoff-final-commentary.md. Audit record: commentary/editorial-audit.md.
- R2-L04 verified and applied. Third reading of 10,224 instructions done; 28 errors fixed in all.
- `commentary.py verify`, `read` and `audit`: ok, byte-identical. 3,222 regions and 2,258 units reviewed; editorial audit reviewed.
- Left open: uncertainties in commentary/uncertainties.md. No suspected classification error, no blockers.

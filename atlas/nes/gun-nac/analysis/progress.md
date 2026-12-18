# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Coordinator log
- Round 1 / phase 1 (disassembly) started 2026-12-16. Input checkpoint: none (fresh workspace).

## Disassembly pass 1 (round 1)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json); byte_identical true.
- State: analysis/state.json, 2181 regions written one by one with map.annotate; maps/current.json is the matching export. map.validate ok.
- Regions: 675 Code (53,998 bytes; 233 regions Observed, 442 Static), 1339 Data, 128 Image, 24 Text, 15 Padding.
- Execution is a separate metric: 13,290 of 23,550 mapped instructions were seen in sampled traces. No executed
  instruction fell outside mapped code, and none had a CPU address or bank different from the static map.
- The "nothing has run" line at the top of this file is the original template text and is superseded.

| Bank | Code | Data | Text | Image | Padding | Unknown | Instructions executed (sampled) |
|---|---|---|---|---|---|---|---|
| CHR | 0 | 0 | 0 | 131072 | 0 | 0 | - |
| PRG00 | 6029 | 1123 | 1040 | 0 | 0 | 0 | 1740 / 2901 |
| PRG01 | 939 | 4156 | 2580 | 0 | 517 | 0 | 263 / 432 |
| PRG02 | 4011 | 3741 | 0 | 0 | 440 | 0 | 1196 / 1713 |
| PRG03 | 6652 | 604 | 0 | 0 | 936 | 0 | 1738 / 2802 |
| PRG04 | 6960 | 897 | 0 | 0 | 335 | 0 | 864 / 2764 |
| PRG05 | 6962 | 1209 | 0 | 0 | 21 | 0 | 1497 / 2857 |
| PRG06 | 5981 | 1750 | 0 | 0 | 461 | 0 | 1036 / 2416 |
| PRG07 | 3820 | 674 | 0 | 0 | 3698 | 0 | 469 / 1591 |
| PRG08 | 0 | 8142 | 0 | 0 | 50 | 0 | 0 / 0 |
| PRG09 | 0 | 7908 | 0 | 0 | 284 | 0 | 0 / 0 |
| PRG10 | 0 | 7145 | 0 | 0 | 1047 | 0 | 0 / 0 |
| PRG11 | 2530 | 5379 | 0 | 0 | 283 | 0 | 884 / 1165 |
| PRG12 | 0 | 7057 | 0 | 0 | 1135 | 0 | 0 / 0 |
| PRG13 | 1 | 5956 | 0 | 0 | 2235 | 0 | 0 / 1 |
| PRG14 | 5503 | 2017 | 0 | 0 | 672 | 0 | 2154 / 2662 |
| PRG15 | 4610 | 2309 | 282 | 0 | 991 | 0 | 1449 / 2246 |
| header | 0 | 16 | 0 | 0 | 0 | 0 | - |

Evidence: static tracing from the three vectors with bank contexts; far calls with inline operands; all indirect jumps
resolved through their tables; stage streams parsed with the grammar of the stage engine; gameplay stages 1-8 and ending.
Details: investigation.md, scenarios.json, handoff-disassembly-r1.md. Toolkit findings: toolkit-issues.md (TK-001, TK-002).
Status: the pass reached its stopping point; no unknown ranges remain. Naming of object types is open (leads.json).

- Round 1 / phase 1 accepted by coordinator (independent region sum 262160/262160, no overlap, ROM hash unchanged, pass-001 byte-identical). Output: pass-001; leads produced L-001..L-005.
- Round 1 / phase 2 (commentary) started. Input checkpoint: pass-001. Handoff in: analysis/handoff-disassembly-r1.md.

- Coordinator reviewed commentary r1 by sampling (good prose and names) and did NOT yet accept it: 99 runs of >=60 instructions without interior comment (8,303 instructions), raw split-pointer immediates (DrawConfigValues, TitleLogoColorAnim, Reset, GroundTurretActive, DrawSporeBedRows...), unnamed flag masks. Same phase resumed.

- Round 1 / phase 2 (commentary) accepted after resume: long uncommented runs 99 -> 0, pointer immediates and flag constants named, byte-identical verify repeated by coordinator. Handoff: analysis/handoff-commentary-r1.md.
- Round 1 / phase 3 (redirect) started. Input: pass-001 map, current commentary.

- Round 1 / phase 3 (redirect) finished by the worker. Output: handoff-redirect-r1.md, leads L-006 and L-007 ready, L-001 to L-004 verified,
  L-005 blocked. Map, state and source unchanged; proposed classification gain 0 bytes. Awaiting coordinator review.
- toolkit-issues.md: no new finding.

- Round 1 / phase 3 (redirect) complete. Leads produced: L-006 (map edits), L-007 (comments/names); L-001..L-004 verified, L-005 blocked. Handoff: analysis/handoff-redirect-r1.md.
- Round 2 / phase 1 (disassembly) started to apply L-006. Input: pass-001 + analysis/redirect/r1/proposal-edits.json.

## Disassembly pass 2 (round 2)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json); map.validate ok, byte_identical true.
- State: analysis/state.json equals maps/current.json and maps/pass-002.json. The previous state is kept as analysis/pass-001-state.json.
- Work: L-006 reviewed and applied. Of 451 proposed edits, 443 were accepted with extent and bank view as proposed, 7 fixed, 1 rejected.
- Regions: 2181 -> 2130 (Code 675 -> 683, Data 1339 -> 1280, Image 128, Text 24, Padding 15). Observed regions 233 -> 238.
- Every byte keeps its kind, so the per-bank table of pass 1 is still valid: 0 unknown in every bank, the header and CHR.
- No Observed byte was lost; 59 bytes became Observed because the new, smaller regions were fully executed in the recorded runs.
- No emulator run was made; gameplay stages 1-8 and the ending were already visited (scenarios.json).
- toolkit-issues.md: no new finding; TK-001 and TK-002 stand.
- Handoff: handoff-disassembly-r2.md. Open lead: L-007 (commentary).

- Round 2 / phase 1 accepted: L-006 verified (443 accepted, 7 fixed, 1 rejected). Output pass-002, ROM classification 100.00%. Handoff: analysis/handoff-disassembly-r2.md.
- Round 2 / phase 2 (commentary) started: carry work to pass-002, apply L-007.

- Round 2 / phase 2 (commentary) accepted: carried to pass-002, L-007 verified, byte-identical. Handoff: analysis/handoff-commentary-r2.md.
- Round 2 / phase 3 (redirect) started: bounded questions from that handoff and the terminal rejection review.

- Round 2 / phase 3 (redirect) finished by the worker. Input pass-002; map, state, ROM and source unchanged; proposed bytes 0, map changes none.
  Output: handoff-redirect-r2.md, lead L-008 ready (69 corrections plus a check of unread routines), L-001 and L-007 extended. Awaiting coordinator review.
- toolkit-issues.md: no new finding.

- Round 2 / phase 3 (redirect) complete: no map change, unknown 0; L-008 (69 comment/name corrections) ready. Fresh-eyes sample found about one wrong statement per four routines, so commentary accuracy is NOT accepted. Coordinator inspected the rejection review: sound, no remaining question can change a byte's classification. Handoff: analysis/handoff-redirect-r2.md.
- Final acceptance commentary (on pass-002) started: apply L-008 and fact-check EVERY routine comment against its instructions, in three sequential parts: A = banks 3,4,5; B = banks 6,7,2,B; C = banks 0,1,E,F, introduction, data banks, then final audit. Records: analysis/factcheck/part-{a,b,c}.md.

- Final acceptance commentary finished by the worker (parts A, B, C): L-008 verified, editorial audit reviewed, `commentary.py audit` passed, byte-identical; map and state unchanged. Records: analysis/handoff-commentary-final.md, commentary/editorial-audit.md, analysis/current-audit.json. Awaiting coordinator review.

## Terminal handoff (round 2 + final acceptance)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Whole-ROM structural classification complete on checkpoint pass-002 (byte-identical). Final commentary audit passed (2130 regions, 860 units) and was
  re-verified by the coordinator: editorial status complete, map and state valid, reading copy equal to the source, ROM hash unchanged.
- Terminal redirect review: analysis/handoff-redirect-r2.md section 5. No remaining question can change a byte's classification; no ready leads remain.
- Execution coverage is separate and sampled (13,290 of 23,550 instructions in pass 1). Stages 1-8 and the ending were reached with RAM patches. No full compatibility claim.
- archive-options.json written. Archive, cleanup and publication were not run. Toolkit findings: TK-001 (bug), TK-002 (missing feature), not blocking.

- Archive repair (2026-12-17): quoted text rows respelled as hexadecimal bytes, audit and test archive passed. See commentary/archive-repair.md.

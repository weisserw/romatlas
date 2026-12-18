# Disassembly progress

## Coordinator ledger
| Round | Phase | Input checkpoint | Output checkpoint | Status |
|---|---|---|---|---|
| 1 | disassembly | none (fresh workspace) | pass-001 (byte identical) | done: 100.00% (262160/262160, 0 unknown); analysis/round-1/disassembly-handoff.md |
| 1 | commentary | pass-001 | pass-001 source, 1688 regions / 2461 units | done; analysis/round-1/commentary-handoff.md |
| 1 | redirect | pass-001 + commentary | pass-001 unchanged | done: ready lead R1-L1 and 12 commentary corrections; analysis/round-1/redirect-handoff.md |
| 2 | disassembly | pass-001, lead R1-L1 | pass-002 (byte identical) | done: 100.00% (262160/262160, 0 unknown); R1-L1 verified; analysis/round-2/disassembly-handoff.md |
| 2 | commentary | pass-002 + corrections | pass-002 source, 1690 regions / 2462 units | done in two workers: corrections, then full proofread of all live banks; analysis/round-2/commentary-handoff.md |
| 2 | redirect | pass-002 + commentary | pass-002 unchanged | done: ready lead R2-L1, 6 commentary corrections; rejection review analysis/round-2/rejection-review.md; handoff analysis/round-2/redirect-handoff.md |
| 3 | disassembly | pass-002, lead R2-L1 | pass-003 (byte identical) | done: 100.00% (262160/262160, 0 unknown); R2-L1 verified; analysis/round-3/disassembly-handoff.md |
| 3 | commentary | pass-003 + round-2 redirect corrections | pass-003 source, 1693 regions / 2465 units (verify + audit pass) | done; analysis/round-3/commentary-handoff.md |
| 3 | redirect | pass-003 + commentary | - | not run as a separate pass: no unknown bytes, no ready lead, and the round-2 rejection review still applies (its one finding, R2-L1, was applied) |

Coordinator state: TERMINAL, whole-ROM complete. See "Terminal handoff" at the end.

Baseline and classification had not run when round 1 began.

## Round 1 disassembly pass (2026-12-16)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Classified | Unknown |
|---|---|---|---|---|
| header | 0 | 16 | 16 | 0 |
| PRG0 | 2206 | 14178 | 16384 | 0 |
| PRG1 | 13478 | 2906 | 16384 | 0 |
| PRG2 | 10211 | 6173 | 16384 | 0 |
| PRG3 | 8396 | 7988 | 16384 | 0 |
| PRG4 | 10339 | 6045 | 16384 | 0 |
| PRG5 | 1692 | 14692 | 16384 | 0 |
| PRG6 | 1707 | 14677 | 16384 | 0 |
| PRG7 | 11468 | 4916 | 16384 | 0 |
| CHR | 0 | 131072 (Image) | 131072 | 0 |

PRG total: 59497 code (5093 of them stale duplicates), 71575 non-code. Classification is structural; it is not execution coverage or commentary review.

- Checkpoint: pass-001, byte_identical true (analysis/pass-001-verification.json, maps/pass-001.json, generated/pass-001). Baseline also byte identical.
- Map validated; analysis.unknown total 0. Regions were submitted with map.load, not one map.annotate call each (TI-3).
- Execution: 9949 opcode addresses sampled (analysis/coverage.json holds the first scenario tag of each).
- Milestones: analysis/scenarios.json. Reached: boot to natural level $00, all 8 boards, all 8 duels, sample later levels, duel results, game over, passwords, ending. Not reached: a demonstrated level clear, natural planet change, natural ending.
- Leads: none incoming, none added.
- Toolkit issues: TI-1 to TI-3 in analysis/toolkit-issues.md; none blocking.
- Handoff: analysis/round-1/disassembly-handoff.md

## Round 1 commentary pass (2026-12-16)
All classified source covered: live code of banks 0-7 read and named, data described by format, 32 CHR pages described, stale tails labelled as copies. Byte identity was checked after each bank and on the final source; `commentary.py audit` passed (1688 regions, 2461 units). No misclassification found.
- Work files: commentary/notes (authored), commentary/source (generated), commentary/progress.md, commentary/uncertainties.md.
- Handoff and leads: analysis/round-1/commentary-handoff.md

## Round 1 redirect pass (2026-12-16)
Input pass-001; map and commentary unchanged, no new checkpoint. Classified 262160/262160.
- One map correction proposed: R1-L1, 5:A472-A47F (13 bytes Data to Code, 1 byte stays Data). Nothing returns to Unknown.
- Commentary corrections: 12 items, mainly the swapped Rodan/Angilas names and the headquarters cell.
- Milestones: natural level clear, replayed from power-on; planet change and ending by pad input from a patched start.
- analysis/scratch was not emptied: the cleanup command was denied. Its contents are disposable.
- Handoff: analysis/round-1/redirect-handoff.md. Evidence: analysis/redirect/r1-a.

## Round 2 disassembly pass (2026-12-16)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Classified | Unknown |
|---|---|---|---|---|
| PRG5 | 1705 (was 1692) | 14679 (was 14692) | 16384 | 0 |

All other banks keep their round 1 counts. PRG total: 59510 code (5106 of them stale duplicates), 71562 non-code.

- Lead R1-L1 verified and applied: 5:A472-A47E is Code, 5:A47F stays Data. 13 bytes changed kind.
- Evidence text extended on 8 foreign-residue regions (7:FC61 and the tails at BFC2/BFC4). 1679 of 1688 old regions are identical.
- No other Data region holds a copy of live or stale code: no match of 4 or more bytes at the same bank offset, or of 8 or more bytes at any address (analysis/round-2/stale_scan.py).
- Checkpoint: pass-002, byte_identical true (analysis/pass-002-verification.json). Map validated; unknown total 0.
- Gameplay was not repeated. Toolkit: no new issues; TI-1 to TI-3 unchanged (analysis/toolkit-issues.md).
- Handoff: analysis/round-2/disassembly-handoff.md

## Round 2 commentary pass (2026-12-16)
Input pass-002; map unchanged, no new checkpoint. Byte identical; `commentary.py audit` passed (1690 regions, 2462 units).
- Previous tree preserved in analysis/round-2/commentary-pass-001; review credit carried over by range.
- All 12 corrections of the round 1 redirect handoff applied; 1:9C60 and 4:9A27 described from the code.
- Live banks sampled for readability, not read in full again. No emulator run.
- Final audit: commentary/editorial-audit.md. Handoff: analysis/round-2/commentary-handoff.md

## Round 2 commentary proofread (2026-12-16)
Full accuracy reading of all live code in banks 0-4, 6 and 7 against the comments; bank 5 and the stale tails briefly. Map unchanged, no emulator run.
- 174 note lines changed in the live banks, 9 in the RAM, constant and CHR notes. Per bank: commentary/progress.md.
- This replaces the statement above that the live banks were only sampled.
- Byte identical after each bank; final audit passed. Handoff: analysis/round-2/commentary-handoff.md

## Round 2 redirect pass (2026-12-16)
Input pass-002; map and commentary unchanged, no new checkpoint. Classified 262160/262160.
- Ready lead: R2-L1, split of 3:BB3D (2 bytes Data to Code at 3:BBFE). Nothing returns to Unknown.
- Commentary corrections: six, two of them wrong statements about the helper object.
- Milestones: the remaining 34 levels, planet exits 1, 2, 4 and 5, the ending to THE END (patched starts); the other passwords (natural).
- Rejection review: analysis/round-2/rejection-review.md. Handoff: analysis/round-2/redirect-handoff.md.

## Round 3 disassembly pass (2026-12-16)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Classified | Unknown |
|---|---|---|---|---|
| PRG3 | 8398 (was 8396) | 7986 (was 7988) | 16384 | 0 |

All other banks keep their round 2 counts. PRG total: 59512 code (5108 of them stale duplicates), 71560 non-code.

- Lead R2-L1 verified and applied: the life table 3:BB3D ends at 3:BBFC; 3:BBFE-BBFF is Code; 3:BBFD and 3:BC00-BC04 stay Data. 2 bytes changed kind.
- 1689 of 1690 old regions are identical; three regions are new.
- Checkpoint: pass-003, byte_identical true (analysis/pass-003-verification.json). Map validated; unknown total 0.
- Gameplay was not repeated. Toolkit: no new issues; TI-1 to TI-3 unchanged (analysis/toolkit-issues.md).
- Handoff: analysis/round-3/disassembly-handoff.md

## Round 3 commentary pass (2026-12-16)
Input pass-003; map unchanged, no new checkpoint. Byte identical; `commentary.py audit` passed (1693 regions, 2465 units).
- Previous tree preserved in analysis/round-3/commentary-pass-002; review credit carried over by range.
- All six corrections of the round 2 redirect handoff applied.
- Bank 5 and the chr, const, ram and hardware notes checked against the source; stale tails compared by script. Wrong RAM aliases fixed, 70 constants added.
- No emulator run. No new lead for the map.
- Final audit: commentary/editorial-audit.md. Handoff: analysis/round-3/commentary-handoff.md

## Terminal handoff (coordinator, 2026-12-16)
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Final checkpoint: pass-003. Coordinator re-ran commentary.py verify and audit (byte identical, 1693 regions and 2465 units, editorial audit reviewed), store validate and map validate. maps/current.json, maps/pass-003.json and commentary/baseline.json have the same hash. The ROM hash is unchanged.
- Leads: R1-L1 and R2-L1 verified; none ready. Rejection review: analysis/round-2/rejection-review.md.
- Judgement calls inside the 100%: foreign 65C02 residue is Data; stale bank tails are Code/Data copies without a located caller. Reopening conditions are in the rejection review.
- Limits: a whole planet and the ending were never played from power-on by pad alone; planet exits and most later levels were run from patched starts. No emulator run was made after the last commentary edits. Open meanings: commentary/uncertainties.md.
- Toolkit findings: TI-1 to TI-3 in analysis/toolkit-issues.md, none blocking.
- archive-options.json is written. No archive, cleanup or publication was run. analysis/scratch (about 59 MB, disposable) is still present.

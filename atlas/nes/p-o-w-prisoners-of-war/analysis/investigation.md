# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly

No incoming leads. [graph1.py](graph1.py) and [apply1.py](apply1.py) document the pass from initially empty state. Historical build scripts, do not rerun writes over later state. File offsets include header. Vector hypotheses via analysis.pointers resolve to C053, C000, C0CE with fixed [14,15]. Reset sets stack and MMC1, NMI saves registers and services OAM and game state, IRQ RTI. Static discovery budget 1024 returned 25 candidates. Extended via analysis.decode and explicit traversal because calls and mapper writes limit propagation. MMC1 mode $1E, C239/C23B serial PRG writes, upper pair stable. Lower handlers reside in selected 16 KiB pairs. Cross-window calls checked against immediate selectors, fetched views and fixed wrappers. No RAM PC forcing.

All 27 C0CF calls consume the saved return, so skip inline words. Each listed span resolves to state handlers with branches, RAM accesses and matching returns, ending at handler or other constants. C49A uses the parallel bank array C4A9. Indirect JMP consumers load words from file 10 (audio), 18301 (title), 1A15F (ending), 1B0AF (logo). Rejected audio entries 16 and 17 after invalid opcodes in streams. AND F0 then three shifts limits byte index to 30 and file 32/33 are separately read. Candidate code reconciled without overlapping decodes, unresolved inline targets or unofficial opcodes.

Independent entry evidence in file hex. 7A7B and 7E10 scale collision selectors by four and process bounding boxes, with matching fixed BA6B and BE00 calls. 10025 tests active slots after bank 4 selection, 11909 derives animation parity for the following indexed pointer load. 12C4A dispatches via $07B9 from C463. 14010 scans position records and 140BE dispatches room logic, called under bank 5. 860F consumes movement scripts under bank 2. 18050 copies FF-ended rows into $0300 and advances the source pair. 1C1AC selects bank 4 and writes palettes via $2006/7 then restores bank 1. 1D964 mirrors the following bank 2 wrapper, 1E791 sets coordinate scratch before common D7B0, 1ECA5 copies room commands using EDD8 pointers. Static setters at 82D2 and 196F1 lack callers but coincide with the exact adjacent $0560,X update contract and an identical sound request at 1208A respectively. No natural entry inferred.

[check1.py](check1.py) checked gap operands and long valid runs. Inspected repeated sprite tuples, tile rows, packed events, music patterns and delimited transfer strings against surrounding flow and fetches. Dense apparent opcodes in records were periodic fields or character sequences. Generic data retains uncertainty about subdivisions. Four EA at 1A19D follow the last indexed handler word before the aligned routine. No fallthrough from indirect jump, uniform spacer interpretation preferred. Header and CHR follow physical image layout. Revisit on contradictory entry or fetch evidence.

Baseline, pass-001 and pass-001b each validated and rebuilt byte-identically. Pass-001 superseded after boundary review. Y limit seven at C5F1 and BIT $25 / BPL C622 leading into the selector establish four code bytes formerly grouped with masks. [refine1.py](refine1.py) recorded correction. Final [verification](pass-001b-verification.json). No unknown intervals. See scenarios.json and progress.md for replay and next review.
| Physical range | Code | Data incl image and text | Unknown | Observed code subset |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 1615 | 6577 | 0 | 1432 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 549 | 7643 | 0 | 518 |
| PRG 3 | 1711 | 6481 | 0 | 288 |
| PRG 4 | 2428 | 5764 | 0 | 394 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 2560 | 5632 | 0 | 452 |
| PRG 9 | 2462 | 5730 | 0 | 150 |
| PRG 10 | 3424 | 4768 | 0 | 593 |
| PRG 11 | 1738 | 6454 | 0 | 326 |
| PRG 12 | 2489 | 5703 | 0 | 498 |
| PRG 13 | 1391 | 6801 | 0 | 388 |
| PRG 14 | 7750 | 442 | 0 | 3285 |
| PRG 15 | 3181 | 5011 | 0 | 548 |
| Each CHR bank 0–15 | 0 | 8192 | 0 | 0 |
| Total | 31298 | 230862 | 0 | 8872 |

All 791 regions carry structural evidence. 21 initial labels. Editorial review pending.

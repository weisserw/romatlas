# Investigation ledger

## Round 1, disassembly pass 1
Method: bank-tracked static traversal from the vectors, 34 verified jump tables and
documented extra entries (`analysis/tools/tables.py`, `flow.py`), checked against
execution and read logs from the workspace helper interpreter (`nesx.c`,
`analysis/evidence/helper-cdl-r01.pkl`) and short toolkit traces
(`analysis/evidence/toolkit-coverage-r01.json`, 6,370 distinct ROM opcode addresses in 19 scenes). `buildmap.py` turns these into the map.

### Checks
- The helper executed 17,846 distinct opcode addresses. All fall inside Code regions, and 17,843 are instruction starts in the linear decode. The other three (4:AE92, 4:B3C2, 5:A3B1) are the second entry of BIT-skip sequences, where one byte string decodes two ways.
- 17,843 of 20,356 mapped instructions were executed there; the rest are static.
- Data, text and padding regions were searched for JSR/JMP encodings that target known routines from bytes never read as data. None were found.
- No executed byte lies in a non-code region. A small set of code bytes is also read as data; these are list or index overreads by VRAM and animation walkers.

### Accepted with stated limits
- Uncalled but coherent routines: lead L-003. Disabled routines behind a lone RTS: L-001, L-002. Classified as Static code; not called dead.
- `*_table_*` regions are bounded by operand references and neighbouring code. Where the comment says "No read recorded", the extent comes from neighbours only and the record layout is not established.
- Alternating $00/$FF runs (banks 0, 1, 2 tails, 1:AEA7, 1:B18A) are labelled Padding: no reader, and each ends at a fixed entry address or bank end.
- CHR: 32 pages of 4 KiB labelled Image after viewing `analysis/captures/chr-pages.png`. 98,674 of 131,072 bytes were fetched in play. Unfetched tiles were judged by eye as tile art.
- RAM routine templates (4:9F89, 4:A16C, 5:8734, 5:8F46, 5:8FD6) are Data because the toolkit rejects uploaded execution views.

### Rejected or corrected
- Bank 1 entry $8010 was first taken for a helicopter engine; it is the pause screen.
- JSR $C170 is not the inline-pointer call; JSR $C100 is.
- Transition codes outside the valid ranges ($6A-$76, $8A-$8F) give garbage or jams; their logs were discarded.

### Open questions
See analysis/leads.json (L-001 to L-007).

## Round 1, redirect r01-a1
- Method: index-range and format walkers for tables, same-offset comparison between banks, target and operand checks for code (`analysis/redirect/r01-a1/*.py`); patched-state runs in the helper and the toolkit.
- Found: stale bank 6 bytes inside bank 2 (2:9087, 2:9133, 2:ACD8); vector words mapped as padding in banks 4 and 5; the final battle ends on a separate 167-second counter.
- Rejected: L-004, L-015, L-016. Nine of ten code-in-data candidates were table bytes.
- Retry only with new evidence: 4:B1AE, 1:930D action 3, $40 to $44 without a maze.
- Outcomes and limits: analysis/handoffs/r01-redirect.md.

## Round 2, disassembly pass 2
- Method: each proposal was checked against the reader code and the ROM bytes; list, pointer and record walks had to tile the ranges exactly. The checks are assertions in `analysis/tools/r02_apply.py`, which also rebuilds the map from maps/pass-001.json. `buildmap.py` still produces the pass-001 map, so run `r02_apply.py` after it.
- P-10 decision: 2:9133-914F is Data. The bytes decode because they are a copy of bank 6 code, but in bank 2 they have no complete start or end: the first branch lacks its compare, and the last JSR is cut by the table at $9150. No entry was found. Reopen only if an entry into this range is found.
- P-05: the pointer table ends at its lowest target, $A852. 143 pointers and 143 frames tile the rest, and one frame ($B1DC) crosses $B200.
- Search for the same error kinds: two further cases (4:9FE9, 4:9195), both applied. Scope and negative results are in analysis/handoffs/r02-disassembly.md.
- Open: L-004 and L-021, both without effect on classification.

# Investigation ledger

## Pass 1 (disassembly, round 1)

| Subject | Result | Evidence |
|---|---|---|
| Bank layout | E000 = bank 15, C000 = bank 14 (fixed); 8000/A000 switched through $E61F/$E62E | vectors, reset code, contexts observed in traces |
| Far calls | $E649 and $E699 take 4 inline bytes: bank8000, bankA000, target | return-address arithmetic; mapped as data between instructions |
| Indirect jumps | every site resolved through a bounded table (JMP tables and RTS targets) | scratch/trace.py, scratch/extra.py; no undecodable or overlapping instruction |
| Objects | 207 types: tables 2:8000 (low), 2:80CF (high), 2:819E (bank for $30-$CF); types below $30 use bank 3 | dispatcher 2:82F8; helpers CB39/CB4F/CB63 save continuation addresses |
| Stage data (banks 8-A) | 9 records of 8 bytes at 8:A000 lead to scripts, maps, overlays, spawn streams | scratch/stage.py parses all streams with no errors |
| Music and sound | driver and effects in bank B, music C/D, DPCM samples F:F700-FEFF | driver consumers, DMC register values |
| CHR | 128 banks of 1 KiB classified Image | entire CHR ROM is PPU pattern storage |
| Gap test | residual PRG gaps scored for code-likeness and reviewed; hits inside tables, streams and samples were false positives | scratch/gaps.py |

### Code with no known caller (Static, structure only)
0:869F, 2:8683, 3:A40D, 4:B6BC, B:895D, B:8E55, B:8F9B, E:C311, E:C4FD, E:C560, E:C5A9, E:C64B, E:CC92, E:D6C1, E:D847.
They decode cleanly, end in a proper exit and touch known RAM or helpers. They are not claimed dead or reachable.
Only shared or continuation instructions of two of them were seen executing (3:A464, E:D84C-D84E); their first instructions were not. 3:A464 is the saved continuation after 3:A461, which only 3:A40D leads to, so 3:A40D is probably live.
E:C7EA is an unofficial NOP encoding; the rebuild emits its exact byte (the only generator diagnostic).

### Limits
- 10,260 mapped instructions were not seen executing. Traces sampled one frame in 6 to 90, so this is an upper bound on unexecuted code.
- Generic tables are named after the consuming instruction (Tbl_bank_addr); their meaning was not studied.
- Data bounds between adjacent small tables come from neighbouring consumers, not always from an index limit.
- Object types are ObjNN, not named by enemy.
- Play used artificial state (see scenarios.json). It shows execution, not that a normal player reaches the state.
- Up+Start at the logo (0:8E43) is gated by $FFF9, which is 0 in this ROM; not tested.

## Redirect round 1 (2026-12-16 and 17)

This section supersedes the points of pass 1 named here. Details: handoff-redirect-r1.md; data in redirect/r1/.

| Subject | Result | Evidence |
|---|---|---|
| Bank contexts | 332 code regions need another view. Stage code in bank 0 runs with bank 8, 9 or 10 at $A000 | ctxscan.py reached 23385 of 23550 instructions; compared with traced contexts by obsctx.py |
| Table boundaries | one-origin tables caused most errors, among them ScoreValueTable and the hitbox pointers | databounds.py, indexscan.py, labelbounds.py |
| Callers | 3:A40D is set by F:E33B; D:B70A and B:8F9B are table targets. F:E934 and F:E93F join the list without a caller | pointer word and immediate search |
| Padding and hidden code | 15 Padding regions pure $FF; no credible code in data | blocks.py, codescan.py |
| Faults of the game | KillRankBonus read from a wrong bank (natural play); FloorTurretHealth too short and SplittingShell heading constant (artificial spawns) | exp1.log, exp5.log |
| Object names | 152 types compared with pictures | object-pictures.md |

Failed attempts kept: exp3-too-early.log, exp3-title-wait.log (timing); two earlier forms of ghost.py did not meet type $78.

## Disassembly round 2 (2026-12-17): review of L-006

This section supersedes the points of redirect round 1 named here. Details: handoff-disassembly-r2.md; data in disassembly-r2/.

| Subject | Result | Evidence |
|---|---|---|
| Data boundaries | all 107 proposed starts hold; two regions needed a further split (3:BC4E, E:DADE) | every reader with base and index: disassembly-r2/review/data-consumers.txt |
| Reset path F:E000, E033, E053, E60C | bank at entry is not defined; the proposal said bank 0 | F:E60C writes register 6 only; $A000 is not set, only its shadow $01 |
| F:F009 | bank 11 holds only up to F:F01D | F:F01B restores the bank; traces after it show banks 0 and 2 |
| F:E86B | stays 2/6; the proposal said "varies" | its only uses are 47 records, all in VRAM scripts of bank 6; the 0/1 context came from an assumption that 0:97C5 may run any script |
| 6:AABB | animation speeds, not masks | the value goes to AdvanceAnimation as speed (6:A8CC, 6:A956, 6:A9BB) |
| Bank views after the edits | no conflict with any traced context; 1290 operands into $8000-$BFFF, one unresolved | disassembly-r2/review/q11.py. The open one is 2:866D, the confirmed KillRankBonus fault, where the bank does vary |

Open: E:DADE (9 bytes) and the sprite lists at E:DABC and E:DACD have no known reader. They are data in any case.

## Redirect round 2 (2026-12-17)

This section supersedes the open points named here. Details: handoff-redirect-r2.md; data in redirect/r2/.

| Subject | Result | Evidence |
|---|---|---|
| F:F025 (NMI exit) | reads zero page at the stack pointer, mostly zero; only stirs the random seed. Whether it is a slip is not provable | nmi.log |
| E:DADE, E:DABC, E:DACD | no reader. They fit an unused Japanese stage title in CHR bank 1C | start offsets 0, 21, 4E are constants; chr1c.png |
| CHR banks 63 and 64 | selected by 2:91DD-91E7 for bomb types 3 and 0 | bomb.log |
| Spawner records | the type is the first operand (0:8735). redirect/r1/timeline.py read the fourth, so its type list is wrong | where.py, where.txt |
| Comments | about one wrong statement for every four routines sampled; kinds and boundaries not affected | corrections.json |

Open: creators of object types 59 and C8; pictures of CC, CE and CF.

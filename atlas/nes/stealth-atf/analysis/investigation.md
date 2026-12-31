# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 evidence

Inputs include the initialized empty state and leads ledger, [game research](gameplay.md), local ROM and verified raw baseline. The map annotates exact half-open physical ranges including header. [Classify script](p1/classify.py) documents offsets, evidence, identity assertions and CPU views, [graph](p1/graph.py) and [listing](p1/graph.txt) document discovery. They are historical construction recipes, not a command to replace a reviewed map.

### Control flow and banks

MMC1 pairs below are numbered by 16 KiB index. The high pair 7 supplies vectors $801A, $8000, $D1E5. Emulator start confirmed $8000 and [0,1,14,15]. Static discover_context from physical $10, $2A, $1D1F5 with those banks and budget 2000 gave 3, 107 and 1 candidates without diagnostics. A separate finite worklist used analysis.decode starting at accepted roots, gates and contract entries, tracing both branch outcomes, direct calls and jumps. Stops include RTS, RTI and indirect jumps. The $1DA85 BNE has a nonzero index from doubling a low nibble and adding $10, so inline pointers are a barrier. No overlapping instruction ownership or rejected unofficial starts in the final graph. Repeated zero-page and absolute accesses, return shapes and original symbol records corroborate the entries.

The $8004 switch routine executes five $FFFF stores. Its $8017 jump is taken from the newly selected page, not necessarily the caller. The shared preceding gate and bank-zero vector landing support structural copies without asserting a fetch in each page. MMC1 control from initmmc is $1E. CPU $C000–FFFF remains pair 7 during ordinary presentation, flight and terrain updates. Fixed code static views use low pair 0 as a representative compatible context, observed views retain every recorded slot combination. At $1D1DE A=2 enters $8004 and the renderer in pair 2. Parallel renderer copies in 2 and 5 match from relative $0000 to $0814 inclusive. Their internal five-store sequences select 2 or 5 and continue at the same CPU offsets. The $8280 neighborhood switches back with X=2 for NMI. Pair 0 X=3 selects combat initialization and X=4 returns to presentation. In pair 3, $801D jumps indirectly through $25/$26 or enters $A78A. Paired immediate stores lead to physical $E7C1, $E81F, $E98F, $E9E0, $EAD5, $EB03, $EBE9, $ED59 after the loader in pair 4 or flight return. They resume consistent screen, runway and debrief flows.

Independent static contracts include the inverted comparator and $023A,X adjustments at $32E7 joining the same radar loop as $32D0, the $3569–35B5 sprite clear, display sync and $80-byte DMA shadow setup helpers matching symbols and direct table extent, and pair 3 add_obj and initele matching flight implementations and RAM strides. The isolated $1D261 immediate-zero store resets $04F4, the exact controller-2 timer tested and changed by the adjacent joyrd branches, then falls into the common RTS. No caller asserted. The sound descriptor callback operands at $1CF31 onward and $1D696 onward agree with the $06C0/$06C4 channel dispatch mechanism, APU channel offsets and callback register updates. The separate $1DA87 pointer set is bounded by the dispatch indexing, adjacent handler start and 14 coherent command bodies. Its extension handler doubles a nibble, but no claim is made that all nibble values have valid commands.

Pairs 1 and 6 match all 16384 bytes of 7 including split code/data boundaries. Mode 2 structural high-window views [0,1,2,3] and [0,1,12,13] describe how copied absolute code is laid out. Actual entry in this mode unproven. Pair 3 $F610–1000F equals $3610–400F. The copy starts within the last sprite table, continues with complete combat routines at $F636–FB1E and ends with symbol records and vectors. No claim that adjacent menu assets satisfy the copied routines' full dependencies. Copy annotations are Static.

### Data and reachability checks

Inspected graph complements for data references, symbols, direct call and RAM-operation clusters, repeated records and bank-tail matches. This exposed previously skipped routines in the runway, projectile, sound and copied flight sections. $81B7 directory references and matching object records, lookup ramps, $FF strings, command streams and symbol fragments support data around flight code. Report data combines decimal ramps, PPU addresses, readable names, script parameters and directories. Terrain rows show related pointer arrays and extended recurring tile patterns. $CE43 uses $410-step pointers to read screens in pair 4, with a matching tail at $BA10. Blank and patterned CHR pages were checked separately. Pages 10–12 are all zero and all others have 126–256 distinct patterns per 4 KiB and strong adjacent row correlation. No specific use is inferred for every tile. Generic Data labels describe groups, not proof of a single exact internal schema or unused status. No conflicting accepted opcode fetches.

[Scenarios](scenarios.json) include 43 bounded snapshot endpoints and an unavailable milestone. Read each route from its predecessor, apply hex RAM edits to backing internal RAM before steps, send the complete port 1 buttons list at every step (empty for release). Port 2 stays idle. Frame steps used max_operations 100000000 and timeout_ms 120000. Clear trace before each segment, enable capacity-zero instruction tracing for the last indicated frames. Details intentionally dropped, zero aggregate losses or truncated accepted-context pages. A preliminary default-timeout probe was discarded and rerun with explicit budgets. Early singular input field requests were ignored and count only as idle. No register changes. The unedited route reaches the cockpit via first throttle poll A+Left, gun and missile input and pause. Artificial cases include $0519 zero and $0557 shortened for bonus, $1F=6 and $060E=1 for defeat, and mission 8 via initialized mission fields. $0393=FF takes the runway exit at $B1C3 after the landing draw, exercising success and theatre wrap. This does not establish a natural landing or victory. See [handoff](p1/handoff.md).

## Pass 001 verified result

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically with the configured binary. map.validate, map.save, map.export succeeded. [Internal map](state.json), [current export](../maps/current.json) and [checkpoint map](../maps/pass-001.json) agree. Map SHA-256 296eac882b78bf84af82feb051d3516a74eacab15789b02aa1dcc8add8fcc415. [Independent count check](p1/check.py) found 739 evidence-bearing regions, no gaps or overlaps, and matched 4711 accepted physical instruction starts to map views. Code 34341 bytes (11003 Observed, 23338 Static), non-code 227819 (108359 Data, 676 Text, 118784 Image). The 16-byte header is all classified Data. Every 4 KiB CHR page 0–31 has 4096 classified and 0 unknown. PRG counts use physical 8 KiB indices.

| PRG | Classified | Code | Data including text | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 8192 | 2391 | 5801 | 0 |
| 1 | 8192 | 6613 | 1579 | 0 |
| 2 | 8192 | 5499 | 2693 | 0 |
| 3 | 8192 | 0 | 8192 | 0 |
| 4 | 8192 | 1425 | 6767 | 0 |
| 5 | 8192 | 0 | 8192 | 0 |
| 6 | 8192 | 1528 | 6664 | 0 |
| 7 | 8192 | 4410 | 3782 | 0 |
| 8 | 8192 | 52 | 8140 | 0 |
| 9 | 8192 | 0 | 8192 | 0 |
| 10 | 8192 | 1425 | 6767 | 0 |
| 11 | 8192 | 0 | 8192 | 0 |
| 12 | 8192 | 5499 | 2693 | 0 |
| 13 | 8192 | 0 | 8192 | 0 |
| 14 | 8192 | 5499 | 2693 | 0 |
| 15 | 8192 | 0 | 8192 | 0 |

No incoming lead IDs or failed leads. Empty initial state expanded using [static and observed evidence](investigation.md), [scenarios](scenarios.json) and retained symbols. Confirmed normal menu, runway, cockpit, weapons and pause. RAM-assisted probes reached bonus, landing, game over, mission 8 and mission 9 wrap. No separate boss or victory transition found. Code copies have structural views only. No open classification ranges. Next phase is commentary and independent review of [source](../generated/pass-001/game.asm) using [handoff](p1/handoff.md). Full editorial completion remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Redirect r1

[Conflict review and results](redirect/r1/handoff.md) independently tested instruction boundaries, copied bank dependencies, static contracts, screen, music and effect limits. No new leads, no residual unknowns or altered annotations.

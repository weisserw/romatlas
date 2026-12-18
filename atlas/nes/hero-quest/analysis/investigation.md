# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 — disassembly handoff

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB | Code | Data incl. text/images | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| 0 | 6796 | 1396 | 8192 | 0 |
| 1 | 5880 | 2312 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 3154 | 5037 | 8191 | 1 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 7700 | 491 | 8191 | 1 |
| 15 | 5833 | 2359 | 8192 | 0 |
| total | 29363 | 101723 | 131086 | 2 |

All 519 annotations have evidence, 137 have labels. Separate execution sample covers 2,506 distinct ROM instruction starts and 5,379 bytes including operands (overlaps counted once). Static paths have no implied natural reachability.

[pass-001](pass-001-verification.json) validated and rebuilt byte-identically, map SHA-256 401f329fd6b67976f3440d31c936636045211a3870bf00d434f5068ead88353a. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No incoming leads. Incomplete at physical $085A2 and $1C888.

[Scenario ledger](scenarios.json) lists exact calls, branch points, budgets, gains and edited states. [Gameplay](gameplay.md) tracks identification. No lead IDs to disposition. Raw baseline verified first, never imported. Internal map and checkpoint retain iNES physical offsets. Checked API, state, traces and immutable reads. Reset $C000, NMI $C078 and IRQ $C13D use fixed banks 14/15. Static analysis.discover_context from these three PCs with [0,1,14,15], max_instructions 2000, use_observed false yielded 24 candidates, 13 references, one unresolved indirect $C080 and no budget stop. The reset write of $C138 to $00/$01 and later $C09F assignment resolve the NMI stub. Calls and indexed writes stop built-in propagation.

[graph.py](pass1/graph.py) walks local branch and call paths using [decoder](pass1/dec.py) lengths and immutable ROM, with independent candidate review and [annotation script](pass1/map1.py). Pair 0/1 holds game code at $8003, pair 4/5 holds the Y-selected audio gateway at $8000 and sprite processors $986B/$9CF1. Check mapper selectors $C938..$C968, $C60F and call sites $C597, $E57D, $E9C3, $DDAB, $D1A0. Lower-window routine bodies require their own pair, fixed routines do not imply stable lower mapping. No propagation of switchable references across unresolved banks. The $E156 absolute jump operand is zero, accepted as a conditional trap path in a longer routine, no ROM target inferred.

Dispatch and routines. Quest arrays $CD61/$CD79, $AC3D/$AC55, $AFEF/$B007 dispatch setup, exit and room changes, including explicit no-op handlers. Calls agree with RAM $06F0 onward, stack discipline and common tails. Cursor bounds and split hit box arrays drive $8B62, menu and action dispatch. Other supported vectors include $9BFA/$9C33 to common inventory mutation and reward tails, $A2EE/$A2FA to coordinated spell checks, $A8D3/$A8F7 and $AB03/$AB27 to object slot updates. Manual helper roots include paired sprite/OAM masks $C698 onward, decimal display $C518 via $C530, palette loop $C573 and parallel one-time pattern uploads $D357 onward. Unconditional loops stop before adjacent data at $CCBA (nonzero output digit) and $E40B (four-way lookup referenced at $E49D). See graph.py for every root. The only overlapping alternatives are BIT abs skipping immediate LDA, deliberately represented as BIT plus a note giving alternate entry. In particular $1C783 and $1EFE2 have fetches within skipped operands and $1DF3C is fetched where the BIT path is static. Preserve both meanings in commentary and consult the context files for execution, not region provenance totals.

Non-code checks. Indexed consumers are named in annotations. [Pattern scan](pass1/check.py) examined remaining broad gaps for coherent executable islands. Long plausible sequences are stepped coordinate runs near $5310/$5608, repeated high pointer bytes $9AD2, constant $55 islands, bit-reversal $1FC0F or repeated packed fields. $C970 expands streams to PPU, $C9E4 copies 16-byte rows by count. $CD91's three-byte header and repeated/incremented runs decode all 24 grids to 494 cells each, stopping exactly at the next object pointer in each case. The ten further split columns address lists in those intervals. $F05A selects pair 12/13 for the five-byte text window. Remaining packed blocks are generic where exact internal layout or terminal boundaries are not proven. Cross-slot instructions start at physical $200F and $1E00E. Preserve whole instructions in edits.

Redirect questions. $085A2 ($8592 pair 4/5) follows JMP $95C8 at $858F before $8593 indexed audio reads. $1C888 (fixed $C878) follows RTS $C877 before RAM clearing at $C879. Both are solitary $60 bytes. Neither is reached by ordinary fallthrough or known vectors. Little-endian $8592 matches at $1241 and $1761F, $C878 at $5D20/$5D60, outside supported matching jump domains. Check alternate computed returns, split vectors or a reproducible stub convention against other documented no-op handlers. Bare opcode plus neighbors cannot distinguish spare byte from code. Do not repeat menu play absent a connection. No terminal exhaustion claim.

## Round 1 · Commentary

[Current-source review](../commentary/progress.md) retained the two isolated possible returns. [Boundary notes and redirect checks](../commentary/uncertainties.md) distinguish these sites from the independently indexed no-op handlers. Check return construction in the appropriate PRG window and the scope of the known dispatch tables. No additional structural proposal, gameplay experiment or terminal assessment in this phase.

## Redirect 001 · pass-001

[Rejection review and complete residual ledger](redirect/r1/review.md) with [stack, vector and local comparisons](redirect/r1/result.txt). R1-AUDIO and R1-FIXED blocked. No ready proposal. Existing [progression checklist](scenarios.json) reviewed against both ending handlers. No separate credits route identified. No map changes or new runtime evidence.

## Redirect 001 continuation · title credits

[Confirmed hidden credits and both exits](redirect/r1-credits/review.md) after the editorial audit identified the title gate. This revises the prior gameplay assessment only. No changed structural premise or new lead IDs.

## Round 2 · pass-002

The [disassembly handoff](progress.md#round-2--disassembly-handoff--pass-002) records the entire two-byte complement and explicit user waiver. R1-AUDIO ($085A2) and R1-FIXED ($1C888) remain structurally ambiguous under the [round 1 review](redirect/r1/review.md). Both now carry Manual generic Data with unknown meaning, confidence 0. No new experiments. Evidence-backed coverage remains 131086 bytes. Including both exceptions, classified/unknown is 16/0 in the header and 8192/0 in each bank 0–15. [Checkpoint verification](pass-002-verification.json) passed byte-identically.

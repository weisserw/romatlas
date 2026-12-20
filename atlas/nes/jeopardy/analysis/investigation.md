# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly handoff — pass-001, incomplete

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

Internal map has 375 disjoint annotated regions, every one with structural evidence. Code 15,258 bytes, non-code 115824 including header, text and padding. No editorial review yet. Observed instruction starts 2393, of which 1188 natural and 1205 additional in assisted windows. No reachability inferred for static code.

| Physical bank | Code | Other classified | Total classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 6444 | 1742 | 8186 | 6 | 2250 |
| 1 | 4215 | 3977 | 8192 | 0 | 981 |
| 2 | 956 | 7236 | 8192 | 0 | 530 |
| 3 | 428 | 7764 | 8192 | 0 | 375 |
| 4 | 1038 | 7154 | 8192 | 0 | 435 |
| 5 | 82 | 8110 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 416 | 7776 | 8192 | 0 | 60 |
| 8 | 418 | 7774 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 88 | 8104 | 8192 | 0 | 0 |
| 12 | 1109 | 7083 | 8192 | 0 | 488 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 0 | 8192 | 8192 | 0 | 0 |
| 15 | 64 | 8128 | 8192 | 0 | 8 |

- No incoming leads. Verified raw baseline once. [Pass verification](pass-001-verification.json) records byte identity, ROM and map SHA-256 for [pass-001](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). Internal map.validate OK, saved state.json and exported ../maps/current.json. Input untouched.
- [Scenarios](scenarios.json) and [gameplay](gameplay.md) document natural setup and clue, assisted Double Jeopardy, Daily Double, Final Jeopardy and winner. [Evidence notes](d1/notes.md) cover bank contracts, discovery, inference limits and residual. No pending productive gameplay shortcut for the unresolved controller-adjacent fragment.
- Exact unknown complement [0x0FFB,0x1001) in PRG bank 0, CPU $8FEB–$8FF0. Review the setter apart from the orphan RTS. Next phase is full commentary, then redirect. no toolkit issues found ([report](toolkit-issues.md)). No blockers for commentary.

## Redirect r1 — pass-001

[Review and dispositions](redirect/r1/review.md) and [exact complement](redirect/r1/result.txt). Unchanged counts above. Bank 0 [0,1,2,3], after region 54 RTS at $8FEA and before region 55 release branch path at $8FF1. [0x0FFB,0x0FFC) $8FEB R1-RET blocked, [0x0FFC,0x1001) $8FEC–F0 R1-SET proposed Static code. No other unknowns. R1-TREE, R1-POSE and R1-TEXT correct existing Data descriptions. No changes accepted in redirect.

## Round 2 disassembly handoff — pass-002, incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

All 376 internal regions carry evidence. Code 15263, other classified 115824 including header. Execution coverage unchanged at 2393 instruction starts (1188 natural plus 1205 assisted). Reused [scenarios](scenarios.json) through the [winner](gameplay.md). No additional input, edits to RAM or forced entry. Opponent permutations supply no specific test for the gap. Page 0 maps [0,1,2,3], page 1 maps [4,5,6,7].

| Physical bank | Code | Other classified | Total classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 6449 | 1742 | 8191 | 1 | 2250 |
| 1 | 4215 | 3977 | 8192 | 0 | 981 |
| 2 | 956 | 7236 | 8192 | 0 | 530 |
| 3 | 428 | 7764 | 8192 | 0 | 375 |
| 4 | 1038 | 7154 | 8192 | 0 | 435 |
| 5 | 82 | 8110 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 416 | 7776 | 8192 | 0 | 60 |
| 8 | 418 | 7774 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 88 | 8104 | 8192 | 0 | 0 |
| 12 | 1109 | 7083 | 8192 | 0 | 488 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 0 | 8192 | 8192 | 0 | 0 |
| 15 | 64 | 8128 | 8192 | 0 | 8 |

Reproduced [r1 results](redirect/r1/result.txt) exactly and checked [linked consumers](redirect/r1/review.md) against the pass-001 reading. Additional [page-zero decode](d2/check.py) and [results](d2/result.txt) check aligned setters and direct and indexed references. [Lead history](leads.json) retained. No verified item needs retry absent contradictory evidence.

- R1-SET verified. Static Code 376 [0x0FFC,0x1001). Ten aligned page-zero setter tails include $8FE6 and $92FF with nearby state destinations. The immediate load establishes A independently, the store fills the gap between fields $74 and $76, and RTS under a normal return frame ends precisely before the release target. A stale code tail would retain this structure. No competing data pattern or overlapping direct or indexed operand. No claim of caller or field purpose.
- R1-TREE verified. Static Data 310 DecodeTrees. Checked InstallTrees stopping at +246, both RAM bases and ASL traversal from $60/$92. All 49 and 74 pairs accounted for once.
- R1-POSE verified. Static Data 137 PoseHandlers and 141 PoseSequence. Manual mask 7 and computer group bit plus two random bits constrain doubled IDs. OR $00/$10 spans 16 words with five valid pose handlers. Frame bits 4–5 index exactly four steps.
- R1-TEXT verified. Static Data 209 DecimalGlyphs and 211 CharacterTiles. Checked the 100 packed values against nibble extraction and five following row offsets against the break counter and PPU address addition. Biased lookup and digit and letter runs support the 96-byte translation between routines. No claim of every index being selected.

- R1-RET stays blocked. Sole residual [0x0FFB,0x0FFC), bank 0 $8FEB. Four branches target the flanks $8FEA and $8FF1. The preceding RTS cannot fall through and the setter needs no prefix. An independent stub and a stray byte remain plausible. Neither a repeated fill nor an anchored stub convention is established. Reconsider on evidence of a distinct entry, dispatch slot or comparable layout. No unsupported reachability inference.

[Changes](d2/update.py) loaded pass-001 state through serve, map.validate OK, saved state.json and exported [current](../maps/current.json). [Pass-002](../maps/pass-002.json) validated and [generated assembly](../generated/pass-002/game.asm) verified byte-identical with [hashes](pass-002-verification.json). Next phase is full current-source commentary including the setter and one-byte gap, then redirect. No commentary changes this pass. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly — pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The saved state, current map and pass-002 matched exactly, including the verified input size and SHA-256. The physical complement was exactly `[[4091,1]]` (offset and length in decimal), file [0x0FFB,0x0FFC), PRG bank 0, CPU $8FEB under AxROM [0,1,2,3]. Under the user's explicit batch exception to structural proof, map.annotate added only region 377 as Manual generic Data of unknown meaning, confidence 0.0. [R1-RET](redirect/r2/review.md) remains ambiguous between an independent RTS and a stray byte. The exception closes the map gap without resolving that question. No research, gameplay or new reachability claims.

Code 15,263 bytes, Data 111,534, Padding 2,725 and Text 1,566. Header 16 classified and 0 unknown. Each PRG bank 0 through 15 has 8,192 classified and 0 unknown. Previous annotations unchanged. Internal validation passed, state saved and [current map](../maps/current.json) exported. [Pass-003](../maps/pass-003.json) validated and [rebuilt byte-identically](pass-003-verification.json). Commentary can use [pass-003 source](../generated/pass-003/game.asm) and retain the uncertainty at $8FEB. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

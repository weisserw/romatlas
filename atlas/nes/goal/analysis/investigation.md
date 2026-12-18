# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (393230 / 393232 bytes classified; 2 bytes unknown).

Two unknowns remain despite the rounded percentage. Counts from the disjoint internal state cover 47519 code, 214634 data, 5 text and 131072 image bytes. All 1438 regions carry structural evidence, 193 have labels. Commentary and editorial review pending. Each row below uses 8 KiB physical banks.

| Physical bank | Code | Data incl. image/text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 6304 | 1887 | 8191 | 1 |
| PRG 01 | 3285 | 4907 | 8192 | 0 |
| PRG 02 | 6821 | 1371 | 8192 | 0 |
| PRG 03 | 1461 | 6731 | 8192 | 0 |
| PRG 04 | 2776 | 5416 | 8192 | 0 |
| PRG 05 | 38 | 8154 | 8192 | 0 |
| PRG 06 | 2498 | 5694 | 8192 | 0 |
| PRG 07 | 38 | 8154 | 8192 | 0 |
| PRG 08 | 3820 | 4372 | 8192 | 0 |
| PRG 09 | 38 | 8154 | 8192 | 0 |
| PRG 10 | 5125 | 3067 | 8192 | 0 |
| PRG 11 | 262 | 7929 | 8191 | 1 |
| PRG 12 | 833 | 7359 | 8192 | 0 |
| PRG 13 | 38 | 8154 | 8192 | 0 |
| PRG 14 | 1533 | 6659 | 8192 | 0 |
| PRG 15 | 38 | 8154 | 8192 | 0 |
| PRG 16 | 0 | 8192 | 8192 | 0 |
| PRG 17 | 38 | 8154 | 8192 | 0 |
| PRG 18 | 703 | 7489 | 8192 | 0 |
| PRG 19 | 38 | 8154 | 8192 | 0 |
| PRG 20 | 7581 | 611 | 8192 | 0 |
| PRG 21 | 1955 | 6237 | 8192 | 0 |
| PRG 22 | 2106 | 6086 | 8192 | 0 |
| PRG 23 | 38 | 8154 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 38 | 8154 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 38 | 8154 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 38 | 8154 | 8192 | 0 |
| PRG 30 | 0 | 8192 | 8192 | 0 |
| PRG 31 | 38 | 8154 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Verified [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json), including internal map validation, exported map validation and byte-identical reassembly. [Checkpoint map](../maps/pass-001.json) · [local source](../generated/pass-001/game.asm) · [bank-aware graph](r1/graph.py) · [contracts](r1/contracts.txt) · [routes and gains](scenarios.json). Map SHA-256 2ec75dbf59a9b6d4b6290da846efa7bbc7c2497c798cd96ece56c9a376da67b7. No preexisting lead IDs. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Observed coverage is a sample of 7475 distinct ROM instruction starts (14888 opcode and operand bytes) among 23488 mapped instructions. Of those starts, 6826 have natural controller evidence. The other 649 starts were sampled only on edited routes. Trace detail intentionally dropped at capacity zero, aggregate drops zero. RAM trampoline execution excluded. Context files retain slot changes. See [gameplay](gameplay.md) for source and local checks.

No redirect leads supplied. The two isolated residuals are physical 0x009AD (page 0 $899D) and 0x16187 (page 5 $E177). Neither has an observed entry or a matching raw little-endian address in PRG. At $899A a JMP skips the $20 before $899E TXA. Reading $20 as a JSR would overlap established instructions and target $488A. A lone non-instruction byte could be a remnant or alignment, but no positive pattern yet. At $E173/$E175 complementary sign branches target $E178 and $E1CC, stranding $60. A return stub versus data remains uncertain. Redirect should compare homologous loops and branch layouts, investigate transformed address references and assess isolated-byte evidence. No further ordinary play is likely to settle either.

### First-pass method and stopping point

The reset context [0,1,30,31] and vector $FFB9 yielded six instructions in static-only analysis.discover_context before the MMC1 write stopped propagation. The trace across initialization, NMI trampoline stores and recurring vector structures support the rest. Bounded physical scans of each PRG page (r1/slices.py, gaps.py and audit.py) compared uncovered runs with decoded reference operands, dispatch end bounds, repeated record/zero patterns and apparent instruction runs. Code-like standalone paths were separately inspected in r1/contracts.txt. Large streams with regularly recurring pointers, coordinate, display or audio records are generic data where a finer schema would overclaim. CHR is classified as pattern storage from the header, repeated planar row structure and mapped display use. See r1/create.py for exact splits. Rebuild fidelity does not validate structural choices.

The password buffer was identified through page 10 $C9D8 indexing $0354 and wrapping at 26. Page 3 $C730 sums the score triplets at $04F9 and $04FC. Page 4 $D180 decrements ticks/seconds/minutes and $D22A selects the half and winning versus tied continuation using $A1 and the totals. These changes led to distinct verified field, shootout and award screens. Further play offers little discrimination for the two isolated offsets. No ordinary route to the sound selector or every dispatch target is assumed.

## Round 1 redirect · pass-001

[Plan, exact ledger and comparison evidence](redirect/r1-seams/handoff.md). R1-SPRITE tests all possible covering starts against independently anchored sprite flow. R1-NAMES combines a return frame with a slot prediction drawn from ten comparable branch layouts. No direct or stacked entry established. Both leads ready for independent review. No map edits.

## Round 2 disassembly · pass-002 · structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Independent checks and handoff](r2/handoff.md) · [leads](leads.json) · [checkpoint](pass-002-verification.json) · [map](../maps/pass-002.json) · [source](../generated/pass-002/game.asm). Internal validation, portable validation and byte-identical rebuild passed. All 1,438 earlier annotations preserved. All 1,440 regions carry evidence, 193 labeled. Totals are 47520 code, 214635 data, 5 text and 131072 image bytes. Updated commentary and final editorial audit pending.

R1-SPRITE verified as generic Static Data by overlapping call and stack exclusion at 0x009AD. R1-NAMES verified as Static RTS by ten analogous return positions and the balanced caller at 0x16187. Both confidence 0.95. No new reachability claim. Reused all thirteen [scenarios](scenarios.json) including the tied final and championship. Observed counts remain 7,475 of 23,489 instruction starts (14,888 bytes), 6,826 on natural routes and 649 only on edited routes. No further unknown ranges. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Bank | Code | Data including image and text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 6304 | 1888 | 8192 | 0 |
| PRG 01 | 3285 | 4907 | 8192 | 0 |
| PRG 02 | 6821 | 1371 | 8192 | 0 |
| PRG 03 | 1461 | 6731 | 8192 | 0 |
| PRG 04 | 2776 | 5416 | 8192 | 0 |
| PRG 05 | 38 | 8154 | 8192 | 0 |
| PRG 06 | 2498 | 5694 | 8192 | 0 |
| PRG 07 | 38 | 8154 | 8192 | 0 |
| PRG 08 | 3820 | 4372 | 8192 | 0 |
| PRG 09 | 38 | 8154 | 8192 | 0 |
| PRG 10 | 5125 | 3067 | 8192 | 0 |
| PRG 11 | 263 | 7929 | 8192 | 0 |
| PRG 12 | 833 | 7359 | 8192 | 0 |
| PRG 13 | 38 | 8154 | 8192 | 0 |
| PRG 14 | 1533 | 6659 | 8192 | 0 |
| PRG 15 | 38 | 8154 | 8192 | 0 |
| PRG 16 | 0 | 8192 | 8192 | 0 |
| PRG 17 | 38 | 8154 | 8192 | 0 |
| PRG 18 | 703 | 7489 | 8192 | 0 |
| PRG 19 | 38 | 8154 | 8192 | 0 |
| PRG 20 | 7581 | 611 | 8192 | 0 |
| PRG 21 | 1955 | 6237 | 8192 | 0 |
| PRG 22 | 2106 | 6086 | 8192 | 0 |
| PRG 23 | 38 | 8154 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 38 | 8154 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 38 | 8154 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 38 | 8154 | 8192 | 0 |
| PRG 30 | 0 | 8192 | 8192 | 0 |
| PRG 31 | 38 | 8154 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

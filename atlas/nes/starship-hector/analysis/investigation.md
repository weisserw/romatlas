# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.


## Round 1 disassembly | pass-001 | incomplete

ROM classification: 99.99% (131078 / 131088 bytes classified; 10 bytes unknown).

Physical file offsets include the 16-byte iNES header (Data). Counts below group Text and Image with Data. Observed is the subset of Code with instruction coverage plus contextual fetch evidence.

| 8 KiB PRG | Code | Data | Unknown | Observed bytes |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 2503 | 5689 | 0 | 1340 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 1498 | 6693 | 1 | 638 |
| 13 | 5688 | 2502 | 2 | 833 |
| 14 | 5579 | 2606 | 7 | 1437 |
| 15 | 6986 | 1206 | 0 | 3260 |

22,254 code bytes and 108,824 data bytes including header. All 827 regions have evidence, 54 labeled. Editorial review pending. Of 10,360 classified instruction starts, 3,624 were sampled (7,508 bytes, 5359 also sampled without RAM edits). No inherited leads to test. See [scenarios](scenarios.json), [gameplay](gameplay.md) and [R1 investigation](investigation.md). Main gains came from normal and RAM-assisted History 1–6, timed modes, final boss, clear and staff scenes, plus static dispatch closure. Unknown physical intervals in hex, end exclusive, are 19703–19704, 1AF6A–1AF6B, 1B082–1B083, 1C2BE–1C2C1, 1D549–1D54C and 1D848–1D849. Review the two short jumps and four isolated possible returns.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal map.validate and stock validation passed. [Map](../maps/pass-001.json), current export and [state](state.json) SHA256 498beaec59075cf61c0ed236672067f9ba557bf5fddf1ba179e0ab6707243cb0. [Assembly](../generated/pass-001/game.asm) verified against unchanged ROM SHA256 0baca9bef3ce3c1a73876741934ed88e751a88e02be43963449a6fba07e97a92. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Current checkpoint pass-001a

Evidence correction only. The $4010..$B00F Image has six stage sets plus title selector 6 (F31D LDY #6, D8C1 via D8A9/B9 selects pair 2 at $A000). [Corrected map](../maps/pass-001a.json), current export and state now share SHA256 a0e0da3e7f66094326dff61d8241a8dcb3304f5267726522140bd2acd9687a26. Internal and stock validation passed, [assembly](../generated/pass-001a/game.asm) [verified identical](pass-001a-verification.json). Counts unchanged.

ROM classification: 99.99% (131078 / 131088 bytes classified; 10 bytes unknown).

### R1 structural record and redirect handoff

No supplied leads. Initial reset/NMI/IRQ CPU D6A5/D99C/D9DF using [0,1,14,15], static analysis.discover_context max_instructions 5000 returned 28 candidates and zero diagnostics. D7F4 saves pair in $3F and writes FFF0,Y using identity constants. D7F2 selects pair 5, D7EE pair 6. D9xx interrupt saves and restores the selected pair around sound. Fixed-only views may omit lower context, and traced views show one verified execution context, not an exclusive one. Pair 5 [10,11,14,15] $8000/3/6/9 jump slots serve APU routines. Pair 6 [12,13,14,15] supplies stage player and object code. CPU aliases map to file header + pair*16384 + (PC & $3FFF). Fixed C000..FFFF uses pair 7.

Local review scripts [inspection](r1inspect.py), [graph](r1graph.py), [annotations](r1map.py), [evidence correction](r1fix.py) document candidate construction. Do not rerun map edits over later state. Supplemented vector discovery with finite direct CFG from sampled starts, fixed vector roots, supported local routine contracts and stack dispatch. Branch destinations, terminal barriers, conflicting boundaries and unofficial decodes checked. E14E BNE follows nonzero palette high byte, E150 begins split pointer data. No resulting overlap or rejected opcode. Dispatch operands in r1graph tables use physical pair context and LE words plus one from PHA high, PHA low, RTS. Verified independent consistency of handlers with X-indexed arrays $01B0/$01D0/$0230/$0250 and $0330/$0358/$0394/$03BC, shared phase and drawing helpers, or APU registers. Especially 9D0C..9EBB three adjacent 72-entry lists, B56B..B676 repeated ground lists and 801C/8773 sound lists. Not asserting every index is selected. Other stand-alone helper evidence attached at starts in map. Checked data gaps against memory references, immediate neighborhoods, biased indexing, repeating row structures and plausible instruction sequences (r1check.py). Early pair runs show planar repetition or packed map records, 157AB note streams repeat in 5-byte motifs, 18010 and 18C02 show successive pointers into display records. Generic data does not imply recovery of exact record schemas. Label and evidence review during commentary remains important.

[Routes](scenarios.json) include captures, budgets in frames and new observed ROM starts in checklist order. r1play.py caps each call at 20M ticks and 120s, input replaces prior buttons, omitted buttons release. In-session snapshots plus replay recipes, no durable save required. Gzip JSON traces retain coverage and contextual roots per branch including repeated prefix where applicable. Capacity zero intentionally drops detail, aggregate_dropped zero throughout. A first 180-frame fully traced probe timed out at 20s, replaced with selected windows. An interrupted early clear run was reproduced in a shorter isolated process. Exclude boss.gz because energy edit produced a stalled artificial state with RAM execution. Normal-energy final.gz confirms encounter, ending.gz and staff.gz separate bypass routes. Final, epilogue and staff reached. Gameplay samples and mode changes now mostly overlap reviewed code. No raw coverage of the six gaps.

Open structural questions, all physical offsets. Fixed $1C2BE..C0 JMP E9D3 follows precisely 5 triples selected by $18..1A at C25F. Test as X-preserving release stub with adjacent C2B1 family and E9D3 slot semantics. $1D549..4B JMP BB83 follows JMP BB9B, right before EBC6 graphic tails. Check required pair 6 and X/stack contracts with analogous callers (D527 etc.). Isolated $60s at $19703 (CPU 96F3 after tail JMP 952A), $1AF6A and $1B082 (AF5A/B072 after other returns), $1D848 (D838 between PPU clear and upload). Review redundant exit templates, biased vectors and independently established neighboring routines for structural evidence. Single decode alone did not decide spare returns vs literal/slack. Static proof does not require natural execution. No clear reason to repeat the sampled routes. Scratch 6 MiB, free disk 20 GiB at handoff.

## Round 2 disassembly | pass-002 | incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

Rounded from 99.99695%. Internal store has 22,258 code and 108,826 data bytes including 16 header bytes. All 830 regions have evidence, 57 labeled. Observed code stays at 7,508 bytes including RAM-assisted scenarios. Static edits only.

| 8 KiB PRG | Code | Data | Classified | Unknown | Observed code |
|---|---:|---:|---:|---:|---:|
| 0–9 and 11 each | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 2503 | 5689 | 8192 | 0 | 1340 |
| 12 | 1498 | 6693 | 8191 | 1 | 638 |
| 13 | 5688 | 2502 | 8190 | 2 | 833 |
| 14 | 5583 | 2608 | 8191 | 1 | 1437 |
| 15 | 6986 | 1206 | 8192 | 0 | 3260 |

[Independent ROM checks](r2verify.py) and [redirect references](redirect/r1-contracts/review.md) support all three ready [leads](leads.json). Physical hex ends inclusive. EA4C stacks target minus one, leaving the outer return for the helper RTS. Both tails preserve slot X and need no accumulator value. Neither has confirmed selection. Their helper bodies and neighboring handlers are already classified.

- ground-release verified. $1C2BE..$1C2C0 Static Code. B569+2*type gives C25F for $18..1A, then C2F6/C2FA. Five bases pack exactly C29F..C2AD. C2FF calls C2B1. An extra triplet lacks a sixth load and would exactly duplicate C332 release to E9D3 ($0330,X cleared). Fixed [null,null,14,15].
- ground-clock verified. $1D549..$1D54B Static Code. Type $39 enters D503, D527 calls BB83 and D536 exits to BB9B. Four branch destinations begin at D53C with five-byte stride. A literal here would duplicate C349 reset to the very same slot clock helper ($036C,X). Requires [12,13,14,15].
- last-minutes verified. $1DED1..$1DED2 corrected from Code to Static Data. DEBD/DEBF branch either way, DEC3 independently called. ORA has no separate entry and DEC3 immediately replaces A. DEEB reads DEC0,Y with Y=1,2 preserved through both carries (demo zero, F617 rejects 3, DED3 skips zero). Values 1,4 fit the tested mode durations. Fixed bank 14.

Reused [progression evidence](scenarios.json) through all six histories, both competitions, boss, ending and staff. No fresh execution or edits to RAM. These routes offer no specific test for isolated-returns. Single $60 bytes remain unknown at physical $19703, $1AF6A, $1B082 and $1D848. Prior [comparison](redirect/r1-contracts/review.md) distinguishes separately targeted sibling returns from ambiguous slack. Reopen only with discriminating evidence such as a distinct exit path or independently established layout.

Internal and stock validation passed. [State](state.json), current export and [checkpoint map](../maps/pass-002.json) SHA256 49e249788736f4e1cda60a2e311728622348b0475747b0ee7bf8da361104df57. [Assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 20 GiB, scratch 188 KiB. Next review the current source including both new tails and replace the prior ORA discussion in commentary.

## Round 3 disassembly | pass-003 | complete under the user-authorized batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Evidence supports 131084 physical bytes (22258 Code and 108826 Data including Image, Text and the 16-byte header). Four additional bytes count solely under the user's exception to structural proof, bringing mapped Data to 108830. Observed Code remains 7508 bytes including assisted play. All 830 earlier regions are unchanged. The 834 resulting regions have rationale entries and 57 labels.

| Physical PRG bank | Code | Evidence-backed Data | Manual Data | Unknown | Observed Code |
|---|---:|---:|---:|---:|---:|
| 0–9 and 11 each | 0 | 8192 | 0 | 0 | 0 |
| 10 | 2503 | 5689 | 0 | 0 | 1340 |
| 12 | 1498 | 6693 | 1 | 0 | 638 |
| 13 | 5688 | 2502 | 2 | 0 | 833 |
| 14 | 5583 | 2608 | 1 | 0 | 1437 |
| 15 | 6986 | 1206 | 0 | 0 | 3260 |

The restored state, export and [pass-002](../maps/pass-002.json) matched before editing. Byte occupancy and sorted intervals independently yielded exactly the authorized physical complement `[[104195,1],[110442,1],[110722,1],[120904,1]]` including header in the offset origin. Four bytes fall within the ten-byte limit. Applied only four unlabeled generic Data annotations via map.annotate, Manual provenance with zero structural confidence. Each $60 has unknown meaning and could encode RTS or be spare. No claim of execution, padding or use.

| Physical hex | CPU address | Effective PRG slots |
|---|---|---|
| $19703 | $96F3 | [12,13,14,15] |
| $1AF6A | $AF5A | [12,13,14,15] |
| $1B082 | $B072 | [12,13,14,15] |
| $1D848 | $D838 | [null,null,14,15], also $9838 under [14,15,14,15] |

Reused the [stack and alias review](redirect/r2-stack/review.md) and [progression through staff roll](scenarios.json). No new experiments. The [isolated-returns lead](leads.json) remains structurally blocked because no distinct exit or layout separates these possibilities. Reopen only on discriminating evidence. Ground-release, ground-clock and last-minutes remain verified.

Internal and stock validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) share SHA256 f83e5e11bfeb05c6f7701e3b932a5660287a28d592e819621bbb5e9e57b34367. [Assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) against unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 20 GiB, prior scratch 6 MiB. Current-source commentary review passes to the next phase.

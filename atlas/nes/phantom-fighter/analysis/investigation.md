# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · disassembly pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

31875 code and 230285 non-code bytes. All 878 regions have structural evidence. 67 labels. Execution samples cover 5129 unique physical opcodes (10221 bytes including operands) across controller and artificial routes. No aggregate drops. See [scenario ledger](scenarios.json) and [gameplay](gameplay.md). No incoming leads. Map validation OK. Raw baseline and [checkpoint](../generated/pass-001) both verified byte-identical. [Exact map](../maps/pass-001.json) SHA256 1266c6e5409056ffd351202a5e6bee3098d5b3484e4da194e49be558e28e9648. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Classification complete at this pass, commentary and independent editorial review pending. See [investigation](investigation.md) for boundaries and uncertainties.

8 KiB PRG | Code | Non-code | Unknown
---|---:|---:|---:
header | 0 | 16 | 0
0 | 0 | 8192 | 0
1 | 4540 | 3652 | 0
2 | 0 | 8192 | 0
3 | 46 | 8146 | 0
4 | 3930 | 4262 | 0
5 | 46 | 8146 | 0
6 | 0 | 8192 | 0
7 | 46 | 8146 | 0
8 | 956 | 7236 | 0
9 | 696 | 7496 | 0
10 | 0 | 8192 | 0
11 | 46 | 8146 | 0
12 | 0 | 8192 | 0
13 | 46 | 8146 | 0
14 | 0 | 8192 | 0
15 | 294 | 7898 | 0
16 | 0 | 8192 | 0
17 | 46 | 8146 | 0
18 | 0 | 8192 | 0
19 | 46 | 8146 | 0
20 | 0 | 8192 | 0
21 | 46 | 8146 | 0
22 | 0 | 8192 | 0
23 | 46 | 8146 | 0
24 | 0 | 8192 | 0
25 | 46 | 8146 | 0
26 | 1954 | 6238 | 0
27 | 2433 | 5759 | 0
28 | 1337 | 6855 | 0
29 | 46 | 8146 | 0
30 | 8022 | 170 | 0
31 | 7207 | 985 | 0

### Structural record and handoff

Use [verification report](pass-001-verification.json), [walk](d1/walk.py), [gap inspection](d1/gaps.py) and [annotation rules](d1/build.py) as evidence, not automatic resume scripts. The build driver assumes the original empty store. Use map.load on the saved state for later work. Addresses below use CPU hex and 16 KiB pair p for brevity. Switch context [2p,2p+1,30,31]. Static fixed window does not assume a switch bank. No trainer, physical file starts PRG at 16. Controller-only opcode roots are ordinary and continue. Other trace samples follow RAM edits. The recorded opcode gain order is analytical. Captures are separate from execution chronology.

* Power-on vector $FFB0 selects CLD/SEI and JSR $FFB8. Static analysis.discover_context with reset and NMI separately, [0,1,30,31], budget 1000, stopped at the call (3) and indirect dispatch (13). IRQ word $0F00 not used as ROM entry. MMC1 INC $FFDE resets control, serial writes configure the fixed last pair and PRG zero. All sixteen tails have identical 46-byte bootstraps and reset vectors. They encode $FFB0 in high slots, not ordinary $BFB0 calls. For duplicate layout the view names the high pair, with low pair 0 as a possible layout. A mapper change can transfer execution to the final copy. Only final pair observed. Other copies classified by exact routine identity through RTS, including continuation bytes, without claiming execution past remap.
* [Traversal](d1/walk.py) uses lengths from toolkit analysis.decode, actual banked opcode roots and ordinary official paths through fallthrough, relative branches and direct transfers. Direct cross-window roots use immediate bank select $C9F1 then dispatch, or reviewed caller sequences ($CC4A, $CCA0, $CCE2, $CDA7, $D1B4, $D579, $D5A4, $D5E9, $FBCD, $FC36). Fixed calls can bank-switch. Do not assume the old switch pair when following later fixed code. Return into switch code relies on matching mapped continuation. No conflicting decode boundaries or illegal paths survived. $C000 indexes $C034 through $26/$1E and handlers restore interrupt registers. $C972 consumes the stacked JSR address, adds 1+2A and jumps through the word. Inline runs end at matched handlers or branch continuation, including 16 high-nibble states at $E503 and 15 hint stubs at $F80F. $F879 switches to pair 7, $B2C1 pops return and reads two inline bytes as a text address. These are barriers. Pair 14 $81E4 selects the high nibble through $8200 then $8220 uses low nibble through $8231. Handlers advance $36/37 and rejoin parser. $EEBD words identify dialogue interpreter handlers via shared ($3A),Y stream and common exits. $F3C8 implements indirect calls to pair 0 with synthetic RTS to $F3F3. Pair 1 scripts include 04 5E B6 at physical $46FB and 04 F4 B6 at $489E. Pair 0 $B65E and $B6A4 share $06C2-$06C4, skill indices, scroll costs and return conventions. $B6F4-$B73F update rewards, health or sound with common tail.
* Static contracts beyond coverage include pair 4 $B1FD reading controller flags, branching to carry-result returns and bracketing nested dialog work with INC/DEC $2A. Pair 13 $B361 compares the password buffer against $B262 and uses the PLA PLA CLC RTS at $B25E as a nonlocal exit. Rechecking the same Y is encoded, not evidence of a working password. Fixed $C4B2 saves/restores temporaries around graphics helpers, $C858 updates PPUMASK via shadow, $CD1A/$CD26 mirror town loop test and reverse transition with explicit loop joins despite the bypass jump. $D808 saves and restores scratch around controller aggregation. Natural routes to isolated paths unresolved.
* [Pattern scan](d1/search.py) and [conflict scan](d1/conflict.py) supplement inspection. Checked residual direct calls, indexed operands, previous/next routine boundaries, recurring packed forms and long uniform tails. Spurious call signatures in pair 6 have regular command record spacing, 9/10 are repeated tile IDs, 14 repetition includes dense D0 and pitch streams, 3/8 bitplanes. Pair 2 $8C2F apparent store/call is inside ascending word sequence. Pair 7 text masks to English inside repeated 72-byte frames. Pair 1 contains mostly printable strings through physical $7E04, 03 address commands in scripts, and short controls. $D70B walks pair 7 $A314 through negative marker at $A648. $D28D uses the selected room list and pair 9 five-byte descriptors. Art-like mixed ranges with no reliable internal split are Data. Uniform FF slices assert only non-code, not exact padding starts. Generic evidence names motifs of the surrounding bank and does not assert every listed format for each small interval. No remaining material code/data ambiguity identified. Reopen on conflicting execution or recovered command references. Review special dispatch and reset aliases first during commentary.

### Round 1 commentary handoff

Readability complete for pass-001. No incoming or new lead IDs. The fixed frame dispatch and mapper restart, inline table handlers, pair seven hint records and banked control transfers agree with the existing structural boundaries. No new conflicting code/data evidence. Semantic limitations and reachability caveats are recorded in [commentary uncertainties](../commentary/uncertainties.md). Classification remains unchanged. No fresh emulator runs or map edits in this phase.

### Round 1 redirect handoff

[Attempt r1-closure](redirect/r1-closure/notes.md), pass-001, zero unknown, zero proposed or accepted changes, no lead IDs. All nine handler tables and historical trace aliases resolve. Apparent extra dialogue callbacks are operands. Pair 4 credits and adjacent RLE independently bounded. Artificial final hold confirmed. No unresolved structural contradiction. Remaining semantic uncertainty includes other internal graphics and sound partitions, natural password and alternate paths. Proceed to editorial audit.

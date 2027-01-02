# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly 1 • pass-001

No incoming leads. Verified baseline and [checkpoint](pass-001-verification.json) via configured binary, validated internal and portable maps. [Counts](d1/counts.md) from state and [scenarios](scenarios.json) detail the results. No absent lead or unexecuted selector was treated as proof against structure.

- Vector hypotheses at physical $2000A..$2000F resolve to NMI $C3A3, reset $FFD8, IRQ $C412 in [0,1,14,15]. [Static toolkit discovery](d1/vectors.discovery) from these with unknown low slots and fixed [14,15], 4096 instruction ceiling, returned 25 candidates, all reconciled with the independent flow graph. Reset targets $C310 after MMC1 reset. $C31B..$C340 program control $1F and PRG 7. $CEA5/$CEA7 serialize A into the bank selector, mapping [2A,2A+1,14,15]. The first byte of each 16 KiB bank identifies it for restoration via $8000. $BFD8 in each switchable pair has the same eight-byte stub with its own reset word, structurally supported without claiming execution. Static fixed code leaves unrelated lower slots unspecified.
- [Graph](d1/scan.py) follows direct transfers, observed PCs and fixed call gates, separating inline JSR $C702 little-endian dispatch lists. This helper pops its own return PC and uses 2A+1 and 2A+2 as displacements. The next handlers, independent neighboring records and common state/return contracts support the runs. The $D20F list uses the bank 3 selection at $D202. The $AF46 selector covers F7..FF, i.e. nine entries. Channel indirect jumps at 0:$86E0/$894E/$8D8F/$8F34 and actor indirect jumps at 5:$8238/$82E0/$9407/$9474 read word arrays into $E2/$E3 or $00/$01. Consecutive handler targets agree with matched state accesses, returns, cross-bank gates and code boundaries. Additional short routines use paired stores, inverse operations, shared branch destinations and live suffixes documented in scan.py local. Static propagation models the fixed upper pair across bank writes, ordinary lower-bank code in the selected pair and restoration through gate contracts. No blanket lower-bank assumption for fixed dispatches.
- Deliberate-looking overlapping entries merit commentary. In 5:$ADEC BEQ skips into the operand at $ADF1 (unofficial NOP F4 EF) of JSR $EFF4 and rejoins at $ADF3. Fixed $E0F8 BCC similarly enters the operand at $E0FD (CPX #$04), rejoining at $E0FF. The map emits the primary aligned instructions. Secondary semantics are static. $BBC3 in bank 6 is data after complementary branches, $CAB7 fixed is a word list behind a guaranteed zero branch. These corrections distinguish ambiguous fallthrough from supported instruction paths.
- [Annotation decisions](d1/map.py) follow inspection of the remaining intervals between code and bank boundaries, indexed operands, surrounding labels, repeated patterns and any coherent routine fragments. Large streams include APU control sequences, room/graphics assets, stage and spawn pointer groups, palette lists and ending text. The $89A1 bank 0 DMC register loads use fixed $FE41..44, nominal $FF00..80. No entire waveform length inferred from the neighboring alternating bits. Generic data retains unexplained item organization. Tail FF runs preceding fixed stubs and the $FF00 sample are alignment padding. CHR is a separate planar image address space under the inspected MMC1 configuration. No CHR access assumed to be CPU execution.
- [Scenarios](scenarios.json) include reproducible array inputs and automatic RAM patches, snapshots, frame outputs and physical PC aggregates. All retained traced windows completed with zero aggregate drops. Zero detail capacity intentionally discards per-event records. No coverage credited for untraced intervals, register writes, targets or the interrupted road repeat. Each contextual union matches its unique instruction total. Gate evidence, static confidence and representative physical contexts are retained in [pass-001](../maps/pass-001.json). [Toolkit report](toolkit-issues.md) records one suspected issue, NES-01, bypassed with full input arrays.
- Residual IDs D1-R1, D1-R2, D1-R3 in order below are unresolved observations for redirect. 5:$9D9D follows JMP $8644 and precedes distinct actor logic, 5:$B87A follows JMP $B98C, and 6:$9F98 follows sixteen alternate action words. All are isolated $60 bytes. No direct branch, matched same-bank pointer use or accepted fetch establishes them as return stubs. A lone opcode is also weak data evidence. Redirect can inspect whether repeated tail-call templates with redundant RTS, selector ranges, split pointer/address-minus-one consumers or a shared arrangement of handler exits independently establish structure. No need to repeat title, late-stage edits or general play for this. This is an easy-gain handoff, not terminal exhaustion.
ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. Rounding hides three unresolved bytes. Offsets below include the header.

| Physical unit | Code | Data including header, padding and image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 3983 | 4209 | 8192 | 0 |
| PRG 01 | 8 | 8184 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 176 | 8016 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 2408 | 5784 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 2969 | 5223 | 8192 | 0 |
| PRG 08 | 2300 | 5892 | 8192 | 0 |
| PRG 09 | 4677 | 3515 | 8192 | 0 |
| PRG 10 | 7402 | 789 | 8191 | 1 |
| PRG 11 | 6883 | 1308 | 8191 | 1 |
| PRG 12 | 3649 | 4542 | 8191 | 1 |
| PRG 13 | 3500 | 4692 | 8192 | 0 |
| PRG 14 | 7175 | 1017 | 8192 | 0 |
| PRG 15 | 3447 | 4745 | 8192 | 0 |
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
| Total | 48577 | 213580 | 262157 | 3 |

Every classified region carries evidence (1,330 regions). Physical accepted fetch union covers 5939 opcode starts / 12440 instruction bytes, including 4091 starts / 8508 bytes without RAM edits. Static-only code accounts for 36137 bytes. Commentary and editorial review remain separate.

Three single-byte gaps, each $60, at $15DAD (5:9D9D), $1788A (5:B87A), $19FA8 (6:9F98). Here bank:CPU uses 16 KiB MMC1 indices.


## Redirect R1 on pass-001

[Review and complement](redirect/r1/review.md) retains all three open physical bytes, with [new comparative evidence](redirect/r1/controls.log) and [address and flow review](redirect/r1/probe.log). Four independently referenced one-byte exits occupy the same position immediately before another table-selected handler. [Three static proposals](leads.json) for independent review, no accepted change. Prior negatives stand for incoming edges only. The final hold and reset were visited artificially. No remaining promising avenue identified beyond reviewing these proposals.

## Round 2 · disassembly handoff • pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Independent review](d2/review.md) verified [D1-R1, D1-R2 and D1-R3](leads.json) as Static RTS at $15DAD, $1788A and $19FA8. Six comparable return slots precede independently table-selected handlers. Neighboring fields exclude these bytes and the surrounding calls supply ordinary return contracts. No execution or incoming edge established for these three. No residual gaps. All 1,333 regions carry evidence.

Internal validation passed, [state](state.json) and [portable map](../maps/pass-002.json) agree. [Generated assembly](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). Reused [routes](scenarios.json) through the artificial final message and restart without replay. D1 mapped fetch coverage remains 5,939 starts / 12,440 bytes including 4,091 starts / 8,508 bytes without edits. Static-only code 36,140 bytes. Redirect ending trace separate. [Toolkit report](toolkit-issues.md) retains one suspected issue NES-01, no new findings or blockers. Structural classification complete. Current-source commentary needs refresh and final editorial review remains pending.

| Physical unit | Code | Data including header, padding and image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 3983 | 4209 | 8192 | 0 |
| PRG 01 | 8 | 8184 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 176 | 8016 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 2408 | 5784 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 2969 | 5223 | 8192 | 0 |
| PRG 08 | 2300 | 5892 | 8192 | 0 |
| PRG 09 | 4677 | 3515 | 8192 | 0 |
| PRG 10 | 7403 | 789 | 8192 | 0 |
| PRG 11 | 6884 | 1308 | 8192 | 0 |
| PRG 12 | 3650 | 4542 | 8192 | 0 |
| PRG 13 | 3500 | 4692 | 8192 | 0 |
| PRG 14 | 7175 | 1017 | 8192 | 0 |
| PRG 15 | 3447 | 4745 | 8192 | 0 |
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
| Total | 48580 | 213580 | 262160 | 0 |

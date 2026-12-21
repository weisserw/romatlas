# Investigation ledger

Initial ledger empty. See the recorded passes below.

## Pass 1 · no incoming leads

[Pass map](../maps/pass-001.json) and [verified source](../generated/pass-001/game.asm) give exact boundaries. All CPU addresses use CNROM slots 0/1/2/3 and file = CPU minus $7FF0. [Scenarios](scenarios.json) link to [fetch sets](../traces/pass1-fetch.json). No prior classifications. Baseline and pass-001 verified byte identical. Bank totals in [progress](progress.md).

Reset and IRQ $8033 set up the PPU and wait for vblank. NMI $82BB saves registers and performs OAM DMA. Static discovery from both reached 740 candidates, stopping at $8086, $8DBF and $BDC9. Observed-assisted check capped at 1000 candidates. Used bounded analysis.decode successor traversal in fixed banks to extend from service JMP arrays $8000 and $8300, scene pointers (analysis.pointers at file $31C), flag and audio handlers and nested fighter dispatch. Inspected code gaps, memory references and non-overlap. All 2232 sampled opcode addresses agree. The $BFFF instruction crosses a physical bank boundary in adjacent fixed slots. No RAM upload inference.

$8078 doubles $12 for 17 LE entries up to $832E. Scene handlers update $12 via $802D, return through frame loop $8003. $8DAF dispatches 16 flag bits, stacking $8DC1 for RTS to $8DC2. $BDBA dispatches sound commands through $BDCC to handlers consuming ($F0),Y, updating channels and sometimes unwinding extra stack frames. Repeated LE runs at $927C/$99F1/$A13F/$A519/$B485 use doubled actor selectors and converge on hit, movement or sprite paths. Six-entry referee and bonus groups share continuations. Masks alone overestimate table lengths. $9C5B has ten pointers for difficulty capped at 9, then $9C6F is indexed by low four bits at $9C44. $B2BD has six destinations then four-field data read at $B231. $8091 probes PPU readback after latch writes. $82DC fits interrupt JSR/RTI with balanced service hook, $A746 loops on X across $8009 with NMI preserving X. No reachability claim for those static contracts.

Data evidence in annotations includes consumer addresses, regular records, uniform runs, separate CHR backing and header. $CA34 plays raw PCM using four start/end pairs. DMC register setup proves first $141 bytes at $E100, continuing packed patterns retained as generic data. $8E03 and $8E0D select arena layouts and tiles. $8689 selects palette, $86E1 attributes. Exact original subdivisions of generic ranges unresolved. Reopen on contrary control evidence.

Remaining physical intervals (half-open), PRG 1:
- $381C..$381F ($B80C JMP $0000) extends four three-byte audio JMP slots precisely to the channel arrays at $B80F. Candidate reserved service stub versus literal placeholder. No LE direct reference and no established RAM routine at $0000. Redirect should compare slot contracts against the $8000/$8300 arrays and evaluate structural placeholder independently of a live call.
- $3C7E..$3C7F ($BC6E zero) follows unconditional $BC6B JMP $BC5A and precedes $B9F2's direct JSR target $BC6F. No LE reference found. Isolated separator versus BRK reset entry or inline sound datum. Check parser pointer progression, stack manipulation and alignment before resolving. Neither absence of fetch nor the raw rebuild decides these. No obvious further ordinary route discriminates them.

## Redirect r01-sound

[Review and exact residuals](redirect/r01-sound/review.md). Compared cross-module service slots, channel pointer boundaries, parser stack, all sixteen sequence directory entries, isolated zero comparator, control targets and independent uncertainties. R1-slot ready, R1-zero blocked. No map change.

## Pass 002 · independent slot review

[Input reasoning](redirect/r01-sound/review.md), [lead history](leads.json), [checkpoint](../maps/pass-002.json), [verification](pass-002-verification.json), [bank counts](progress.md#pass-002--incomplete). Fixed PRG [0,1,2,3]. Independent immutable PRG read and analysis.decode at file $381C confirm JMP absolute $0000, length three. Checked the JSR opcodes at $8332, $8400/$A767, $8DD9 and $A773 against the four successive slots at $B800 + 3i. All point via JMP to distinct routines ($B817, $B8EF, $B987, $CA34). Verified $8000 and $8300 boundaries after 17 and 4 JMP instructions. The audio page starts after FF and has room for five up to $B80F. The endpoint follows independently from LDA abs,X at $BC3D/$BC42 feeding $F6/$F7. UpdateAudio begins at X=3 and descends through zero. PlayEffect calls ReadEffect before biasing X, so the split arrays produce $0390/$03A0/$03B0/$03C0 used by indirect repeat operations, ending at InitAudio. No literal PRG word targeting $B80C–E. A placeholder would encode precisely the fifth jump, with no competing data use. Accept R1-slot as Static Code $381C..$381F exclusive, annotation 335. No RAM target contract or reachability inferred. Stop at $0000.

R1-zero stays blocked per [counterexamples](redirect/r01-sound/review.md#r1-zero--blocked-one-byte). File $3C7E alone, CPU $BC6E in bank 1. Confirmed adjacent JMP and independent JSR, no new separator or trap evidence. Slot reasoning cannot transfer to a solitary zero with no comparable stride. No unchanged retry. [Scenario review](scenarios.json) includes last stage, wrap, terminal loss and versus. No distinct credits route or gameplay change to test this boundary. No new execution sample. Internal validation passed and byte-identical checkpoint verified. PRG code/data/unknown by bank 0–3 respectively 6997/1195/0, 5505/2686/1, 393/7799/0, 0/8192/0. Header 16 and CHR banks 0–3 each 8192 all data.

## Redirect r02-parser

[Rejection review](redirect/r02-parser/review.md). Pass-002 R1-zero remains ambiguous after music back-edge comparison, triangle output tracing and generic data review. No new candidate or useful experiment.

## Pass 003

The user authorized generic Manual Data solely for the exact physical complement `[[15486,1]]` of pass-002, waiving further investigation and structural proof for this byte. Independent physical coverage and analysis.unknown agreed. [R1-zero](redirect/r02-parser/review.md) is superseded for classification only. The isolated zero at file $3C7E, fixed PRG 1, CPU $BC6E in slots [0,1,2,3] could not previously be distinguished from BRK. Its meaning remains unknown. Annotation 336 records the instruction from the user, with confidence 1 in the assignment. No new evidence of use or execution. Prior lead attempts remain historical.

[Verified rebuild](pass-003-verification.json) byte-identical. Internal and exported maps validated. Code/data/unknown by PRG bank 0–3 respectively 6997/1195/0, 5505/2687/0, 393/7799/0, 0/8192/0. Header 16 and CHR 0–3 each 8192 all data. No remaining gaps. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

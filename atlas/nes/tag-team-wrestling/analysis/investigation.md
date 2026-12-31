# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 • disassembly • pass-001

All CPU addresses are in fixed slots [0,1,2,3], file offset = CPU − $7FF0. [Baseline](baseline-verification.json) used for fidelity only. Empty region store restored. Validated NMI $FFCD by save, DMA and RTI, reset/IRQ $FD43 by SEI, CLD, PPU waits and initial PC. Static discovery on those roots found 799 candidates and unresolved jumps $FD99/$A36C/$F252. [Graph](p1graph.py) follows toolkit decode successors from these and validated cases, checking overlaps. [Annotation script](p1map.py) records case counts, data boundaries, evidence and graph checks for the empty input only. Do not rerun against current work.

Doubled selectors feed paired loads then JMP via zero page. $A9FD has 16 states before init, sharing frame loop and mode/timer variables. $A30A has 41 command words before dispatcher with track X and stream Y, $F2D6 eight NMI tasks masked by 7 with a shared tail. Five 13-case tables $BFF3/$C385/$C6B4/$DA82/$DB21 share $32,X action indexing, parallel cases and common returns including repeated no-op RTS cases. $D490/$E18C have 15 hold logic/render cases using $3B and $3C with repeated branches. $EE75 has nine movement combinations sharing coordinate updates and XY return. Adjacent code, matching case families and handlers constrain bounds independently of observed selection. All 8904 instructions from traversal are Static. $9E3A reproduces the neighboring channel priority contract with alternate slot. API JMP stubs from $FD10 and interrupt hook $FFEE through $A9FA to $F2EE have independent contracts without asserted live use.

Data gaps checked against indexed references, adjacent exits, repeated records and immediate pointer construction. Map entries document each. DAC bounds exclude six trailing sample-like bytes, retained as generic. Two pairs at $F2E6 resemble score source and screen destinations, no proven consumer. Trailer $FFF3–FFF9 dominated by FF/zero, breaks instruction alignment at vectors. Single residual file [$8002,$8003) CPU $FFF2 is $40 after the hook's RTI. A second interrupt return could serve a separate stub, but no matching vector or branch is known. Trailer start is a competing interpretation. Redirect should inspect surrounding API/interrupt conventions and possible encoded trailer extent. No incoming leads. [Routes](scenarios.json) include unpatched versus and patched title endpoints. No aggregate losses. Full initial trace timed out, sparse samples substituted. No toolkit issues found in [report](toolkit-issues.md).

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 bytes unknown).

Incomplete despite rounding. Physical counts from 350 Static regions, with Text and Image included in non-code. No claim of full execution or editorial coverage.

| File start | Unit | Code | Non-code | Classified | Unknown |
|---|---|---:|---:|---:|---:|
| $0000 | Header | 0 | 16 | 16 | 0 |
| $0010 | PRG 0 | 1098 | 7094 | 8192 | 0 |
| $2010 | PRG 1 | 4992 | 3200 | 8192 | 0 |
| $4010 | PRG 2 | 7836 | 356 | 8192 | 0 |
| $6010 | PRG 3 | 4444 | 3747 | 8191 | 1 |
| $8010 | CHR 0 | 0 | 8192 | 8192 | 0 |
| Total | | 18370 | 22605 | 40975 | 1 |

[Checkpoint](pass-001-verification.json) passed validation and byte-identical rebuild from [map](../maps/pass-001.json) to [source](../generated/pass-001/game.asm). Sampled unique physical opcode starts on listed branches total 2200 natural, 2602 including artificial, all agreeing with static boundaries. Detail deliberately discarded, aggregate drops zero.

## Round 1 redirect • pass-001

[R01-FFF2 rejection review and exact complement](redirect/r01-vectors/review.md). No ready leads. [Additional gameplay](gameplay.md) confirms outside shortcut and tag mechanism. No classification changes.

## Coordinator decision on R01-FFF2

I checked the [rejection review](redirect/r01-vectors/review.md), [scan](redirect/r01-vectors/review.py), [output](redirect/r01-vectors/check.log), the physical tail and the assembly. On fixed NROM the end of the NMI restores registers and returns at $FFED. The next JSR calls $A9FA, which jumps to $F2EE. Its RTS returns to $FFF1, itself RTI. That linked return contract explains the unvectored stub. It does not need or imply a second entry at $FFF2. The spare $40 has no corresponding stride, target or stack contract independently indicating code. The only F2 FF pair is in DAC samples. The scan checks direct successors and indexed operands while the dispatch analysis addresses indirect alternatives.

I also considered a narrower data claim independent of the failed [Nintendo header](https://www.nesdev.org/wiki/Nintendo_header) interpretation. The final eight pre-vector bytes are 40 FF FF 00 FF D0 00 7B. Neither the validation sum ($88) nor the size or CHR fields establishes this start. The FF/zero cluster supports generic data from $FFF3 even without a format. Extending it one byte left across an equally plausible repeated interrupt return has no comparable support. Neither a hypothetical interrupt frame nor further bout samples resolve the boundary. I accept the localized rejection and keep R01-FFF2 dormant unless independent entry or trailer evidence appears. All other intervals have classifications. No ready lead or productive research continuation remains.

## Round 2 disassembly • pass-002

[Per-bank counts and authorization](progress.md#round-2-disassembly-handoff--pass-002). The verified full pre-edit complement was `[[32770,1]]`, physical [$8002,$8003), CPU $FFF2 in fixed [0,1,2,3]. The user explicitly authorized generic Data of unknown meaning without further research or structural proof for this byte alone. Manual region 351 records that decision. The prior R01-FFF2 rejection stands on evidence. Neither independent RTI nor trailer start is established. No additional lead or execution test. PRG 3 now covers 8,191 Static bytes plus one Manual byte. Header 16, PRG 0–2 and CHR 0 each 8,192 remain Static. Every unit has zero gaps. Evidence-backed counts remain 18,370 code and 22,605 non-code. Validation and [byte-identical verification](pass-002-verification.json) passed. [Report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

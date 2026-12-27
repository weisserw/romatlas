# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001

No incoming leads. [Vector discovery](d1/disc.py) read the three words at physical $400A. C000 jumps to reset, C04C saves registers and services OAM, C2C0 returns from interrupt. Main CPU throughout uses the $C000 mirror, effective physical banks [0,1,0,1]. Subtract $BFF0 for PRG file offsets. Lower aliases share the backing. Vector-only discovery with use_observed=false and max_instructions 10000 found 5086 candidates and four computed transfers.

[Expansion](d1/expand.py), [bounds](d1/full.log), [decoded candidates](d1/full.txt) and [data decisions](d1/data.txt) document the review. E2EC dispatches slot types via doubled selectors below nine to handlers updating indexed object fields before the E320 next-slot join. E79D/A0 use sign and axis at E892/E8CD to select unit scroll routines. E7A3 serves both E806's split-pointer strip builders (32/34 tile loops and queue handshake) and EB10/30's pair of vertical wrap tests which agree on the EC14 visibility join. All four computed transfers accounted for structurally. Pointers alone were insufficient. The four remaining fallthrough diagnostics hit inspected data barriers. CE06 decremented seven to six, E408 loaded a nonzero immediate, EBC6/EBC8 exhaust carry and F393 follows LDY #0. This corrects false SLO/NOP and ISC decodes in the initial traversal. Expanded 5421 candidate starts agree with every sampled fetch. The terrain hierarchy has exactly 34 distinct sector numbers, 34 x 40 block indices covering 0..65 and 66 x 25 tile bytes ending at FFF0. C67D reads CHR title text starting at file $5450 via PPU $1440. The first zero is $54D7. The following gap through $560F is uniform zero before the tile-$60 font.

Independent static entry $C77A..C77C, file $078A..078C, confidence 0.87. The C779 RTS ends the preceding helper and the C76D jump independently fixes C77D. A prepared $4E/$4F text pointer, correct PPU destination and ordinary stack permit exactly one JSR C53F here. Its postcondition is the pointer left on a zero terminator, directly useful to C77D's $50 test and conditional C783 call to C539, which advances to the next string. A paired encoded title string sits after the six C6AA runs. The neighboring active C67D path uses the same printer via C6A7 before the C76D bypass. These independent placement, call-target and continuation constraints favor a title printing entry over an incidental three-byte literal. No live caller, use of the older string pair or original revision history asserted. Commentary should review this least certain inference.

[Routes and results](scenarios.json) include missed menu pulses, revised position hypotheses, the first failed ship launch and corrected ship state. D644/D68E distinguish ship damage and factory durability. For factory slot $0F, $0698+X is $06A7. A real hit after editing durability decremented $0262 and scored points. Patched final-factory hit led to SPECIAL and, after setting remaining timer to one, digit rollover. No evidence of a separate credits transition in CF5C/CFDD. No PC injection needed. Gameplay was representative, not exhaustive.

[Coverage reconciliation](d1/report.py) checked 27 bounded aggregate samples. Detail capacity zero intentionally discards event detail, aggregate drops zero. Long stretches ran without tracing. A preliminary full-trace startup timed out at 60000 ms and was superseded by short instrumented intervals. Smoke probes in independent sessions (one Start operation, and isolated $01=0 write without subsequent stepping) contribute no route or coverage claims. [Classifier](d1/classify.py) documents original map.annotate operations from empty state. Do not replay it over existing classifications. All evidence is Static in the map. [State](state.json) validated, [map](../maps/pass-001.json) and [verification](pass-001-verification.json) byte-identical. No unresolved physical gaps. No ready lead to retry.

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

| Physical half-open | Code | Other classified | Unknown |
|---|---:|---:|---:|
| Header 0000–0010 | 0 | 16 | 0 |
| PRG 0 0010–2010 | 6530 | 1662 | 0 |
| PRG 1 2010–4010 | 4743 | 3449 | 0 |
| CHR 0 4010–6010 | 0 | 8192 | 0 |
| Total | 11273 | 13319 | 0 |

Execution sampled separately. Natural inputs covered 2084 instruction starts spanning 4186 bytes (2035/2151 by PRG bank). Including artificial scenarios, 2906 starts spanning 5921 bytes (2924/2997). All 92 regions have structural evidence, with 5422 instruction starts classified. Editorial review still pending.

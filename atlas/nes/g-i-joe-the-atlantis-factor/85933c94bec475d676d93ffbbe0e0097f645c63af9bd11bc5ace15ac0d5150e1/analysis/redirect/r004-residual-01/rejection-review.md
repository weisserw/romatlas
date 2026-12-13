# Round004 terminal rejection review for coordinator inspection

Input pass-004; this is a terminal-incomplete assessment, not completion. Current map complement was recomputed independently: 26 bytes, 15 intervals. `unknown-ledger.json` preserves exact identities, effective contexts, neighboring accepted map entries and immutable byte windows. `identity-before.json` binds it to current ROM/map/state/source. Primary current readable source is extracted with line numbers in `current-source-primary.txt`; prior exact pointer hits are retained in ../r003-residual-01/pointer-encoding-check.json. Prior conclusions were assessed against these artifacts, not treated as vetoes. No runtime experiment or classification mutation occurred.

## Isolated return claims (13 separately localizable bytes)

Exact claim: each one-byte physical interval in the table below is Static Code, a standalone RTS in its bank/CPU view. Evidence: each immutable byte is60; its preceding accepted path either returns already or unconditionally transfers; each following accepted object has an independent boundary. Current-source-primary.txt shows these paths, including 8730 after JMP($0040), A1EF/A364/BC88 after RTS, B55A/B711/B7CB/B128/B1B5/B1F5/B3B4/900F/ED00 after tail jumps. A1F0 is a separately established descriptor no-op and 872C is an explicitly targeted return: those accepted counterexamples have independent control/descriptor constraints that these bytes lack.

Actual negative scope: terminal predecessor flow rules out ordinary fallthrough from that predecessor only. Prior direct-reference and target/target-minus-one checks found no supported entry; they do not exclude computed addressing, dynamic entry or prove deadness. No natural caller requirement is imposed. Independent constraints considered together are correct opcode/boundary, repeated placement after coherent routines across banks, existing actor/descriptor contracts and neighboring data/routine boundaries. These strongly suggest retained assembler RTS instructions, but pattern placement and opcode identity do not establish a distinguishing routine contract; the same convention also permits a retained byte with no executable structural role. Strongest competitor: inert retained suffix bytes, with no proposed fill or data semantics. Neither competitor is established merely by absence of execution. The nearby accepted no-op contracts cannot be transferred across byte identities. No smaller nonempty interval exists to rescue these one-byte claims; arbitrary PC execution would fit either interpretation. Retain each Unknown rather than inventing Code or Data. A newly identified control/stack or callback contract could reopen one individually; no concrete missing writer/selector pointing here currently survives the inspected contracts.

|Physical interval|Bank|CPU|
|---|---|---|
|59200..59201|7|$8730|
|66047..66048|8|$A1EF|
|66420..66421|8|$A364|
|71018..71019|8|$B55A|
|71457..71458|8|$B711|
|71643..71644|8|$B7CB|
|78136..78137|9|$B128|
|78277..78278|9|$B1B5|
|78341..78342|9|$B1F5|
|78788..78789|9|$B3B4|
|102431..102432|12|$900F|
|113816..113817|13|$BC88|
|126224..126225|15|$ED00|

## BD99 fragment, physical114089..114092, bank13 [12,13,14,15]

Claims split: first60 as standalone RTS; suffix05 60 as ORA $60 or data; entire60 05 60 as generic data. Primary: current-source-primary.txt lines36789..36835; immutable left window in ledger contains BD93 A9 FF 9D 60 05 60, then the unknown60 05 60, then independently classified68 zeros beginning BD9C. Thus the residual repeats the final three bytes of the preceding instruction sequence, but that sequence was STA $0560,X; RTS, not a separate three-byte data record. Supported projectile terrain-hit branches end BD92/BD98. Actual negative scope: those paths do not fall through into BD99. They do not disprove a static separate entry. Independent constraints combined: coherent terminated routine, exact suffix repetition, separate maximal uniform zero boundary and audio dictionary start BDE0. Strongest competitor to code is retained instruction-tail/parameter material; strongest competitor to generic data is extra RTS plus ORA fragment. A repeated three-byte suffix does not carry the long uniform noncode evidence of the following zeros. Subinterval review therefore rescues neither the first return (same single-byte ambiguity) nor remaining05 60. No specific table claim, fill claim or arbitrary execution test is justified.

## FFF0 fragment, physical131072..131082, fixed bank15

Claims: ten-byte generic Data, bounded metadata/footer, or static code fragment. Primary: current-source-primary.txt lines52500..52536; exact immutable bytes88 0C F8 07 34 04 01 0F 08 B1; independent ASCII16 at FFE0 and interrupt vectors at FFFA. Decode from FFF0 is DEY; unofficial absolute NOP $07F8; unofficial zero-page-X NOP $04; ORA($0F,X); PHP; then B1 requires vector byteC1 as operand. Actual negative scope: this defeats a complete ordinary routine occupying exactly the ten bytes; it does not disprove a shorter code fragment or entry at a different offset. No supported entry contract is asserted. Neighboring text and vectors independently establish the physical gap, but do not establish its content class. The bytes are neither uniform nor an established repeated representation. A six-byte suffix07 34 04 01 0F 08 is also heterogeneous and lacks a noncode pattern; arbitrary splitting to avoid the B1 boundary does not create evidence.

Independent constraints considered together: text length/boundary, hardware vector endpoint, no adjacent fallthrough (FFD4 RTS, then eleven zeros and ASCII), short mixed decoding, prior exact pointer hits and new indexed-consumer check. Strongest competitor to generic data is retained mixed instruction material; strongest competitor to code is metadata/parameter bytes. Metadata is plausible but unsupported without either recognizable representation or mechanical consumer; a footer schema/checksum would invent meaning. The lack of fallthrough and direct consumer is not treated as proof of data. These constraints do not currently discriminate code versus data sufficiently. Retain Unknown with exact scope, without propagating ambiguity into the ASCII, zeros or vectors.

## Revised method tested: indexed bases crossing the two fragment ranges

Before test: prior exact-target and target-minus-one scan could miss a base+8bit-index consumer. Changed inference/method: scan all bytes in accepted Code regions for official three-byte absolute indexed read/write/RMW opcodes whose base is within255 bytes below either residual and whose possible indexed range intersects it. This deliberately conservative superset includes misaligned opcode bytes; inspect every hit at real instruction boundaries and bank contexts. Expected discriminant: a coherent indexed consumer and independently constrained index/domain could reopen data structure claims; no hits or misaligned hits rules out only this encoding route. Stop after adjudicating the finite hits, without arbitrary selector sweeps.

`indexed-consumer-check.json` retains all six hits; `indexed-hit-source.txt` preserves enclosing current source. Five BD99 candidates:63375 begins at operand5D of STA $065D,X;63835 begins at operand79 of JSR $9979;76329 begins at operandBC of STA $BC;103315 begins at operandD9 of INC $07D9;129725 begins at operandDD of LDY $07DD. FFF0 candidate117909 begins at operand9D of STA $9D, followed by EOR #$FF. None is an instruction-boundary indexed access. This result rejects this specific absolute-indexed route, not indirect addressing, every unofficial access encoding or all possible consumers. No newly supported pointer/writer remains to trace. Prior exact pointer hits remain contextual values/other-bank transfers, not universal no-reference proof.

## Other opportunities and stopping assessment

Current uncertainties, generic/container commentary and current-source scope handoff were checked against accepted findings. Stage/CHR/audio/container meanings and unknown natural selectors remain semantic/reachability questions without a concrete new connection to these residual physical bytes. Existing upload source/count contracts, actor/descriptor roots, callbacks, packed entry wrappers, sprite consumers and mapper contracts already supply classified intervals; their known barriers do not imply these residual entries. C928 is the instructive corrected premise: direct consumer plus layer/array domain changed the outcome and has been accepted; this review explicitly does not retain that obsolete rejection. No analogous consumer emerged for the residuals.

Broad progression checklist and saved milestones reviewed: Route16, AreaF exit, Cobra/projectiles, ending and CAST already visited through documented initialized artificial routes. No unvisited later-game milestone with an obvious supported shortcut remains; unchanged gameplay would not resolve the localized structural alternatives. Natural defeat and exhaustive interactions are unclaimed.

No supported proposal or useful revised test survives this review. This is diminishing prospects after primary evidence and a new concrete encoding method, not an assertion that missing evidence proves impossibility. New contextual evidence can reopen a localized claim. Coordinator must inspect this review before accepting terminal incomplete; final editorial audit remains pending. Accepted/proposed bytes this redirect:0/0. No ready lead, no empty disassembly/commentary cycle warranted.

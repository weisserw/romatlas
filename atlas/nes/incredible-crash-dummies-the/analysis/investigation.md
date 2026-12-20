# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 — pass-001

[State](state.json) carries half-open physical spans by offset plus length. [Scenarios](scenarios.json) link accepted contextual instruction roots and selected frames. [Progress](progress.md) records bank totals and [verification](pass-001-verification.json). No input leads. Structural methods below apply to annotated spans only.

* Reset vector $E102 mapped at $1E112 under [0,1,14,15]. Static analysis.discover_context, max_instructions 100, use_observed false, returned 18 candidates to the bank control barrier. $E183–$E18E install JMP $E3BD at $07FD. RAM $07FA has JMP $E1CC. Only the ROM destinations are ROM code. Instruction roots, including all retained artificial ones, resolve through the actual slot arrays. [flow1.py](flow1.py) uses distinct working indices for banks 9 and 11, checks physical identity, follows direct targets, branches, and calls, stops at indirect and terminal instructions, and skips stacked return parameters. Unknown static slots are null. [r1roots.py](r1roots.py) lists reviewed structural entries. [build1.py](build1.py) groups instruction runs and supplies the data and short callback boundaries. [apply1.py](apply1.py) used map.annotate, validation and save/export on the initial empty store. Scripts document this pass, do not rerun on a later map.
* $C611 adds two to the stacked return, reads the inline target, saves bank $22, selects PRG 2 at $A000 and calls through $C64A. $A2CC, $A3D2, $E719, $E73C and $E6F1 likewise advance two. $E68B/$E693/$E697 and $C487 advance four, $C850 one. The JMP strip $E090–$E0DD exposes fixed services. $C692 selects bank 9 in the low slot for $9C00/$9CD2. $EFAD selects 11 in the upper slot. NMI bank 11 is confirmed by actual $B9CF roots. $DF94 repeats the flag check, two calls, toggle and return of $DF71. Its call addresses do not establish executable destinations, so those edges were suppressed. Fixed routines include paired movement resets, $E38C IRQ vector restoration and the $FFC7 coordinate clamp through RTS.
* Dispatch evidence combines consumer and handler behavior. $CD9x and $AAFD fetch direct word pairs via $18, $F5C* and $F98* push high and low return bytes for RTS, $E775 does so from split arrays. The six bank 0 arrays have 22 low then 22 high bytes each, with RTS-adjusted entries forming adjacent per-channel commands. Handlers read through paired channel pointers, advance cursors, write matching $07xx fields and return through common continuations. Repeated $A775 placeholder values were not followed. $9C6A reads split addresses into $18 and $9C7D dispatches. $A18A and peers carry seven-byte scene records with callback words pointing to display calls and returns. $B7E6 onward and fixed $DEE7 etc. mix event lists with callbacks. E6-plus-word, conditional and sublist targets agree with local carry results, flag changes, display calls or tail transfers. $BD79 remains distinct from the adjacent RTS.
* For non-code spans checked adjacent instructions, indexed bases, patterns, and potential embedded subroutines by comparing legal streams, RTS, fixed-service calls and RAM access clusters across all PRG banks. Banks 0–1 include $950B lookup, recurrent long FF runs and repeated sound records. Banks 3–12 include repeated pointer directories, palettes, sprite coordinate triples, tile rows with repeated $20 blanks and compact script records. These are mixed resource classifications without claiming a single table extent. Important exceptions include bank 9 motion handlers and bank 11 display logic. The repeated stage pointer at callback minus four, terminator, CLC/RTS and alternate $8418 pointer to a stateful transfer with SEC/RTS support six clear-carry hooks. Banks 4,6,10 share $E090 calls, two embedded pointers and $050F masking into $0511. Other short banked handlers have individual evidence in the map. Review event stream tails if later dispatch evidence conflicts. Bank-aligned long FF tails and bank 13 support padding. CHR allocation is physical pattern storage only.
* [Toolkit findings](toolkit-issues.md) NES-01 and NES-02. No redirect leads were supplied. Redirect should examine whether adjacent RTS bytes have a distinct contract or padding evidence, and how to preserve shared BIT/LDA bytes without manufacturing data. For $FFF9 note STA $FFF9,X at $A5CE uses X=$7A through $7F, wrapping to RAM. It does not establish ROM data usage. Unknown physical offsets and totals are in [progress](progress.md).

## Round 2 disassembly — pass-002 verified, incomplete

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

All 1466 regions have evidence. Code 28029 includes 12254 bytes mapped Observed including artificial execution, not exhaustive fetch coverage. Data 92011, Padding 11043, Image 262144. Header 16 Data and 32 CHR slices each 8192 Image with zero unknown. PRG by physical 8 KiB bank follows.

|Bank|Classified|Code|Data|Padding|Unknown|
|---|---:|---:|---:|---:|---:|
|0|8192|5123|3069|0|0|
|1|8192|0|8192|0|0|
|2|8191|6219|1939|33|1|
|3|8192|2|6982|1208|0|
|4|8192|32|8160|0|0|
|5|8192|57|8099|36|0|
|6|8192|26|8166|0|0|
|7|8192|0|7209|983|0|
|8|8192|2|8190|0|0|
|9|8192|307|7657|228|0|
|10|8192|94|8098|0|0|
|11|8192|1243|6861|88|0|
|12|8192|56|7937|199|0|
|13|8192|0|0|8192|0|
|14|8191|7098|1017|76|1|
|15|8189|7770|419|0|3|

[Independent checks and map edits](pass2.py) on pass-001 verified all three [leads](leads.json) using existing [routes](scenarios.json) and [redirect captures](redirect/r1-inline/report.md). No input replay or fresh runtime claim. R1-ARG corrects two bytes to inline Data. R1-MODE adds two static dispatch prefixes, R1-NOISE two artificially fetched prefixes. Five unknown physical bytes remain at $5D89, $1C1FD, $1FB9C, $20008 and $20009. No repeat of the ending or stage edits warranted for isolated returns and pre-vector residue. [State](state.json) map.validate succeeded. [Export](../maps/current.json) and python3 run.py checkpoint pass-002 yielded [byte-identical verification](pass-002-verification.json), map SHA-256 b1bf1feb6852af3f9f313c998d279778db9f30d7ff07959d128ae37962d4f47e. [Toolkit report](toolkit-issues.md) has one confirmed input issue and one missing overlap feature, both worked around for physical classification.

* R1-ARG. Checked X=11 and JSR $C613 in ROM. PLA pair and +2 return address rewrite, indirect reads at +1/+2 and STX to upper slot select bank 11 target $BDF5. [Detail](redirect/r1-inline/inline.json) 41/42 and 372/373 show $C649 to $C8DB in six cycles, with lower slot now 4. Static Data [$1C8E9,$1C8EB), labelled StageLoaderArgument. Keep next $C611 inline word separate.
* R1-MODE. Recomputed split low/high words indexed 6/7 at $9116 and $924C in [0,?,14,15]. RTS bias selects either LDA #$80 then BIT $00A9 or LDA #0 at $9145/$927B. Both meet at mode store. Canonical BIT at $9144/$927A. Preserve alternate labels in commentary.
* R1-NOISE. Verified physical and CPU identities [0,1,14,15] for [control](redirect/r1-inline/audio0.json), [rhythm](redirect/r1-inline/audio7e1.json) and [effect](redirect/r1-inline/audio7e2.json). Observed canonical override paths $8A84..90 and $8C0A..24 inclusive, artificial only. Preserve alternate +1 LDA paths and following ordinary instructions from pass-001. $8C25..2A linear serialization SLO/BVS/XAA is alignment only. The actual structural justification is DEC $07A1 starting $8C23 then BPL $8C26 and LDA $078B at $8C28. Do not follow the apparent BVS, infer return from the freezing branch or assert bank 1 code. Commentary can emit the single prefixes as exact directives and retain both readings.
* No new discriminant in the revised paths for four isolated RTS bytes or the pre-vector A8. Reuse redirect's pointer and adjacency checks. Reconsider whether terminal instruction placement across independent routines provides evidence distinguishing redundant epilogues from stray bytes. Keep the alternate $DF94 switch destination mismatch explicit.

[Round 2 redirect](redirect/r2-returns/report.md) on pass-002 proposes only $20009 as generic Data after testing TAY across vectors. Retain ambiguity of isolated 60 bytes at $5D89, $1C1FD, $1FB9C and $20008. See return comparison, narrower competing claims and ending trials there.

## Round 3 disassembly — pass-003 verified, incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

[Independent review](pass3.py) verified [R2-VECTOR](leads.json) as Static Data at [$20009,$2000A). All 1467 regions have evidence. Static 380974, Observed 12254 code bytes including artificial execution. No new fetch claim. Code 28029, Data 92012, Padding 11043, Image 262144. Header 16 Data and each of 32 CHR slices 8192 Image, all classified. PRG by physical 8 KiB bank follows.

|Bank|Classified|Code|Data|Padding|Unknown|
|---|---:|---:|---:|---:|---:|
|0|8192|5123|3069|0|0|
|1|8192|0|8192|0|0|
|2|8191|6219|1939|33|1|
|3|8192|2|6982|1208|0|
|4|8192|32|8160|0|0|
|5|8192|57|8099|36|0|
|6|8192|26|8166|0|0|
|7|8192|0|7209|983|0|
|8|8192|2|8190|0|0|
|9|8192|307|7657|228|0|
|10|8192|94|8098|0|0|
|11|8192|1243|6861|88|0|
|12|8192|56|7937|199|0|
|13|8192|0|0|8192|0|
|14|8191|7098|1017|76|1|
|15|8190|7770|420|0|2|

[State](state.json) passed map.validate. [Export](../maps/current.json) and python3 run.py checkpoint pass-003 yielded [byte-identical verification](pass-003-verification.json), map SHA-256 ffd325dd9a2b2e66049621816465292afa5e4da817b9e461af54201de4162e7c. [Toolkit report](toolkit-issues.md) retains one confirmed input issue and one overlap feature gap with workarounds, neither blocking. Reused [scenarios](scenarios.json) through artificial credits, title and restart. No replay or additional patch discriminates the four isolated $60 bytes at $5D89, $1C1FD, $1FB9C and $20008 under current leads. Next is [pass-003 source](../generated/pass-003/game.asm) commentary then redirect review.

[Prior investigation](redirect/r2-returns/report.md) originally grouped the two pre-vector bytes. Reviewed them separately in [?,?,14,15]. At $FFF6 ASL and $FFF7 RTS terminate the clamp. Even with an independent RTS at $FFF8, neither that opcode nor the one-byte instructions immediately before it consume $FFF9 as operand. TAY would continue as SBC $0207,X then SBC ($FA,X), then SLO zp using the byte at $0000 as operand and executing at $0001 (SourceHi). This crosses all fixed vector words with no branch to a handler and no supporting RAM continuation. Both literal F9 FF matches checked. Physical $13F2B crosses bank 9 resources into 228 FF fill bytes. $45DF is the operand of STA $FFF9,X with X=$7A..7F preserved through ReadScreenByte, addressing $73..78. $B794 and $B7CF access $FF52,X with X=$FA..FF, addressing $4C..51. Together with prior direct and split checks this supports generic Data only, confidence 0.97. No pointer, fill or reachability claim. Commentary should split the prior two-byte raw range.

The return comparison still applies. In particular the $FEAC alternate exit has independent branch support missing at $FB8C, where the tail transfer consumes the caller's return via $FBB7. With no distinct stub contract or discriminating non-code pattern, adjacent returns remain plausible residue or separate routines. Reopen for a new structural discriminator. No forced PC test would resolve intent.

Round 3 commentary [source review](../commentary/progress.md) separated R2-VECTOR, named the three vector targets and clarified both visibility exits. [Remaining ambiguities](../commentary/uncertainties.md) have no fresh structural lead. No map changes.

## Pass-004

[Handoff and per-bank counts](progress.md#pass-004--user-authorized-residual-fallback) record the four user-authorized Manual Data exceptions and [verified rebuild](pass-004-verification.json). The prior ambiguity remains at $5D89, $1C1FD, $1FB9C and $20008. No new structural evidence, execution or lead outcomes.

The user authorized a structural-proof exception for exactly [[23945,1],[115197,1],[129948,1],[131080,1]] in decimal physical offset and length. Each isolated $60 might encode an independent RTS or be a spare byte. The [placement controls](redirect/r3-placement/report.md) distinguish neither possibility at these four sites. Generic Data with Manual provenance and zero confidence accounts for those bytes only. Meaning and reachability remain unknown. The other 393,228 bytes retain the evidence recorded through pass-003.

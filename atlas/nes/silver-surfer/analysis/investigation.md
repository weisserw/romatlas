# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001

No input leads or rejected retries. [Structural contracts](d1/structure.md), [gameplay](gameplay.md), [scenarios](scenarios.json), [verification](pass-001-verification.json). Map validated, generation and byte comparison passed. No toolkit issues found in [report](toolkit-issues.md). Unknown intervals in fixed CPU view [null,null,14,15], file bounds half-open.

- [0x1D0CA,0x1D0CB) PRG 14 $D0BA, isolated RTS after $D0B7 JMP $FD1F before $D0BB palette. No direct control edge or ordinary fallthrough. Redirect should inspect alternate callback/no-op use or evidence of data prefix. One plausible opcode cannot decide.
- [0x1FE9A,0x1FEA5) PRG 15 $FE8A..$FE94 duplicates 11 bytes from $FE7F, starting inside STX $2005 operand and ending in IRQ-style register restore/RTI. Previous RTI at $FE89, irregular suffix starts $FE95. Redirect should compare alternate stack contracts at aligned starts against a copied tail. Duplication does not resolve which interpretation to assign on its own.

ROM classification: 100.00% (393220 / 393232 bytes classified; 12 bytes unknown).

|Physical unit|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3656|4536|8192|0|
|PRG 1|2483|5709|8192|0|
|PRG 2|5134|3058|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|6299|1892|8191|1|
|PRG 15|7368|813|8181|11|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|
|Total|24940|368280|393220|12|

## Round 2 disassembly • pass-002 incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

Resumed pass-001 e85bae14… through map.load. [Review and rejection evidence](redirect/r1-control/review.md), [reference results](redirect/r1-control/check.txt), [independent checks and edits](d2/apply.py), [ledger](leads.json). All intervals half-open with header, effective PRG [null,null,14,15] in MMC3 mode 0. Two Static edits via map.annotate, no changes to other records.

- R1-TEXT verified. PRG 14 [$1C6A2,$1C6B0) at $C692. Removed exact Code #589 and placed Data #980 TextControlVectors. BCC and BCS both loop with INC preserving carry, eliminating the discovery fallthrough. Excluding FF and values below F8 leaves carry set and SBC yields 0–6. The low/high indexed loads seven apart reconstruct C6A6/B7/C4/C1/B4/E7 and C701. From round 1 source lines 9701–9841 the handlers advance Y by 0/1/1/2/1/2/0 via direct reads or nested column/row setters. FE shares the tile-run RTS. Parsing from 52 inline pointers in low pair 0/1 or fixed PRG agrees on every width-derived endpoint and token list. FA and FE selection remains unconfirmed. No conflict in saved transfers or fetches. Fourteen corrected, zero gained. Handlers and supported streams already mapped.
- R1-RASTER verified. PRG 15 [$1FE9A,$1FEA5) at $FE8A. New generic Data #981, eleven gained. Checked both flanks of the exact repeat from $FE7F, first operand of STX $2005, across the $FE89 RTI barrier to irregular $FE95. Horizontal JMP $FE84 and vertical fallthrough consume the saved A/X/Y frame together. Disabled IRQ returns at $FD81. NMI calls its service with a separate return word before restoring registers. Compared all eleven starts in reference results. $FE8C and $FE8F could restore registers but those sequences follow directly from copying the misaligned block. Neither has a distinct stack producer or transfer. Partial pops require different frames, interior JSRs lack matching contracts. This supports residual data without asserting build history, purpose or nonuse. Reopen with independent entry or frame evidence.
- R1-TITLE remains blocked. Only gap PRG 14 [$1D0CA,$1D0CB) at $D0BA. Reused the prior comparison of ten JMP/RTS pairs and installed services. JMP $FD1F bypasses the RTS, title palette starts at $D0BB, and a redundant return or unrelated literal both fit. Neither a one-byte opcode nor an arbitrary return stack proves the role. Only revisit with independent callback or layout evidence. No unchanged retries or new leads.

[Count check](d2/count.py) confirmed all 980 regions carry evidence and all 4718 sampled ROM starts fall in Code, 4262 natural. [Scenarios](scenarios.json) already cover title, password, Firelord, Reptyl, artificial final section, boss, ending and credits. No new runtime claim. Further inputs or forcing a return have no identified way to distinguish the isolated byte. Internal validation passed. Saved state and current export match [pass-002](../maps/pass-002.json), SHA-256 6df54353ea5b1d3a812759da8530e1c47a702e5a3a01e6cfebfe1e1c910563bc. Checkpoint validation, [generation](../generated/pass-002/game.asm) and [verification](pass-002-verification.json) passed byte-identical SHA-256 e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008. [Report](toolkit-issues.md) lists no toolkit issues found. Scratch 12 KiB, 21 GiB free.

Next phase round 2 commentary on full current source. Round 1 commentary remains unchanged. Refresh both data entries, preserve alternate BIT starts, carry noise-stream finding from redirect and retain title uncertainty. Editorial acceptance pending.

|Physical unit|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3656|4536|8192|0|
|PRG 1|2483|5709|8192|0|
|PRG 2|5134|3058|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|6285|1906|8191|1|
|PRG 15|7368|824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|
|Total|24926|368305|393231|1|

## Round 3 disassembly • pass-003 complete under the one-byte exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json), state and export matched before the edit. Their sole uncovered interval was exactly the user-authorized batch exception [[118986,1]], physical [118986,118987) or [0x1D0CA,0x1D0CB) including header. PRG 14, CPU $D0BA in effective [*,*,14,15]. [API procedure](d3/apply.py) restored state and added only unlabeled generic Data #982 via map.annotate with Manual provenance and unknown meaning. The toolkit advanced next_id to 983. All prior records are unchanged.

[R1-TITLE review](redirect/r2-title/review.md) still leaves $60 ambiguous between a redundant RTS and a literal. JMP bypasses it, the palette begins at $D0BB, and neither an independent entry nor a layout establishes its role. The user waived structural proof for this byte alone. The [lead](leads.json) remains unresolved on evidence, with no remaining mapping gap. R1-TEXT and R1-RASTER remain verified. No new investigation or gameplay. [Counts](d3/counts.md) show 24,926 code and 368,306 data including the exception. [Recount](d3/count.py) confirms prior 4,718 sampled ROM starts in Code, 4,262 natural.

Internal validation and checkpoint validation passed. State, current export and [pass-003](../maps/pass-003.json) match SHA-256 947d4b8b6baf83fb657c1c809bb45edcd59752a0a21f3ae2d24dcd1b5dd69ba5. [Rebuild](pass-003-verification.json) byte-identical to unchanged input e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008. [Report](toolkit-issues.md) lists no toolkit issues found. Next phase should refresh commentary against [pass-003 source](../generated/pass-003/game.asm), preserving this uncertainty.

|Physical unit|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3656|4536|8192|0|
|PRG 1|2483|5709|8192|0|
|PRG 2|5134|3058|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|6285|1907|8192|0|
|PRG 15|7368|824|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|
|Total|24926|368306|393232|0|

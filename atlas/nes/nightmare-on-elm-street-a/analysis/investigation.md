# Investigation ledger

At initialization, no regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 evidence and handoff

No ready leads supplied. [Routes](scenarios.json), [gameplay](gameplay.md), [coverage](hits1.json) and [counts](progress.md) are the pass ledger. [flow1.py](flow1.py) records entrypoints, references and physical closure and [map1.py](map1.py) records the reviewed batches. These are historical construction scripts, do not rerun over a later state. [pass1.py](pass1.py) has RPC helpers. Page notation p:address maps to file $10 + p*$8000 + address-$8000. Physical banks are 4p through 4p+3. Static includes unreachable-looking replicas. Observed requires actual ROM opcode coverage, not RAM execution. The 119-byte $88DC template is stored data with explicit RAM-code role. $88BB copies 120 bytes including first byte of adjacent $8953 ROM routine.

* Vector discovery per page via analysis.discover_context (30/21/18/21 candidates, 22/14/14/14 refs, zero diagnostics). Continued independently using toolkit opcode lengths, checking direct call and branch closure from vectors, accepted sampled fetches and reviewed contracts. No overlaps or unexpected unofficial instructions. Stop on indirect jumps, returns and bank changes. $81C0 branch continues a ROM string pointer until zero terminator, no wrap fallthrough into pointer data.
* $FFF0 resets to page zero via $FFCE. $FFD5 sets $46 and $22, selects with indexed $FFCE, calls page $8000 JMP ($46), then restores page with $22. Three-byte JMP service arrays end at NMI or handler code. Page 0 $FFD2 writes select $10 (same PRG), $FFCE zero likewise. $FFB2 and $FFC0 switch to 2 with $FFD0. Return tail in 0. $FE9F common NMI switch and $FFF6 reset fallback copies retained structurally. Page 3 $FFB0 wrapper has two matched mapper stores flanking a JSR, but would self-call. Do not assume viable invocation.
* Page 0 NMI $80C5 indexes 15 words from $8102 to $8120 by doubled state. $8869 call sites set immediate X/Y address for $887F dispatch. $908F and $90EE select area and section handlers. Biased table $B02C uses 1..56 by $8D8D and jumps via $AF6A. $B43C and $CAE3 likewise biased by first nonzero index. Further dispatch tables listed in flow1.py have paired byte loads to JMP vectors, entries fitting shared state or return conventions, adjacent code boundaries and consistent branch targets. $808E toggles PPU mask in closed loop, $8266 restores mask shadow, $E7EA and $E812 match adjacent banked audio wrappers. Pages 2 and 3 share the carry-propagating pointer increment helpers $8307/$80B4.
* Data review included indexed refs, neighboring code, terminations, record samples, RAM-access idiom scan and search for runs ending in RTS. False candidates at $97AA and $9835 inside repeated height values. Page 2 $D821/$DF22/$EBxx/$EC2F fall in repeating audio sequences, page 3 $F2CE in packed bit patterns. Large data annotations encompass several formats, not exact semantic layouts. No conflicting fetched code found. Static structural classification remains open to correction.
* Redirect should inspect page 0 $8B49–4A (06 16) and $8DC2–C3 (00 0A), physical $0B59–5A and $0DD2–D3. Between unconditional jumps and independently anchored next handlers. No direct base lookup seen, $8658 is a false word match across instructions. Compare other two-byte constants near frame handlers and possible biased references. ASL $16 would fall into state 8/10, BRK plus signature less likely but neither pair self-identifies by repetition alone. Review generic noncode sufficiency. No further obvious playable transition discriminates these. Commentary should preserve provenance and document common bank switches, table biases, copied code and aliases.

## Redirect 001

[Review and exact residual ledger](redirect/r1/report.md). C1 and two generic data proposals ready in [leads](leads.json). No classification changes.

## Pass 002 · independent static review

Replayed the [bounded check](redirect/r1/check.py) before edits, reproducing [results](redirect/r1/results.txt). Compared direct ROM bytes, [redirect observations](redirect/r1/report.md) and pass-001 source paths. All three leads verified on AxROM [0,1,2,3], file = CPU − $7FF0. No new execution claimed. [Changes](pass2.py) applied after loading pass-001. No candidate has a sampled fetch. [Progression](scenarios.json) already includes later areas, boss and ending. Artificial PC entry could show how these opcodes behave but cannot tell whether they were instructions.

* C1 $3D55–3D5C. Shorten 258 at $BD45, add 686. $BD3E A9 00 then STA preserves Z and F0 E7 necessarily returns to $BD2C. The paired absolute Y reads and indirect destination agree with four selectors from CycleForm's mask and a separate endpoint from the call to $BD4D. Verified $B469 and $B524 both test $42 for A and B and are precisely the entries after form checking in the parallel $B424 dispatch. The apparent ADC and three BITs neither receive fallthrough nor supply inputs to that next routine.
* R1-title $0B59–5A, region 687. $8B46 JMP $8128 and the duplicated $8B4B destinations at $810A and $810C isolate this pair. A shift on $16 before the palette calls would change a saved SP outside either save/restore interval. Normal NMI even resets SP before dispatch. Entry one byte later absorbs the JSR opcode, with BPL into $8AD2 inside the instruction at $8AD0. A five-cycle delay is conceivable but the split paths both start beyond it and have explicit DEX/DEY delays. No supported use for a timing prefix.
* R1-dream $0DD2–D3, region 688. $8DBF JMP $8120 and three direct street requests aimed exactly at $8DC4 isolate this pair. BRK/argument would use $FFFE → $8101 RTI with no effect on the request beyond timing and stack residue. No matching break convention or split wait here. ASL A from $8DC3 loses its result when $8869 sets A to zero. Carry can feed AdvanceRandom but no caller presents a seed bit this way. A deliberate alternative seed entry would need an otherwise unsupported path into a fixed scene request.

Low values alone do not distinguish code. The title palette match is compatible with data, and the dream frame values are common enough to be particularly weak. Neither ties a consumer to the pairs. The stronger discriminator is repeated isolation of compact numeric pairs immediately after unconditional frame exits, with separately anchored successors and neither alignment providing a credible operation under the surrounding contracts. Combined with the negative reference checks this supports generic Data only. Reopen for evidence of a separate entry, timing use or concrete consumer, not for another value search.

[Verification](pass-002-verification.json) byte-identical. [Bank counts and links](progress.md) carry forward pass 001 except bank 0 now 5465 code / 2727 data / 0 unknown and bank 1 now 5151 / 3041 / 0. No unknown intervals. NES-01 unchanged.

## Redirect 002

[Static decoder review](redirect/r2/report.md) proposes two literal video tails in Padding, 48 bytes total. No map change.

## Pass 003 · structural classification complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

690 contiguous evidence-backed regions. 25908 code and 105180 data including header and padding. [Leads](leads.json) R2-buffer and R2-ending verified by [independent transfer counts](pass3.py) after matching [redirect results](redirect/r2/results.txt). 48 bytes Padding to Static Data. No change to reachability. Reused [scenarios](scenarios.json) through school, encounter and artificial ending. No unresolved gameplay question affects classification.

|Physical bank|Code|Data incl. padding|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|5465|2727|0|
|1|5151|3041|0|
|2|5957|2235|0|
|3|4323|3869|0|
|4|2272|5920|0|
|5|0|8192|0|
|6|0|8192|0|
|7|49|8143|0|
|8|1829|6363|0|
|9|0|8192|0|
|10|0|8192|0|
|11|295|7897|0|
|12|447|7745|0|
|13|0|8192|0|
|14|0|8192|0|
|15|120|8072|0|

map.validate passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) saved. [Verification](pass-003-verification.json) byte-identical to input 6b22b9e7d22e0f711690175e3513e86b6e7797751af118720e5e9840bd50d9e0. [Toolkit issues](toolkit-issues.md) NES-01 confirmed controller protocol mismatch, buttons array workaround, no blocker or new finding. Commentary should review the two splits and adjacent resource descriptions before editorial audit.

* R2-buffer, AxROM [8,9,10,11]. Page zero record $A9F3 selects slot 4 at $AA16 with high bit set and final byte $03. Assuming bone gate and continued refills, $F0DA points to $F106. The first 21 rows use 525 literals and 27 runs. Final 08 00 at $FD45 consumes 47 outputs of a possible 256, overlapping the following stream's header and initial literal. RefillVideoBuffer clears RepeatLeft on record change, so the remaining 209 do not carry. $F10B loads $FD44 for nine rows to PPU $0B00. Markers 01/08, nine runs and 220 literals reach output 256. The final row is 32 literal FFs, CPU $FE34–53, file $17E44–63, new 689. Separator 637 resumes at $FE54.
* R2-ending, AxROM [12,13,14,15]. BuildEnding calls LoadSceneTiles with $26. $FF33 selects $FF35, 26 groups to PPU $1800 from $FCB4. Markers 06/08, twenty runs and 297 literals reach output 400. Last 16 literals complete 416, CPU $FE07–16, file $1FE17–26, new 690. Separator 669 resumes at $FE17.
* Both descriptors followed by zero. No repeats pending after either final literal. Both suffixes uniform through $FE9E, no conflicting entry or other supported consumer from [review](redirect/r2/report.md). Original placement intent unknown. Reopen on contrary read or entry evidence.

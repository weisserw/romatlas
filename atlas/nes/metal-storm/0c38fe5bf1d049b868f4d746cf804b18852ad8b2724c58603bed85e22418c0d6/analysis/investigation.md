# Investigation ledger

The first pass left two short intervals open. [Pass-002](pass-002-verification.json) incorporates both after independent review. See the [final redirect](redirect/r2-check/handoff.md) for the remaining interpretation limits.

## Round 1 • pass-001 • Incomplete

ROM classification: 100.00% (393226 / 393232 bytes classified; 6 bytes unknown).

44803 code and 348423 non-code bytes across 1107 evidenced regions. Physical offsets include header. Execution covers 5,695 distinct PRG opcode locations (12,357 instruction bytes), including 4,262 naturally fetched locations (9,233 bytes). Map provenance separates the 3,124 additional bytes observed under RAM edits. No claim of natural reachability for these or static-only routines. Full editorial review pending.

|Physical bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5894|2298|8192|0|
|PRG 1|7434|758|8192|0|
|PRG 2|2254|5938|8192|0|
|PRG 3|862|7330|8192|0|
|PRG 4|5527|2665|8192|0|
|PRG 5|3641|4551|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|4010|4182|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|3222|4970|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|2204|5988|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|3913|4279|8192|0|
|PRG 15|5842|2344|8186|6|
|CHR 0–31 each|0|8192|8192|0|

No incoming lead IDs. [Scenarios](scenarios.json) records real controller routes, stage initializer and ending experiments. [Instruction origins](instruction-origins.json) gives the first supporting path per physical instruction in decimal (integer predecessor or named root). [Candidate inspection](candidate-gaps.txt) records half-open non-code candidates, head/tail, reference counts and first indexed bases before role subdivision. Reproduce the review with survey.py and map1.py without the save flag. [Toolkit finding NES-01](toolkit-issues.md) covers the input schema mismatch.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal map.validate and portable validation passed, [map](../maps/pass-001.json) SHA-256 3f9f44f095d5ec3b985dfe759cf983efacf15725a76589b3ec5a2f4cdd4bc5d3. [Assembly](../generated/pass-001/game.asm) retains raw emission for both unresolved spans.

Redirect should review $1E699–$1E69B (PRG 15, $E689 JMP $E546 beside a preceding unconditional transfer) and $1FFED–$1FFEF (PRG 15, $FFDD JMP ($FFFE) immediately before padded cartridge title). Both have plausible entry contracts but their short length and absent direct dispatch edge leave residual code-versus-data uncertainty. Check parallel object cleanup exits and the cartridge trailer convention, respectively. Reusing nearby branch and metadata structure is more promising than replaying stages. The two uncovered intervals alone explain the rounding to 100.00%.

### Structural basis and limits

Reset/NMI/IRQ words in PRG 15 match the startup PC, NMI save/RTI path and shared reset/IRQ initialization. Static analysis.discover_context on $1FC10/$FC00 with [0,1,14,15], budget 100, use_observed false stopped after 29 candidates at mapper initialization. The local traversal (survey.py) uses the configured toolkit project's opcode names and lengths plus observed contexts. $D783 programs MMC3 slots 6/7 with doubled $3A and successor, preserving 14,15. $D75B saves and restores the pair around $D767 calls through $8010. Switchable code uses [2n,2n+1,14,15], fixed code [null,null,14,15] so no unrelated pair is asserted. Full actual fetch contexts remain in scenario JSON. No extrapolation from fixed code to an unidentified switchable target. Check $9FFE JMP $FF39 crossing slots 0 and 1 in the bank-service wrapper series.

The FD56 nested mode tables, script opcode handlers (F0–FF), entity slot and stage-indexed handlers match their dispatch contracts, with body checks for expected slot writes, script pointer advances, mode transitions, service returns or tails to common logic. $80A8 in PRG 2 dispatches native ending handlers via $83CF, separate from interpreted resources. The $AB6B and $ABCD vector areas are adjoining dispatch slices. $D7DA indexes six PPU queue operations. Complementary branches at $EBF1/$EBF3 and nonzero constant paths before file $A87E and $E9C3 prevent linear traversal into indexed records. No overlapping accepted starts or anomalous opcode paths. Adjacent routine roots in survey.py include paired actor setup or scrolling paths, short copy loops, fallback control branches and repeated bank wrappers with coherent X saves, selectors, tail transfers or returns. These are static contracts only.

Candidate-gaps inspection checked indexed references and boundaries, repeated address and mask sequences, sprite quadruples, four-byte colors, note streams and scripted screen data. Large bank prefixes in pairs 6/7, 8/9, 10/11 and 12/13 contain dense repeated low-cardinality patterns, offsets, aligned index words, blank runs and tile groupings. check.py screened long legal instruction strings separately. Runs within these data areas follow the same repeated byte/word motifs, unlike actual dispatch code and helpers recovered in mixed banks. Generic Data deliberately makes no single-format claim for mixed resources. CHR Image covers the cartridge-defined pattern backing, without asserting use of each tile. Source commentary should refine semantics, check for overlooked short native entries within mixed resources and review all current output.

## Redirect 1 • r1-fixed from pass-001

[Handoff](redirect/r1-fixed/handoff.md) and [evidence](redirect/r1-fixed/results.txt). Exact internal complement unchanged, 393226/393232 classified. Added [R1-contact and R1-vector](leads.json) as ready Static Code proposals, file $1E699–1E69B / CPU $E689 and $1FFED–1FFEF / CPU $FFDD, both bank 15. Six proposed, zero accepted here. Compared paired damage paths and exact duplicate exits, verified title and checksum boundaries independently of vector mechanics. Also established fixed sprite definitions, demo address ceiling and pair 3 crossing. Screened data transfers, service preconditions and biased references. No further plausible structural target identified. No new execution claims. [NES-01](toolkit-issues.md) remains one nonblocking confirmed issue. Next phase is independent disassembly review.

## Round 2 • pass-002 • Structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

All 1,109 internal regions have evidence and cover the image exactly once. 44,809 code and 348,423 non-code bytes. Both [leads](leads.json) verified as Static in PRG 15 with [null,null,14,15]. The two new roots supplement the unchanged pass-001 instruction origins. [Review script](pass2.py) checks the original pass-001 state, the fixed contracts and both decoded instructions. No gameplay rerun. [Prior scenarios](scenarios.json) cover ordinary play, password entry and gravity reversal, plus artificial later-stage, boss and ending visits. Further credits or expert play has no identified connection to either entry. Fetch counts remain 5,695 locations / 12,357 bytes, including 4,262 locations / 9,233 bytes in ordinary play and 3,124 additional bytes after edits.

|Physical bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5894|2298|8192|0|
|PRG 1|7434|758|8192|0|
|PRG 2|2254|5938|8192|0|
|PRG 3|862|7330|8192|0|
|PRG 4|5527|2665|8192|0|
|PRG 5|3641|4551|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|4010|4182|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|3222|4970|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|2204|5988|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|3913|4279|8192|0|
|PRG 15|5848|2344|8192|0|
|CHR 0–31 each|0|8192|8192|0|

R1-contact at file $1E699–$1E69B joins $E546 via JMP from $E689. R1-vector at $1FFED–$1FFEF jumps indirectly from $FFDD through $FFFE to $FC00. Natural entry remains unknown for both. [Redirect evidence](redirect/r1-fixed/handoff.md) also supports refined data descriptions at $0FF14, $1C010 and $20000. Existing classifications and execution provenance preserved.

Internal map.validate passed, analysis.unknown returned zero and exported [map](../maps/pass-002.json) validated. [Verification](pass-002-verification.json) confirmed a byte-identical [rebuild](../generated/pass-002/game.asm). Map SHA-256 c99dc7abe0f11e01b727485bd52f841ce22fce8eaadc76d1a05680f908ab1681. [NES-01](toolkit-issues.md) remains one nonblocking input documentation issue. No new findings. Final completion awaits full current-source commentary, editorial audit and verification.

### Independent structural review and commentary handoff

* R1-contact, ID 1108. Confirmed the $E65E BPL lands at $E68C, and the $E686 unconditional jump prevents fallthrough. The isolated triple could be a tag and word, but the word lands precisely at the saved X reload after projectile removal. A separate $E69B reload and $E6B5 tail enter two bytes later. $E57C and $E68C match for all 15 bytes, restoring Y/X from $61/$60 or stepping back $0749 and $5F before $E36C. With sweep state and a return address, $E546 handles cooldown, immunity or a health decrement and optional balanced $E6B8 call. The response array starts after the effect RTS at $E6D4. No competing reader or repeated data layout. Use RejoinContactDamage without asserting a caller.
* R1-vector, ID 1109. Confirmed the 89-byte FF gap after $FF81, 16-byte padded title and big-endian sums $78F5 over PRG except $20000–20001 and $FA61 over CHR. This fixes the header independently of the instruction. A tag within padding would have to align exactly to encode the last complete vector word, with no series or consumer. $FFFE/F resolves without page wrap to the reset entry that disables interrupts and assigns SP before any call. The indirect jump terminates exactly at the title and needs no switchable bank. Use JumpThroughIrqVector without implying IRQ enters the stub.
* Neither entry has a literal PRG address or established ordinary route. No classification retry warranted absent contradictory evidence. For commentary update both former unresolved spans and check the [redirect handoff](redirect/r1-fixed/handoff.md) for biased array accesses, service stack assumptions, and data roles. Verified the $BF04,X reader and $BEF1/$C786 size and pointer fields independently. Preserve the distinction between indexable bytes and actual demo playback. Keep $C000–$C87C as mixed sprite data without an exact per-frame schema. No earlier commentary files edited.

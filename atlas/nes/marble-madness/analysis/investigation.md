# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · disassembly · pass-001

No incoming lead IDs. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both byte-identical. [Counts by bank and unknown complement](r1/counts.txt), [scenarios](scenarios.json), [game identity and guide hypotheses](gameplay.md).

### Evidence accepted

* Each page p is one 32 KiB AxROM view with effective 8 KiB slots 4p through 4p+3 and physical offset 16 + 32768p + CPU − $8000. Header accounts for another 16 bytes. All four vector triples agree. Reset forces page 0 then $81FC. NMI either selects page 0 for $850B or page 3 for audio at $A5AC and restores the shadow bank. $FF69 saves the page and combines Y with the nametable bit, calls via $FF84 using $0F and high byte $10=$80, then restores the mapping. This explains the consecutive three-byte JMP gateways at $8000 on pages 1–3 and their distinct target families. Mirrored jump-over slots are padded with NOPs. $FFF7 is a replicated JMP through the reset vector, structurally inferred only.
* [Graph](r1/graph.py) and [pre-annotation report](r1/frontier.txt) record the bounded static discovery, physical samples and extension using analysis.decode. 3182 candidates, 1977 references, discovery budget 30000 not exhausted. Indirect diagnostics lead to indexed pointer consumers. Direct continuations rely on ordinary returns in the same page, including page-restoring bank calls. Mapper stores stop the walk. Explicit page 0 resumptions follow writes of $00 or $10. No successor through RAM inferred. $8829 on page 1 and $A18B on page 0 have guaranteed taken branches from preserved immediate Z/N flags. The graph excluded the apparent fallthroughs into data. The only overlapping starts are the deliberate BIT operand entry idioms at page 2 $BB95-$BB9C. Dispatch to $BB98 or $BB9B supplies alternate immediate values before $BB9D. A single physical decode retains both bytes of each overlapping immediate without double counting.
* Dispatch families are constrained by paired low/high indexed reads, indirect calls and handler-specific register use, shared exits and adjacent boundaries. Page 0 $8523 selects ten frame routines. $FE30 and $9F45 select parallel vectors with the same empty slot. $9304 selects six course setup handlers. $B274 indexes word handlers by $0428,X, with repeated velocity logic. $B563 uses nonzero $0408,X and offsets its table by two, object routines recover X via $3C. Page 1 $81C2 dispatches masked tile values to repeated handlers, page 3 $A69E preserves the sound channel around command indexing. No assumption all indices are live. Page 0 $94DB, $A3DE, $C09B and $FC45 have independent player-index, conditional PPU update, borrowed coordinate subtraction and shared PPU enable contracts detailed in the map. Natural reachability unresolved for static-only code.
* [Reference and instruction-run review](r1/data-review.txt) predates those four small routine additions. [Annotation rules](r1/apply.py) and the frozen map retain final decisions. The review screened gaps for long plausible instruction sequences, checked strong short load/store signatures, nearby reads, terminal boundaries, repeated marks, addresses, tile motifs, masks, streams and glyph strings. Runs such as repeated $A5, steadily increasing bytes or branches into unrelated rows are poor code candidates. Direct data reads support the small groups. Broad runs of tagged records and repeated tile or bit patterns support non-code between independently established routines without implying one uniform format. The page 1 $CBAD template is copied by $9EB1 for exactly $5D bytes, then patched for execution in RAM. ROM storage is data. Observed $0700 and $0728 remain RAM.
* [Coverage](r1/counts.txt) uses only saved analysis.coverage ROM starts. All 5697 unique sampled starts land in Code, 3806 naturally and 1891 only after edits. Mixed stretches are Static and identify exact sampled counts, fully sampled stretches Observed. Per-start scenario and hit evidence are in the JSON files linked by [scenarios](scenarios.json). Zero detail capacity intentionally discarded individual trace events, aggregate_dropped=0 in completed logs. Segment frame counters met budgets. No edits to input, no register injection. Initial long trace and secondary unpatched-player runs stopped early, no partial observations were merged. Same-build clean [a2](r1/a2.snap), natural [race0](r1/race0.snap) and artificial [active5](r1/active5.snap) are reusable via snapshot.import, trace.clear and input reassertion. Scripts used scratch names during capture, use durable paths on resume.
* $92CB clears RAM through $FBB3 before $92D6 loads the course. Editing $34 alone showed correct layouts but skipped the active player. $93FB requires $8D on later courses. $A38A resets time on the first two races, so Beginner needed a later timer edit. $A24E governs the bonus. $A02E advances past course 5 into $F4F2. Representative active play, timeout, pause/resume, results and their gains are recorded. Additional repetitive steering has no evident connection to the residuals.

### Open for commentary and redirect

Seven physical intervals remain. Inspect the preceding branch and return contracts, potential split address or selector use and adjacent data layouts. These are local uncertainties, not a terminal rejection.

* 00D75–00D76, page 0 $8D65, SEC/RTS between an unconditional transfer and row update. Another carry exit exists at $8CA2. Check whether a carry-result contract distinguishes this possible alternate exit. The apparent raw word at $9A1B straddles instructions.
* 023E5–023E6, page 0 $A3D5, $14 $2C after a tail jump and before a separate bank call. No proven read. Compare neighboring selector pairs.
* 03A51, 04129 and 07E51, page 0 $BA41, $C119 and $FE41. Single RTS encodings after tail jumps or indirect dispatch. No direct edges established. Check handlers and default exits separately, including overlap with adjacent vectors.
* 0D0D7–0D0D8, page 1 $D0C7, $00 $60 between an RTS and the six $D0C9 stage bases. Check the preceding coordinate arithmetic and potential constant pairs.
* 1ABAA–1ABAB, page 3 $AB9A, $78 $10 between RTS and $AB9C bank entry. Examine the adjacent transfer parameters and split-field use. No complete standalone instruction path shown.

No toolkit issues found. See [report](toolkit-issues.md).

## Round 1 · commentary

**C1-A · physical $1ABAA–$1ABAB, page three, CPU $AB9A–$AB9B, slots 12–15.** Check a two-byte horizontal displacement table. The page-zero update vector at $9F56 has 18 slots. Its last two point to TickPlayerAward ($9F7A) and the parallel video table agrees on the domain. The award handler masks the low bit for player selection and reaches $A247, the $06 entry on page three. That entry jumps to $AB9C. The path compares X = $48 with $10, loads Y from $AB8A,X on the upper arm and distinguishes equality from the next variant. The resulting Y is saved as the amount added to the template sprite X positions. For $10/$11 this addresses exactly $78/$10 immediately before the function. Check the two placements against the template at $D909 and the branch that changes attributes for the second variant. This is a static consumer argument, independent of a live overlay selection. See [source](../commentary/source/game.asm) lines 3602–3670, 4082, 17905–17998.

The other six gaps have no comparable absolute indexed read within a byte's positive displacement except biases into short, unrelated tables. The source notes preserve the alternate carry exit, possible return boundaries and two unresolved pairs. Check alternate entry and split-pointer conventions separately. $D0C9 is the start of six placement bases, followed by split X and Y arrays with a carry-dependent second page. The preceding Y conversion already returns at $D0C6. No classification was changed.

## Round 1 · redirect

[Pass-001 review](redirect/r1-boundaries/review.md) supplies the seven-gap ledger, alternative tests and four [proposals](leads.json). [Two-player variants](scenarios.json) tested on independently restored state. No classification changes.

## Round 2 · disassembly · pass-002 · incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

[Map](../maps/pass-002.json) · [verification](pass-002-verification.json) · [generated source](../generated/pass-002/game.asm) · [internal totals](r2/counts.txt). Restored pass-001, retained all 303 earlier regions, added seven Static bytes, validated and checked state against export. Byte-identical checkpoint. 307 evidence-bearing regions, 69 labels, 26280 code and 104804 noncode including the 16-byte header. The displayed percentage rounds up.

[Per-bank counts](r2/counts.txt) · [review script](r2/review.py) · [results](r2/review.log) · [original survey](redirect/r1-boundaries/survey.log) · [staging](redirect/r1-boundaries/positions.log). Run PYTHONPATH=analysis/r1 python3 analysis/r2/review.py to check without applying. All four [leads](leads.json) verified structurally. No retries warranted absent contrary evidence.

* **R1-A** Page 3 $AB9A–9B, slots 12–15. Opposite player OR $10 reaches $48 through SelectOverlay. Both 18-word lists and $ABAB bound the biased read. Rows 4–7 from $D909 with Y+8, style 2/3 and X+$78/$10 match all eight saved staging records across the two variants. Data PlayerAwardXOffsets.

* **R1-B** Page 0 $FE41, slots 0–3. Both JSR dispatches leave a valid return stack. Exactly 16 bytes through the return agree with $B289 after normalizing only the two vector operands to table-relative offsets. The BMI in the surface version independently selects this exit. Static Code TransferOverlayReturn. No claim of a live edge.

* **R1-C** Page 0 $A3D5–D6, slots 0–3. JMP $FC12 and LDA #3 bound a unique pair. Course and doubled course selectors exclude the distant reads. $14 needs an unprecedented unofficial NOP. BIT $03A9 would swallow the slot load with no counterpart supplying an alternative slot as in the page 2 overlap. Generic Data, purpose unclear.

* **R1-D** Page 1 $D0C7–C8, slots 4–7. Both axis conversions finish with high-byte stores and RTS. BRK returns via $FFC3 RTI into the six bases read at $D0C9. A separate $D0C8 exit would be the only isolated RTS between noncode blocks, without a corresponding vector, branch or dispatcher pattern. The 29 other $00 $60 pairs in this page occur within data, largely graphics, so they establish no specific format here. Generic Data.

Connected review found the selector producer, both lists, gateway, template, terrain bases and surrounding handlers already mapped. Reused [six races through final tally and both artificial award variants](scenarios.json). No additional sampled coverage. The upper path stages four sprites, lower up to eight. Update the reading copy in commentary.

Page 0 slots 0–3 still have $00D75–76 ($8D65–66), $03A51 ($BA41) and $04129 ($C119). Rechecked [redirect findings](redirect/r1-boundaries/review.md) against RejectPatch through CommitPatchCursor, SelectFixedEffect and SkipSteering. The actual patch success return inherits unrelated comparisons. Neither tail JMP supplies a relocated dispatcher counterpart, and the repeated LDA #1 before the steering jump does not constrain what follows it. SEC/RTS and two separate RTS encodings remain plausible, as do short constants. An independent shared exit layout or carry consumer would discriminate. No new gameplay trigger or useful forced-entry test identified. No toolkit issues found in [report](toolkit-issues.md).

## Round 2 · commentary

C1-A closed. [Current uncertainties](../commentary/uncertainties.md) retain the three page-zero gaps. No new selector, reference or carry contract emerged in the dependency review. The static dispatch analogy uses the relocated table operands and a corresponding branch-selected exit. A lone RTS after an unrelated tail jump lacks that evidence. Reuse the [prior alternatives](redirect/r1-boundaries/review.md) for redirect.

### Round 2 · redirect

[Exact pass-002 complement, placement comparisons and competing interpretations](redirect/r2-spans/review.md). R2-A proposes only the internal racer return at $C119. The row-loop pair and the fixed-effect boundary still lack discriminating structure.


## Round 3 · disassembly · pass-003 · incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

[Checkpoint map](../maps/pass-003.json) · [verification](pass-003-verification.json) · [source](../generated/pass-003/game.asm) · [internal counts](r3/counts.txt). Restored pass-002 and preserved all 307 existing annotations. Validated, saved and exported matching maps. Byte-identical rebuild. 308 evidence-bearing regions, 70 labels, 26281 code and 104804 noncode bytes including the header. Percentage rounds up.

8 KiB bank | code | noncode | classified | unknown
---|---:|---:|---:|---:
0 | 4610 | 3580 | 8190 | 2
1 | 5292 | 2899 | 8191 | 1
2 | 2345 | 5847 | 8192 | 0
3 | 4293 | 3899 | 8192 | 0
4 | 1254 | 6938 | 8192 | 0
5 | 319 | 7873 | 8192 | 0
6 | 1689 | 6503 | 8192 | 0
7 | 72 | 8120 | 8192 | 0
8 | 706 | 7486 | 8192 | 0
9 | 1505 | 6687 | 8192 | 0
10 | 146 | 8046 | 8192 | 0
11 | 1562 | 6630 | 8192 | 0
12 | 293 | 7899 | 8192 | 0
13 | 1982 | 6210 | 8192 | 0
14 | 138 | 8054 | 8192 | 0
15 | 75 | 8117 | 8192 | 0

[R2-A](leads.json) verified as Static Code at file $04129, bank 2, page 0 $C119, slots [0,1,2,3]. [Independent review](r3/review.log) confirms type 1 stack and same-handler exits on both sides. No entry claimed. Reused [scenarios](scenarios.json) through all six races, terminal tally and both artificial award variants. No new runs. Prior 5697 sampled starts remain in Code, 3806 natural and 1891 artificial only. Neither competition nor forced opcode entry tests the remaining structural alternatives. Preserve commentary for migration and explain the inferred return.

Page 0 $00D75–76 ($8D65–66) and $03A51 ($BA41) remain ambiguous. [Redirect comparisons](redirect/r2-spans/review.md). No toolkit issues found in [report](toolkit-issues.md).

[Check script](r3/review.py) runs with PYTHONPATH=analysis/r1 from workspace root. The earlier comparison treated $C119 as a boundary between handlers. The $B6D1 word selects $C120 through JSR $B6CC at $B57C and indirect JMP, preserving return to slot restoration. $C123/$C12B go backward to $C11D/$C11A. After the balanced $B451 call, five branches cross the byte to $C112/$C116. These are three related tail exits. Page 1 $8771 and page 3 $A2EB independently show selectable single returns in the same JMP/RTS/JMP arrangement. The four nonreturn controls at $A83F, $E1B2, page 1 $8165 and $81B1 all modify a register or pop before continuing. Another INY between jumps at page 3 $A6E6 has command vector $A6B7 and advances the stream. None resembles isolated data. Unlike the indexed six bytes at $A7CF the candidate is a one-byte terminal inside the same exit group, beyond the masked and shifted frame selectors (prior [survey](redirect/r1-boundaries/survey.log)). Combined evidence favors a return over an orphan constant. No incoming branch inferred. The related targets and data are already classified.

The fixed effects at $BA32/$BA36 converge on a frame enqueue. Vector $14 starts a separate routine after $BA41 and $15 is null. The patch row paths around $8D65–66 rejoin to count rows or commit X. A carry exit there would bypass that store after charging rows. No matching embedded exit group or specific data read for either case. Retain the [prior rejection review](redirect/r2-spans/review.md) unless a new role or control contract discriminates.

## Round 4 · disassembly · pass-004 · incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

The percentage rounds up. [Map](../maps/pass-004.json) · [verification](pass-004-verification.json) · [generated assembly](../generated/pass-004/game.asm) · [internal counts](r4/counts.txt). Restored pass-003 and preserved all 308 earlier regions. Validated, saved and exported matching maps. Byte-identical rebuild. 309 evidence-bearing regions, 71 labels, 26283 Code and 104804 noncode bytes including the header.

8 KiB bank | code | noncode | classified | unknown
---|---:|---:|---:|---:
0 | 4612 | 3580 | 8192 | 0
1 | 5292 | 2899 | 8191 | 1
2 | 2345 | 5847 | 8192 | 0
3 | 4293 | 3899 | 8192 | 0
4 | 1254 | 6938 | 8192 | 0
5 | 319 | 7873 | 8192 | 0
6 | 1689 | 6503 | 8192 | 0
7 | 72 | 8120 | 8192 | 0
8 | 706 | 7486 | 8192 | 0
9 | 1505 | 6687 | 8192 | 0
10 | 146 | 8046 | 8192 | 0
11 | 1562 | 6630 | 8192 | 0
12 | 293 | 7899 | 8192 | 0
13 | 1982 | 6210 | 8192 | 0
14 | 138 | 8054 | 8192 | 0
15 | 75 | 8117 | 8192 | 0

[R3-A](leads.json) verified as Static Code at file $00D75–76, bank 0, page 0 $8D65–66, slots [0,1,2,3]. [Independent check](r4/review.log) supports PatchCarrySetReturn. Explain this isolated exit in commentary without inferring an executing edge or success predicate. File $03A51, bank 1, page 0 $BA41 remains ambiguous.

Reused [scenarios](scenarios.json) through six races, final tally and both award variants. No new execution. All 5697 saved ROM starts remain in Code, 3806 natural and 1891 artificial only. Full competition has no known connection to these fixed jumps. No separate boss or credits milestone identified. No toolkit issues found in [report](toolkit-issues.md).

[Review script](r4/review.py) runs with PYTHONPATH=analysis/r1. Forward paths from branch forks across 12424 canonical pass-003 starts reproduce the [reverse census](redirect/r3-exits/compare.log). Eight SEC/RTS and eight of ten CLC/RTS have an opposite partner. $F8B1's other path preserves TestObjectContact carry across LDX. The remaining $8CA2 rejection matches the isolated inverse pair inside its own routine. $8D62 JMP and $8D5E BEQ to $8D67 bound it precisely. Both $8D9A and $8D9F loop to $8D41 with zero net stack displacement, modeling calls as balanced. Only $8CA3 and $8DA3 actually return from the known graph. $9C is needed for appending another patch but DrainPatchStack starts at StackTop using QueuedRows. The isolated exit skips the cursor store. No safe early termination or live caller inferred.

Pairing, stack and placement together favor code over two orphan constants. Page 1 $E226 repeats the same bytes every $40 in data. No corresponding structure here. $A7CF and $F5F3 have explicit indexed consumers at $A7AF and $F57F. Neither patch byte has a comparable read, including the [101 patch payloads](redirect/r3-exits/review.md). The caller, reads, row paths and drain are already mapped.

At $BA41 the apparent RTS separates distinct handlers, with the $15 vector null. All three neighboring entries exit through $EE1E. No internal exit group, duplicated dispatcher or embedded paired return applies. Prior [contact index exclusions](redirect/r1-boundaries/review.md) leave an orphan constant possible. Reopen for evidence of a corresponding frame-queue stub or a specific data role. Forced entry would only demonstrate RTS behavior.

## Round 5 · disassembly · pass-005

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The pass-004 physical complement was exactly file $03A51 (14929, length 1), PRG bank 1, page 0 $BA41, slots [0,1,2,3]. The user's batch-only exception for at most 10 residual bytes permits this one Manual Data annotation, ID 310, confidence 0, meaning unknown. The [prior review](redirect/r4-queue/review.md) leaves $60 ambiguous between a possible RTS and a constant. No role or reachability inferred. Counts include 131087 structurally supported bytes and one authorized fallback.

All 16 physical PRG banks 0–15 each have 8192 classified and 0 unknown. Bank 1 now has 5292 code and 2900 noncode. Other bank splits match pass-004. Totals are 26283 code and 104805 noncode including the 16-byte header. All six [leads](leads.json) remain verified. No new gameplay or redirect. Saved samples still cover 5697 ROM starts, 3806 natural and 1891 artificial only.

The configured release validated the store and [checkpoint](../maps/pass-005.json). State, export and checkpoint match. All 309 prior regions are unchanged. [Rebuild](pass-005-verification.json) byte-identical. Carry the exception into commentary. [No toolkit issues found](toolkit-issues.md).

# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is initialized workspace, no prior checkpoint or leads.

## Round 1 disassembly • pass-001 • incomplete

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical. map.validate succeeded, internal [state](state.json) and [portable checkpoint](../maps/pass-001.json) saved with [generated source](../generated/pass-001/game.asm). No incoming leads. No attempt supersedes existing work.

ROM classification: 99.98% (65537 / 65552 bytes classified; 15 bytes unknown).
Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 715 | 8186 | 6
PRG1 | 6817 | 1370 | 8187 | 5
PRG2 | 5758 | 2430 | 8188 | 4
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22145 | 43392 | 65537 | 15

816 annotated regions, 816 with evidence, 32 labels. 4319 distinct PRG instruction starts covering 9269 bytes, 300 RAM PCs counted separately. Natural PRG instruction bytes 7486 .
Unknown physical file ranges inclusive 023B–0240, 2834–2836, 31D2–31D2, 3F53–3F53, 530F–5311, 5559–5559

The table uses physical 8 KiB banks. Data includes the header and CHR transfer sources. Instruction coverage counts complete decoded intervals at contextual PRG starts, distinct from structural coverage. Labels and editorial review are preliminary. [Scenarios](scenarios.json) contain replay inputs, release intervals, RAM edits, captures and incremental PRG gains. [Gameplay notes](gameplay.md) distinguish sources from tested routes. Natural single and simultaneous play, pause, artificial completion into level 2, stages 3/5/8/10/11, boss and ending. Further ordinary variants gave diminishing new structure. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no bugs identified, no checkpoint blocker.

Further evidence, overlay contracts and redirect questions in [investigation](investigation.md).

## Round 1 · commentary in progress

Input pass-001. Review all classified source, including CHR upload behavior.

## Round 1 · commentary · pass-001 reviewed

Input pass-001, output [local assembly](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json) and [verification](../commentary/verification.json). All 816 classified regions and six unknown spans received source review, including the 17 CHR transfers. The final rebuild matched the input and the reading copy was refreshed. No pending classified ranges. The editorial gate is reserved for final acceptance. The structural checkpoint is unchanged at 99.98% with 15 unknown bytes.

No incoming lead IDs. Produced [C1-score](../commentary/uncertainties.md) for redirect. The tally overlay copies a sound from the six unknown bytes at physical $023b–0240, with the read continuing into four known code bytes. Cue $2b's indirect pointer and stop discriminate the six-byte stream from its copy length. [Handoff](../commentary/progress.md) records scope and uncertainties.

## Round 1 · redirect underway

Input pass-001 and reviewed commentary. Investigate C1-score and remaining gaps.

## Round 1 redirect · r1-contracts complete · disassembly next

Input pass-001 and reviewed commentary. [Plan](redirect/r1-contracts/plan.md), [results and complement](redirect/r1-contracts/handoff.md), [lead list](leads.json). R1-score proposes 6 Data bytes using the copied event and its stop. R1-row and R1-history propose 3 Code bytes each using local caller contracts plus independent bounds. R1-mover, R1-shake, R1-axis blocked, with a rejection review for file 31D2, 3F53, 5559. No additional gameplay needed to discriminate these claims. Zero accepted by redirect, 15 unknown, counts and execution unchanged. One existing [toolkit missing feature](toolkit-issues.md), NES-01, no bugs or blockers identified.

## Round 2 · disassembly underway

Input pass-001 and r1-contracts. Review R1-score, R1-row, R1-history. Carry the sound table correction to commentary.

## Round 2 disassembly

**Incomplete · pass-002**. Restored pass-001, retained its 816 records exactly and verified three Static additions under MMC1 PRG [0,1,2,3]. No new reachability claims. [Checks](pass2/verify.py), [annotations](pass2/annotate.py), [results](pass2/results.txt), [lead history](leads.json). map.validate passed. [State](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-002.json) identical. [Source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [Internal counts](pass2/report.py) round up despite remaining holes.

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown).

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 721 | 8192 | 0
PRG1 | 6820 | 1370 | 8190 | 2
PRG2 | 5761 | 2430 | 8191 | 1
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22151 | 43398 | 65549 | 3

819 regions with evidence, 35 labels. Unknown file offsets 31D2, 3F53, 5559.

* R1-score verified Data #817 file 023B–0240. CHR +00 copy loop and all ten destination bytes match three edited-route RAM captures even though the later +24 upload has replaced the loop. Cue 2B reads E3 via DBBE. Command 02 consumes one byte before E8 stops, leaving the independent 8231 code intact.
* R1-row verified Code #818 file 2834–2836. A824 completes the three JMPs to row logic before A827’s separate subtraction branch entry. A53B stack with space and A78B prior face state satisfy A5C5, whose pushes match A781 or emit two blanks. A5E4 returns to A7B1 via JMP with stack cursor intact. File 55B8 spans STY and TAY.
* R1-history verified Code #819 file 530F–5311. Carry-clear 9D6D and conditional subtraction close growth over 0..21 step three. D388 comparison maps distance three to one plus carry. Lookup ends D2FE. Before type 5 at D302, D2FF bypasses only D3EC’s gate. X=current slot, Y=owner and valid segment history permit D3F1 wave and motion tests, optional delta at D41C and display flags through RTS.
* R1-mover blocked at B1C2. B1BF tail ends at 89E2.
* R1-shake blocked at BF43. BF40 tail ends at 8208. Compare 9F08 with actual bypasses.
* R1-axis blocked at D549. D548 already handles both arms, unlike E139 with separate tests.

These three isolated $60 bytes each admit RTS or a standalone literal. No other one-byte PRG data region is established. This comparison is affected by selection because ambiguous singletons were deferred. No adjoining table or required return found. See [prior evidence and rejection review](redirect/r1-contracts/handoff.md). Redirect can assess the joint epilogue pattern versus separators, including the scope of comparable bypass paths. Synthetic RTS execution cannot distinguish them.

Reused [gameplay](gameplay.md) and [scenarios](scenarios.json), including edited level clear, later stages, boss and ending. Deferred stages and variants have no identified connection to these transfers. No replay or edits. Coverage unchanged at 4,319 distinct PRG starts spanning 9,269 bytes, 7,486 natural bytes, 300 RAM PCs separate.

Commentary next. Update all three gaps and inventory. Split DB94–DBE5 pointers from DBE6 and DBF3 effects. [Stream boundaries](redirect/r1-contracts/streams.txt) independently checked against subsequent starts, stop bytes and the DD7F–DD8D settings gap. 38 distinct PRG streams, including DD8E onward through DE11. Existing Data covers this. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no identified bugs or blockers. Scratch 8 KiB, 20 GiB free.

## Round 2 · commentary underway

Input pass-002. Preserve round 1, carry reviewed source, update R1-score, R1-row, R1-history and sound streams.

## Round 2 · commentary · pass-002 reviewed

Preserved [round one](round-1/commentary/progress.md). [Handoff](../commentary/progress.md), [review](../commentary/review.json), [verified source](../commentary/source/game.asm), [fresh rebuild](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). Reviewed all 819 classified regions and three unknown notes. No classified source deferred. R1-score, R1-row, R1-history and corrected sound stream boundaries are reflected in source. Redirect next for R1-mover, R1-shake and R1-axis under [remaining questions](../commentary/uncertainties.md). Editorial acceptance pending. No structural or reachability changes. Scratch 8 KiB and 20 GiB free.

## Round 2 · redirect underway

Input pass-002. Test joint epilogue hypothesis across three isolated bytes against competing placement explanations.

## Round 2 · redirect · r2-returns complete, incomplete classification

[Pass-002](../maps/pass-002.json) unchanged, reviewed [source verification](../commentary/verification.json) unchanged. [Plan](redirect/r2-returns/plan.md), [primary checks](redirect/r2-returns/check.txt), [complement and rejection review](redirect/r2-returns/handoff.md), [leads](leads.json). Compared all one-byte inter-instruction gaps, same-target tails, backward bypasses, double returns, alignment and short overlay tails. File 31D2, 3F53, 5559 each $60 in PRG [0,1,2,3] remain ambiguous. No ready lead, zero proposed or accepted. 22,151 Code, 43,398 Data, 3 unknown. No new scenarios or reachability claims. Existing [routes](scenarios.json) include later stages, boss and ending. [Toolkit report](toolkit-issues.md) has one existing missing feature NES-01, no identified bug or blocker. Scratch 8 KiB, disk 20 GiB free. Coordinator review next.

## Round 2 · terminal incomplete handoff

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown).

The rounded percentage includes 22,151 Code and 43,398 Data bytes. [Pass-002](../maps/pass-002.json) remains current. Store and portable map validations passed. [Checkpoint rebuild](pass-002-verification.json) and [final commentary audit](../commentary/audit.json) matched the original. All 822 entries and 1,133 unit fragments passed, including notes on the three unknown bytes. See [editorial findings](../commentary/editorial-audit.md), [reading copy](../commentary/reading-after.asm), [leads](leads.json) and [rejection review](redirect/r2-returns/handoff.md).

I checked the [instruction comparisons](redirect/r2-returns/check.txt), [earlier reference results](redirect/r1-contracts/check.txt) and neighboring source. For R1-mover at file $31D2, the identical merge ending at BE71 is followed by a table, and 89E2 already returns. For R1-shake at $3F53, the matching cue tail at 9F05 has six bypass branches to its return. The actual neighboring branches here go to BF39. Neither comparison rules out a spare return. For R1-axis at $5559, D548 completes both arms and the double $60 sequence occurs at both code/code and code/data boundaries. The group pattern strengthens an RTS hypothesis but discovery already selects gaps following terminators. No shared alignment, consumed data pattern or distinct control contract resolves a singleton. In contrast the two accepted jumps identify specific continuations and state contracts. This judgment requires neither a live caller nor recovery of original layout. Retain three open questions, with no useful revised test currently supported. No new cycle warranted on unchanged evidence.

[Gameplay](scenarios.json) includes later stages, boss and ending through RAM edits. No new execution claim. [NES-01](toolkit-issues.md) remains a nonblocking missing feature, no identified bugs. CHR transfer sources remain Data with RAM listings in the commentary. Archive selection preserves phase handoffs and research plans, omitting only superseded instruction copies. No archive or publication performed.

## Round 3 · disassembly · pass-003

Classification complete under the user's explicit structural proof exception for physical decimal offset/length pairs `[[12754,1],[16211,1],[21849,1]]` only. [Preflight and annotations](pass3/annotate.py) checked this exact complement independently in the loaded store's file, current export and pass-002 before edits. [Prior state](pass3/state-before.json) matches [pass-002](../maps/pass-002.json). All 819 prior records remain unchanged.

MMC1 PRG [0,1,2,3]. Manual generic Data #820 file $31D2 / CPU $B1C2 (R1-mover), #821 $3F53 / $BF43 (R1-shake), #822 $5559 / $D549 (R1-axis). Each is one $60 with unknown meaning, no label and zero confidence in an inferred role. The [prior review](redirect/r2-returns/handoff.md) found the first two tails return elsewhere and the third helper already returns on both paths. A spare RTS and a standalone byte remain indistinguishable. The exception settles classification only. [Lead history](leads.json) remains blocked on those interpretations pending independent evidence. No new gameplay or reachability claim. [Coverage](scenarios.json) remains 4,319 PRG starts spanning 9,269 bytes, 7,486 natural bytes and 300 separate RAM PCs.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 721 | 8192 | 0
PRG1 | 6820 | 1372 | 8192 | 0
PRG2 | 5761 | 2431 | 8192 | 0
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22151 | 43401 | 65552 | 0

822 annotated regions, 35 labels.

[Store](state.json) validated before edits, after annotation and after reload. [Counts](pass3/report.py) checked equality with [export](../maps/current.json) and [pass-003](../maps/pass-003.json). Portable validation passed. [Fresh source](../generated/pass-003/game.asm) rebuilt [byte-identically](pass-003-verification.json), also checked with cmp. [Toolkit report](toolkit-issues.md) retains one missing feature NES-01, no known bugs or blockers. Scratch 8 KiB, 20 GiB free. Commentary next for pass-003, including the three explicit exceptions. Editorial acceptance pending.

## Round 3 · pass-003 · commentary and editorial acceptance complete

[Prior tree](round-2/commentary/progress.md) preserved. [Handoff](../commentary/progress.md), [editorial review](../commentary/editorial-audit.md), [strict audit](../commentary/audit.json), [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). All 822 regions and 1,133 fragments reviewed, no deferred ranges. Fresh rebuild byte-identical. Mover variants and two branch targets now use descriptive symbols. The [three exceptions](../commentary/uncertainties.md) retain unresolved meanings and reachability. No map or gameplay changes. No new toolkit issue or blocker. Coordinator review next.

## Round 3 · redirect closure · pass-003

Checked [pass-003](../maps/pass-003.json) against pass-002 and the [commentary handoff](../commentary/progress.md). All 819 prior records match. Only Manual Data #820–822 were added, closing the exact three one-byte gaps. Coverage is contiguous across 65,552 bytes with zero unknown and no deferred source.

[Lead history](leads.json) unchanged. R1-score, R1-row and R1-history remain verified. The [round 2 rejection review](redirect/r2-returns/handoff.md) still applies to R1-mover ($31D2), R1-shake ($3F53) and R1-axis ($5559). The first two tails return elsewhere and both coordinate paths already return. The exceptions settle classification only. [Meaning and reachability](../commentary/uncertainties.md) remain unresolved without independent evidence distinguishing spare returns from standalone bytes.

No added, updated or ready leads. Zero bytes proposed or accepted during redirect. No new experiments or gameplay claims. No further classification cycle indicated. Coordinator review next.

## Round 3 · terminal handoff · pass-003 accepted with three Manual exceptions

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Structural evidence covers 65,549 bytes (22,151 Code and 43,398 Data). The user authorized generic Manual Data for exactly [[12754,1],[16211,1],[21849,1]] in decimal physical file offsets and lengths. These three $60 bytes bring mapped Data to 43,401. The [rejection review](redirect/r2-returns/handoff.md) remains valid. No new evidence distinguishes a return instruction from a standalone literal. Meaning and reachability remain open. No ready [lead](leads.json) or pending phase remains.

The validated store, portable map, [checkpoint](../maps/pass-003.json) and frozen commentary inputs match. [Checkpoint rebuild](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) both matched the unchanged ROM. The [review](../commentary/review.json) covers all 822 regions and 1,133 fragments. See [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [editorial findings](../commentary/editorial-audit.md) and [limits](../commentary/uncertainties.md). NES-01 remains a nonblocking [missing feature](toolkit-issues.md).

[Archive options](../archive-options.json) preserve the exception and game profile. Checked all 28 Markdown files against the toolkit selection rules. Twelve additional results and handoffs selected, six superseded instruction copies omitted. No archive, cleanup or publication performed. Scratch 8 KiB, 20 GiB free.

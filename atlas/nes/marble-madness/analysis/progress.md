# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is the initialized store, no prior checkpoint or phase handoff. No incoming leads.

### Round 1 disassembly handoff · incomplete

ROM classification: 99.99% (131077 / 131088 bytes classified; 11 bytes unknown).

Verified [baseline](baseline-verification.json) once, restored the empty store, then validated, saved and exported [pass-001](../maps/pass-001.json). [Verification](pass-001-verification.json) confirms the [assembly](../generated/pass-001/game.asm) rebuilt byte-identically to input SHA-256 e9d16ef89312839afb8df4dc834e77d7eb4b3e468ff6db4b03a41d6156b4ec9b. Internal and exported maps matched. 303 evidence-bearing regions with 67 initial labels. Code 26279 bytes, noncode 104798 including 16-byte header. Commentary and editorial review pending.

8 KiB bank | code | noncode | classified | unknown
---|---:|---:|---:|---:
0 | 4610 | 3580 | 8190 | 2
1 | 5292 | 2897 | 8189 | 3
2 | 2344 | 5847 | 8191 | 1
3 | 4292 | 3899 | 8191 | 1
4 | 1254 | 6938 | 8192 | 0
5 | 319 | 7873 | 8192 | 0
6 | 1689 | 6501 | 8190 | 2
7 | 72 | 8120 | 8192 | 0
8 | 706 | 7486 | 8192 | 0
9 | 1505 | 6687 | 8192 | 0
10 | 146 | 8046 | 8192 | 0
11 | 1562 | 6630 | 8192 | 0
12 | 293 | 7899 | 8192 | 0
13 | 1982 | 6208 | 8190 | 2
14 | 138 | 8054 | 8192 | 0
15 | 75 | 8117 | 8192 | 0

[Investigation and seven residuals](investigation.md) | [physical totals and sample gains](r1/counts.txt) | [routes](scenarios.json) | [gameplay](gameplay.md). No incoming leads. Verified reset/NMI, bank and game dispatch, object and audio handlers, RAM template, pattern runs, screen data and text. 5697 sampled ROM opcode starts, 3806 natural and 1891 artificial-only. Natural title, controls, Practice and pause. Later course visits, timeout and final score used RAM edits. Redirect should inspect isolated possible return paths and short constants. No toolkit issues found in [report](toolkit-issues.md).

### Round 1 · commentary in progress

Input pass-001, byte-identical. No lead IDs consumed or produced. See [disassembly handoff](investigation.md).

### Round 1 · commentary handoff

Pass-001 maps unchanged. All 310 ranges and 838 units reviewed, including seven explained unknowns. [Source and scope](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [verification](r1/commentary-verification.json), [C1-A](investigation.md#round-1--commentary). The source rebuilt byte-identically. No additional runtime experiments or coverage claims. Classification remains 26279 code, 104798 noncode and 11 unknown bytes. Redirect should evaluate the player-award displacement pair and the other residuals. Final editorial audit pending. No toolkit issues found in the [report](toolkit-issues.md).

### Round 1 · redirect in progress

Input pass-001 and verified round 1 commentary, question C1-A and six further gaps.

### Round 1 · redirect handoff

Input pass-001, verified commentary. [Review and exact complement](redirect/r1-boundaries/review.md) and [ready leads R1-A through R1-D](leads.json). Paired award selector tests, dispatch template comparison, alternative decode and index constraints support seven proposed bytes, zero accepted here. Current 11 unknown, including four without proposals at page 0 $8D65–66, $BA41 and $C119. [Scenarios](scenarios.json) adds two artificial award variants, separate from checkpoint coverage. Return batch to disassembly. No toolkit issues found in [report](toolkit-issues.md).

## Round 2 · disassembly in progress

Input pass-001 and ready R1-A through R1-D. Preserve the round 1 commentary for migration.

## Round 2 · disassembly · pass-002 · incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

[Map](../maps/pass-002.json) · [verification](pass-002-verification.json) · [generated source](../generated/pass-002/game.asm) · [internal totals](r2/counts.txt). Restored pass-001, retained all 303 earlier regions, added seven Static bytes, validated and checked state against export. Byte-identical checkpoint. 307 evidence-bearing regions, 69 labels, 26280 code and 104804 noncode including the 16-byte header. The displayed percentage rounds up.

8 KiB bank | code | noncode | classified | unknown
---|---:|---:|---:|---:
0 | 4610 | 3580 | 8190 | 2
1 | 5292 | 2899 | 8191 | 1
2 | 2344 | 5847 | 8191 | 1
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

Verified R1-A player displacements, R1-B dispatch return and R1-C/D bounded generic data. [Independent checks](r2/review.log) and [ledger](investigation.md). No new gameplay runs. Reused [scenarios](scenarios.json), 5697 saved ROM starts including 3806 natural and 1891 artificial only. Separate award samples confirm mechanics only. Page 0 $8D65–66, $BA41 and $C119 remain ambiguous. Migrate commentary to pass-002 and clarify the four-sprite upper award path. No toolkit issues found in [report](toolkit-issues.md).

### Round 2 · commentary in progress

Input verified pass-002, R1-A through R1-D accepted. Preserve pass-001 commentary and migrate affected review.

## Round 2 · commentary complete · pass-002

[Handoff](../commentary/progress.md) · [verification](r2/commentary-verification.json) · [reading copy](../commentary/reading-after.asm). Preserved [first commentary](round-1/commentary/). All 310 sections and 838 units reviewed, including three explained gaps totaling four bytes. Rechecked the award producer, shift table, template loop and parallel dispatch return. Byte-identical rebuild. Final audit pending. No new execution or structural changes. No toolkit issues found in [report](toolkit-issues.md).

### Round 2 · redirect in progress

Verified pass-002 commentary handoff, three residual intervals. Reassess proposals only on changed reasoning or evidence.

### Round 2 · redirect handoff

Pass-002 unchanged. [Comparison and rejection review](redirect/r2-spans/review.md) separates the internal racer jump exits from transitions between unrelated handlers. [R2-A](leads.json) proposes one Static byte at $04129 for independent review. Zero accepted here. Four currently unknown, including $00D75–76 and $03A51 with unresolved code/data roles. No new gameplay or execution claims. No toolkit issues found in [report](toolkit-issues.md).

## Round 3 · disassembly in progress

Input pass-002, ready R2-A, remaining comparisons in [redirect review](redirect/r2-spans/review.md).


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

### Round 3 · commentary in progress

Input verified pass-003, R2-A accepted. Preserve pass-002 commentary.

### Round 3 · commentary handoff

[Pass-003 commentary](../commentary/progress.md) complete for current source. All 310 sections and 838 units reviewed, including inferred RacerUpdateReturn. No entry claimed. [Byte-identical verification](r3/commentary-verification.json) and reading refresh succeeded. No toolkit issues found in [report](toolkit-issues.md). Page zero $00D75–76 and $03A51 remain unknown. No new structural lead. Editorial audit pending.

### Round 3 · redirect in progress

Verified pass-003 commentary handoff, two unresolved ranges, no new commentary lead.

### Round 3 · redirect handoff

[Exit comparison](redirect/r3-exits/review.md) on unchanged pass-003 proposed R3-A, two bytes at $00D75–76. Reverse flow comparison connected the unmatched carry-clear exit with a possible complementary return inside the row loop. No success predicate inferred. The independent frame handlers still left $03A51 undecided. No map edits or new execution. No toolkit issues found in the [report](toolkit-issues.md).

## Round 4 · disassembly in progress

Input verified pass-003, R3-A proposed from carry-exit comparison.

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

### Round 4 · commentary in progress

Input verified pass-004, R3-A accepted, one remaining gap. Preserve pass-003 commentary.

### Round 4 · commentary complete

[Pass-004 commentary](../commentary/progress.md) covers 310 sections and 838 units. [Rebuild](r4/commentary-verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. PatchCarrySetReturn at $8D65 is inferred, with no known caller or carry convention. Page 0 $BA41 (file $03A51) remains the only unknown. See [uncertainties](../commentary/uncertainties.md) for redirect. No classified readability gaps. Final audit pending. [No toolkit issues found](toolkit-issues.md).

### Round 4 · redirect in progress

Verified pass-004 commentary handoff, one unresolved byte.

### Round 4 · redirect handoff and coordinator decision

[r4-queue review](redirect/r4-queue/review.md) on unchanged pass-004 produced no new leads or annotations. [Six prior leads](leads.json) verified across rounds. Terminal incomplete after independent rejection review. The only residual is file $03A51, page 0 $BA41 in physical bank 1, effective slots 0–3.

I checked the [transfer census](redirect/r4-queue/check.log) and its script against the [object entries](redirect/r3-exits/compare.log), [local instructions](redirect/r2-spans/comparison.log), [references](redirect/r1-boundaries/survey.log) and the source. $BA32 and $BA36 share the $BA3E tail jump. The next selection starts at $BA42 and jumps at $BA5A. QueueObjectFrame already returns at $EE1E. Only the first of these jumps has the $60 suffix among 31 such transfers. Both JSR continuations do further work. The zero vector for $15 excludes that selector, without excluding a retained stub. There is a valid return stack, but neither the internal cluster at $C119, the replicated dispatch at $FE41 nor the paired flag exits at $8D65 have a counterpart here. Even the similar $BFCD has its own local rejection paths. Standing between independent handlers does not establish an exit.

An isolated constant is unusual. The phase shifted twice cannot index 207, and 219 and 213 are outside the adjacent impulse groups. Those facts rule out the suggested ordinary reads only. Neither a recognizable non-instruction pattern nor a neighboring record identifies this one byte. No narrower interval or discriminating gameplay test remains. Reopen for a supported selector, parallel stub arrangement or reader. No toolkit issues found in the [report](toolkit-issues.md).

### Final editorial acceptance in progress

Input pass-004 and verified round 4 commentary. Preserve the unresolved byte and its explanation.

## Terminal handoff · pass-004 · classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Rounding hides the sole unknown, file $03A51 at page 0 $BA41. [Rejection review](redirect/r4-queue/review.md) and coordinator decision above. Four sequential rounds verified six leads. The final [map](../maps/pass-004.json) has 26283 code bytes and 104804 noncode bytes including the header. Per-bank counts appear above. All 309 classified ranges have evidence. [Execution samples](r4/counts.txt) cover 5697 distinct ROM starts, 3806 natural and 1891 artificial only. [Scenarios](scenarios.json) distinguish later race and ending shortcuts, separate award probes and deferred full two-player competition.

The configured release binary validated the store and current map. Both match the [verified checkpoint](pass-004-verification.json) and frozen commentary inputs. The [final editorial audit](../commentary/audit.json) covers 310 regions and 838 units with no pending review. [Final source](../commentary/source/game.asm) SHA-256 ee35d80ab2f699b2ee021ddf60452a64546f705316e6aaf9e7dded3369174793 supersedes the pre-audit commentary hash. [Verification](../commentary/verification.json) matched the original image byte for byte. [Reading copy](../commentary/reading-after.asm) independently checked against current source. [Uncertainties](../commentary/uncertainties.md) and [lead history](leads.json) remain local. No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) account for 33 Markdown files under the toolkit contract. Four plans and reviews plus six earlier handoff and uncertainty documents are additional selections. Only nine superseded copies of phase instructions are explicitly omitted. The NES profile passed validation against the [game identification](gameplay.md). No archive, publication or cleanup performed. At handoff, 24 GiB free and 50 MiB scratch.

## Round 5 · disassembly · pass-005

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The pass-004 physical complement was exactly file $03A51 (14929, length 1), PRG bank 1, page 0 $BA41, slots [0,1,2,3]. The user's batch-only exception for at most 10 residual bytes permits this one Manual Data annotation, ID 310, confidence 0, meaning unknown. The [prior review](redirect/r4-queue/review.md) leaves $60 ambiguous between a possible RTS and a constant. No role or reachability inferred. Counts include 131087 structurally supported bytes and one authorized fallback.

All 16 physical PRG banks 0–15 each have 8192 classified and 0 unknown. Bank 1 now has 5292 code and 2900 noncode. Other bank splits match pass-004. Totals are 26283 code and 104805 noncode including the 16-byte header. All six [leads](leads.json) remain verified. No new gameplay or redirect. Saved samples still cover 5697 ROM starts, 3806 natural and 1891 artificial only.

The configured release validated the store and [checkpoint](../maps/pass-005.json). State, export and checkpoint match. All 309 prior regions are unchanged. [Rebuild](pass-005-verification.json) byte-identical. Carry the exception into commentary. [No toolkit issues found](toolkit-issues.md).

### Round 5 · commentary complete

[Pass-005 commentary](../commentary/progress.md) covers 310 regions and 838 units with no readability gaps. [Prior commentary](round-4/commentary/) preserved. [File $03A51](../commentary/source/game.asm#L6391) is Manual Data under the batch exception. Its [meaning](../commentary/uncertainties.md) remains unknown. [Rebuild](r5/commentary-verification.json) matched all 131088 bytes and the [reading copy](../commentary/reading-after.asm) was refreshed. Final editorial acceptance pending. No new toolkit issues.

### Round 5 · redirect closure

[Pass-005](../maps/pass-005.json) has zero unclassified bytes. The [commentary handoff](../commentary/progress.md) covers all 310 regions and 838 units with no deferred gaps. All six [leads](leads.json) are verified. No ready, added or revised leads and no new bytes proposed in redirect.

The [round 4 review](redirect/r4-queue/review.md) still applies. The sole change was the authorized Manual Data fallback at file $03A51, bank 1, page 0 $BA41, slots [0,1,2,3]. The [source](../commentary/source/game.asm#L6391) retains the uncertainty between a return and a constant. No further residual research was performed. Ready for final editorial acceptance and verification.

## Round 5 · final handoff · pass-005

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [final decision](manual-fallback.md) separates 131087 evidence-backed bytes from one user-authorized Manual Data byte at file $03A51 (14929, length 1). Its meaning remains unknown. Neither a return nor a constant was established. Pass-004 and its [review](round-4/commentary/editorial-audit.md) remain available. No lead IDs were consumed or produced this round.

The configured release validated the internal store, current export and [checkpoint](../maps/pass-005.json). All three and both frozen inputs share SHA-256 114edb45929911638064c140f50d99b074a346ef55195217b2a5d62d98fb9e44. Both the [checkpoint rebuild](pass-005-verification.json) and [final commentary rebuild](../commentary/verification.json) matched the original ROM. The [editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for 310 regions and 838 units. The [source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) are current. No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) account for all 40 Markdown files under analysis and commentary. The toolkit recognizes ten, 18 additional documents include the final fallback record and prior handoffs, and 12 superseded instruction copies are explicitly omitted. The NES profile passed validation and matches the [game identification](gameplay.md). No archive, publication or cleanup performed. Free space 24 GiB, scratch 50 MiB.

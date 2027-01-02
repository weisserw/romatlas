# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no input checkpoint or leads. Inspection and baseline pending.

## Pass 001 disassembly handoff

Thundercade, US title, mapper 2. Inspection and raw baseline verified. No incoming leads to retire. [Structural evidence](investigation.md) and [routes](scenarios.json) cover static discovery, direct paths, task stack and object/audio dispatch, indexed data, title through ordinary one/two player combat and pause, then artificial Continue, checkpoints, bonus, final encounter, ending and delayed credits. The final defense displayed with imperfect tiles after jumping scroll and event cursors. Type 3B and ten children were present and the page stopped at 5F:00. The ending used a separate flag patch, not a boss defeat. Japanese glyphs and sprite formations appeared after timer skips. Neither secret menu timing nor an unassisted clear was established. No RAM edits were applied to the natural routes. Aggregate trace drops zero, detail disabled, initial long trace timed out and discarded. Records in [d1](d1/) include short-window fetch roots and selected frames.

Next phase is full current-source commentary. Bank 5 (8 KiB pair 10/11) hosts object handlers, 6 (12/13) sprite build and sound data, fixed 7 (14/15) scheduler and gameplay services. The fixed views leave switchable slots unknown by design. See C3D7 task returns, 5:80A9 dispatch, D5F1 checkpoints, 4:A000 event bases, 6:8229 sprite directory. X often indexes parallel object arrays from $0480 up. $AA holds mode, $64-66 scroll, $A6-8 event cursors. Static and observed runs can split a single routine. No outstanding structural ranges identified. Behavior labels, source review and editorial gates still pending. [Toolkit report](toolkit-issues.md) has one confirmed input protocol mismatch NES-1, worked around with buttons arrays, no blockers.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical 8 KiB bank | Code | Non-code | Classified | Unknown | Observed bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 4501 | 3691 | 8192 | 0 | 1482 |
| 11 | 4275 | 3917 | 8192 | 0 | 1496 |
| 12 | 533 | 7659 | 8192 | 0 | 514 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 6577 | 1615 | 8192 | 0 | 3041 |
| 15 | 4574 | 3618 | 8192 | 0 | 3304 |
| All | 20460 | 110628 | 131088 | 0 | 9837 |

All 624 internal regions carry evidence, 71 labels. Structural classification complete for this pass, pending independent review and commentary. The observed column combines natural and artificial sampled instruction bytes. 4,622 unique opcode starts, 9,837 bytes, including 3,043 starts and 6,308 bytes sampled without RAM edits. Other reachability unproven.

Validated internal map and portable export. [Pass 001 verification](pass-001-verification.json) confirms byte-identical [assembly](../generated/pass-001/game.asm) from [snapshot](../maps/pass-001.json), map SHA256 ef0cf4e6fdfe95742163ba22c74e15ab4357e894108b25bdeddba0f31d549184. Rebuilt ROM matches workspace SHA256 da3e007e38d9895dcb76f87a760d4834536e91b8bdb4dafeb8d7cd5bfe14856c. [Baseline](baseline-verification.json) verified separately.


## Round 1 — commentary active

Input pass-001, no incoming redirect leads. Coordinator verified contiguous coverage and reported 100.00%.

## Round 1 — pass-001 commentary handoff

[Current-source review](../commentary/progress.md) covers all 624 regions, 131,088 bytes, 556 distinct units. No pending source range or new structural proposal. [Verification](../commentary/verification.json) matched the ROM byte for byte and [reading copy](../commentary/reading-after.asm) was refreshed. Representative checks include [sprite expansion](../commentary/source/game.asm#L6235), [two-list checkpoint loading](../commentary/source/game.asm#L9322), [scroll strips](../commentary/source/game.asm#L11426) and [sound decoding](../commentary/source/game.asm#L12077). [Open meanings](../commentary/uncertainties.md) include hidden menu timing and behavior at extreme counter values. No new execution, map or coverage changes. [Toolkit report](toolkit-issues.md) still has one confirmed issue NES-1 with a workaround, no blockers. Final editorial acceptance remains pending.

## Round 1 — redirect active

Input pass-001, commentary verified 32328f67. Coordinator checked sprite sign extension and clipping, sound token decoding and strip construction in reading copy. Style comment realigned. No incoming leads.

## Round 1 — redirect handoff

Input pass-001, 131088 classified, 0 unknown. [Audit and handoff](redirect/r1-title/results.md) proposes [R1-wide-stop](leads.json) for independent disassembly. The first byte of padding at $13358 is consumed as a wide-event page stop. One proposed correction, zero accepted in redirect. Unchanged checkpoint, source and maps. No other structural proposal. Correct FE text terminator evidence and clarify invalid payload pointers during review. [Scenarios](scenarios.json) now include ordinary fourth-demo menu and checkpoint F, and artificial final-defense removal to ending signal. Union of d1 and redirect sampled fetches 4767 starts / 10153 bytes, 3141 / 6510 without edits. These traces are supplemental to mapped provenance. [Toolkit report](toolkit-issues.md) retains one confirmed input issue NES-1, no suspected bugs, missing features or blockers. No new findings.

## Round 2 — disassembly active

Input pass-001. Review R1-wide-stop and redirect 001 results against current state. Preserve commentary and evidence.

## Pass 002 disassembly handoff

[Independent checks](d2/check.py) verify [R1-wide-stop](leads.json) from [redirect 001](redirect/r1-title/results.md). The second base at file $12012 gives page four $A493. Both final $3C records at page $5E descending Y $98 call AllocateEvent then reenter D846. Carry propagates into the high cursor byte. D925 scales $02F1 by five, giving $B348 with that base. D911 checks page before Y, so a single FF stops the scan at normal world pages. [Artificial read](redirect/r1-title/wide.json) at cycle 28114458 confirms file $13358 on [8,9,14,15], with no drops. The uninterrupted FF run could supply this stop incidentally. Its observed role justifies Static Data region 625 WideEventStop and padding from $13359 through $1400F. No longer record or natural reachability inferred. [Near stop](redirect/r1-title/near.json) is already data at $124A1 after 233 records. Use of $124A2 uncertain. Lead closed.

[Edits](d2/apply.py) also correct the FF termination claim. Starting from page-five words 0..11, skip three-byte headers, FD plus three bytes and FC plus one. FE ends each exactly before the next pointer. File $17BC2 is an extra FE, now generic Static Data 626. Words 12..15 point there but a header crosses into fill. Page-six frames 0..$90 fit count and arrangement plus paired bytes, while the final seven pointers name the layout directory. Terrain evidence now identifies the 67 and 33 layouts, six definition groups and the uncertain 44-byte group suffix. Stamp records use a group ID in byte three. Preserve these distinctions in commentary. Sort by physical offset for review because IDs 625 and 626 follow 624 in stored order.

Reused all 37 visited [scenario entries](scenarios.json), including fourth-demo menu and checkpoint F without patches, artificial defense retirement, ending, bonus and delayed credits. The artificial shortcuts do not prove an unaided clear. No new gameplay or discovery needed after the connected structural checks. No unresolved classification leads. The combined recorded sample spans 4,767 opcode starts and 10,153 bytes, including 3,141 starts and 6,510 bytes without edits. Mapped Observed remains the pass-001 subset, including artificial fetches.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical 8 KiB bank | Code | Non-code | Classified | Unknown | Mapped Observed |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 4501 | 3691 | 8192 | 0 | 1482 |
| 11 | 4275 | 3917 | 8192 | 0 | 1496 |
| 12 | 533 | 7659 | 8192 | 0 | 514 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 6577 | 1615 | 8192 | 0 | 3041 |
| 15 | 4574 | 3618 | 8192 | 0 | 3304 |
| All | 20460 | 110628 | 131088 | 0 | 9837 |

626 contiguous regions by offset, all with evidence, 72 labels. Non-code includes 47,703 Data, 40,960 Image, 1,042 Text and 20,923 Padding bytes. Internal validation passed. State, current export and [pass-002 map](../maps/pass-002.json) SHA256 d8d4639c307f3191df5c1d765ad1f6abbe99d3d1682c5870117dd04c03068164. [Verification](pass-002-verification.json) confirms [assembly](../generated/pass-002/game.asm) rebuilt byte identically to da3e007e38d9895dcb76f87a760d4834536e91b8bdb4dafeb8d7cd5bfe14856c. Structural classification complete. Full updated commentary and editorial review pending. [Toolkit report](toolkit-issues.md) retains one confirmed bug NES-1, no suspected bugs, missing features or blockers.

## Round 2 — commentary active

Input pass-002 d8d4639c. Coordinator verified contiguous coverage and reported 100.00%. Carry review from pass-001 with corrections for R1-wide-stop and related findings.

## Round 2 — commentary complete

[Pass-002 handoff](../commentary/progress.md) covers 626 entries and 563 distinct units, no outstanding readability ranges. [Prior copy](round-1/commentary/) preserved. Source 6180f737, [verified identical](../commentary/verification.json) to da3e007e, reading refreshed. Event stop, message extent and related data limits updated with menu and defense evidence. No new structural question. [Uncertainties](../commentary/uncertainties.md) retained. Editorial audit pending. [Toolkit report](toolkit-issues.md) retains one confirmed NES-1, no suspected bugs, missing features or blockers.

## Round 2 — redirect active

Input pass-002 d8d4639c, source 6180f737. Checked reading copy for page comparison, index scaling, control and allocation branches and quadrant masks. R1-wide-stop accepted.

## Round 2 — redirect complete

Pass-002 d8d4639c, source 6180f737. [Attempt and dispositions](redirect/r2-sprites/results.md) retain unchanged edge evidence and add per-arrangement bounds and opening difficulty reads. [Lead register](leads.json) has no ready proposal. Zero unknown bytes, zero changes. Continue to editorial audit and verification. [Toolkit report](toolkit-issues.md) retains confirmed NES-1, no suspected bug, missing feature or blocker.

## Round 2 — final editorial acceptance active

Pass-002 unchanged. Apply redirect 002 clarifications and check final review, names, prose and rebuild.

## Round 2 — terminal handoff, whole ROM classified

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) is final. All 626 evidenced regions cover the image exactly once, with 20,460 code and 110,628 non-code bytes. The configured release binary validated the [internal store](state.json) and [portable map](../maps/current.json). Both match the checkpoint and frozen commentary inputs. [R1-wide-stop](leads.json) verified. [Redirect 002](redirect/r2-sprites/results.md) left no ready leads. No rejections of unknown intervals remain.

[Final commentary](../commentary/progress.md) incorporated movement, sprite and difficulty findings. The [audit](../commentary/audit.json) and [verification](../commentary/verification.json) pass for source a16ccc40dd8c14f3f35fc92c3b250dee037acbec5e514cac5b8b3cfeb9352f19. The 907 unit references describe 569 distinct intervals partitioning the image. The [reading copy](../commentary/reading-after.asm) matches the assembly. Both builds reproduce the original ROM byte for byte. [Open meanings](../commentary/uncertainties.md) and [gameplay evidence](scenarios.json) distinguish sampled execution from structural classification. Controller inputs reached TEST MENU and checkpoint F. Final defense retirement and delayed credits used RAM assistance. No unaided clear claimed.

[Archive options](../archive-options.json) retain both redirect plans and outcomes plus prior commentary handoffs. The four omissions are the duplicated bank report and historical instruction templates. All ten extra Markdown paths accounted for. [Release notes](gameplay.md) support the game description. No archive, publication or cleanup performed. [NES-1](toolkit-issues.md) is one confirmed input mismatch with a working buttons-array workaround. No suspected issues, missing features or blockers. Disk check showed 19 GiB available and no active scratch directory.

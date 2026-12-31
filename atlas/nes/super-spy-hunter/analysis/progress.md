# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized workspace, no input checkpoint or leads. Baseline pending.

Baseline inspect and rebuild verified, see baseline-verification.json. Title Super Spy Hunter. Branching natural routes from title and RAM-assisted stage, boss and ending trials in round1, with classification pending.

## Round 1 · disassembly pass-001 · incomplete

ROM classification: 88.68% (232496 / 262160 bytes classified; 29664 bytes unknown).

Internal map has 30723 code and 201773 data bytes. All 1293 regions have structural evidence. Observed PRG instruction spans cover 15775 bytes, including artificial runs. Structural coverage excludes 96 unknown intervals in [physical half-open residuals](round1/residual.json). Commentary and editorial review pending.

Verified [baseline](baseline-verification.json), internal validation and [pass-001](pass-001-verification.json) byte-identical after export to [current map](../maps/current.json). [Source](../generated/pass-001/game.asm). No incoming leads. [Scenarios](scenarios.json) cover natural title and driving, assisted six-stage survey, boss branches, game over, Hyper Tennis and the ending cockpit. [Toolkit issues](toolkit-issues.md) records one missing feature NES-01, no confirmed or suspected bugs. RAM uploads use explicit Data containers with execution notes. [Evidence and next questions](round1/method.md).

| 8 KiB unit | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG00 | 0 | 8192 | 8192 | 0 |
| PRG01 | 3251 | 4886 | 8137 | 55 |
| PRG02 | 420 | 6102 | 6522 | 1670 |
| PRG03 | 2912 | 5279 | 8191 | 1 |
| PRG04 | 1752 | 4719 | 6471 | 1721 |
| PRG05 | 590 | 7602 | 8192 | 0 |
| PRG06 | 2279 | 5913 | 8192 | 0 |
| PRG07 | 0 | 7460 | 7460 | 732 |
| PRG08 | 974 | 4476 | 5450 | 2742 |
| PRG09 | 0 | 8192 | 8192 | 0 |
| PRG10 | 3624 | 198 | 3822 | 4370 |
| PRG11 | 853 | 0 | 853 | 7339 |
| PRG12 | 5295 | 211 | 5506 | 2686 |
| PRG13 | 853 | 84 | 937 | 7255 |
| PRG14 | 6071 | 1687 | 7758 | 434 |
| PRG15 | 1849 | 5684 | 7533 | 659 |
| CHR00 | 0 | 8192 | 8192 | 0 |
| CHR01 | 0 | 8192 | 8192 | 0 |
| CHR02 | 0 | 8192 | 8192 | 0 |
| CHR03 | 0 | 8192 | 8192 | 0 |
| CHR04 | 0 | 8192 | 8192 | 0 |
| CHR05 | 0 | 8192 | 8192 | 0 |
| CHR06 | 0 | 8192 | 8192 | 0 |
| CHR07 | 0 | 8192 | 8192 | 0 |
| CHR08 | 0 | 8192 | 8192 | 0 |
| CHR09 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 8192 | 0 |
| CHR13 | 0 | 8192 | 8192 | 0 |
| CHR14 | 0 | 8192 | 8192 | 0 |
| CHR15 | 0 | 8192 | 8192 | 0 |

## Round 1 · commentary active

Input pass-001 verified, no lead IDs consumed. [Disassembly handoff](round1/method.md). NES-01 requires separate RAM-view commentary.

## Round 1 • commentary complete for pass-001

[Source review and examples](../commentary/progress.md) cover all 1,389 intervals and all seven uploaded CPU RAM views. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Redirect questions](../commentary/uncertainties.md) include a suspect static fallthrough at fixed $D542, corner vectors, profile records and display strips. [Toolkit issues](toolkit-issues.md) unchanged, one missing feature NES-01 with local RAM views as workaround. Classification remains incomplete with 29,664 unknown bytes. Final audit pending.

## Round 1 · redirect active

Input pass-001, no leads consumed by commentary. Coordinator inspected ExpandRoadRow, ReadPackedByte, DispatchCounted and TickRally in the verified reading copy. Layout page selection, split-run cursor, stacked return and score placeholders are explained locally. Carry these checks into final audit. Investigate commentary uncertainties alongside residuals.

Round 1 redirect in progress on pass-001. [Working notes](redirect/r1/notes.md). First candidate graph resolved over 21 KiB of code but one apparent init word collided with an instruction and matched an earlier bank copy. Checking interrupted copies and mediated dispatch lists. Ending replay reached the finale entry.

## Round 1 · redirect complete · pass-001

[Combined proposal](leads.json) R1-actors 24,243, R1-routes 3,444, R1-fixed 1,396, R1-copies 577 and R1-screen (correct three existing bytes). Proposed 29,660 of 29,664 unknown bytes. Accepted zero in redirect, classification unchanged at 232,496/262,160. [Handoff and recipes](redirect/r1/notes.md), [exact partition](redirect/r1/ledger.json), [instruction predecessors and tables](redirect/r1/proof.json). Follow the evidence at each boundary, especially the interrupted copies. Four isolated RTS bytes still lack independent support at physical offsets 29180, 36641, 38907 and 99454. No specific late-stage or input test distinguishes their role. Pending disassembly review, current-source commentary and redirect.

[Scenarios](scenarios.json) R1-end, R1-reel and R1-pause add staff credits and postgame restart on the assisted route, natural life selection, and a natural pause sequence with 276 newly witnessed PRG instruction bytes. [Toolkit report](toolkit-issues.md) unchanged. One missing feature NES-01 with local workaround, zero confirmed or suspected bugs and no blockers.

## Round 2 · disassembly active

Input pass-001, reviewing R1-actors, R1-routes, R1-fixed, R1-copies, R1-screen. Preserve commentary for carry-forward.

## Round 2 · disassembly pass-002 · incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Internal map has 53996 code and 208160 data bytes. All 1570 regions have structural evidence. Observed PRG instruction spans cover 16051 bytes, including artificial runs. Structural coverage excludes 4 unknown intervals in [physical half-open residuals](round2/residual.json). Commentary refresh and editorial review pending.

Internal validation passed. [Pass-002](pass-002-verification.json) rebuilt byte-identically. [Exact map](../maps/pass-002.json) and [source](../generated/pass-002/game.asm). [Leads](leads.json) verified R1-actors +24243, R1-routes +3444, R1-fixed +1396, R1-copies +577 and R1-screen correcting three bytes from code to data. [Independent checks and handoff](round2/method.md) include the static PRG07 copy contexts and unresolved return candidates. [Scenarios](scenarios.json) reused six stages, bosses, bonus, credits, reel and pause, with 276 newly observed PRG bytes from natural pause. No replay or new edits required. [Toolkit issues](toolkit-issues.md) unchanged, one missing feature NES-01, no confirmed or suspected bugs or blockers.

| 8 KiB unit | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG00 | 0 | 8192 | 8192 | 0 |
| PRG01 | 3304 | 4888 | 8192 | 0 |
| PRG02 | 1747 | 6445 | 8192 | 0 |
| PRG03 | 2912 | 5279 | 8191 | 1 |
| PRG04 | 2602 | 5588 | 8190 | 2 |
| PRG05 | 590 | 7602 | 8192 | 0 |
| PRG06 | 2279 | 5913 | 8192 | 0 |
| PRG07 | 504 | 7688 | 8192 | 0 |
| PRG08 | 2709 | 5483 | 8192 | 0 |
| PRG09 | 0 | 8192 | 8192 | 0 |
| PRG10 | 6971 | 1221 | 8192 | 0 |
| PRG11 | 7741 | 451 | 8192 | 0 |
| PRG12 | 7215 | 976 | 8191 | 1 |
| PRG13 | 6484 | 1708 | 8192 | 0 |
| PRG14 | 6476 | 1716 | 8192 | 0 |
| PRG15 | 2462 | 5730 | 8192 | 0 |
| CHR00 | 0 | 8192 | 8192 | 0 |
| CHR01 | 0 | 8192 | 8192 | 0 |
| CHR02 | 0 | 8192 | 8192 | 0 |
| CHR03 | 0 | 8192 | 8192 | 0 |
| CHR04 | 0 | 8192 | 8192 | 0 |
| CHR05 | 0 | 8192 | 8192 | 0 |
| CHR06 | 0 | 8192 | 8192 | 0 |
| CHR07 | 0 | 8192 | 8192 | 0 |
| CHR08 | 0 | 8192 | 8192 | 0 |
| CHR09 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 8192 | 0 |
| CHR13 | 0 | 8192 | 8192 | 0 |
| CHR14 | 0 | 8192 | 8192 | 0 |
| CHR15 | 0 | 8192 | 8192 | 0 |

## Round 2 · commentary active

Input pass-002 after five verified R1 leads. Preserve pass-001 review and resolve affected source.

## Round 2 · commentary complete · pass-002

[Current review and reading examples](../commentary/progress.md) cover 1,574 intervals, seven RAM views and 3,306 reviewed units. Preserved [prior commentary](round-2/commentary/progress.md) and rechecked dependencies including the corrected destination bytes. [Fresh verification](../commentary/verification.json) byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. [Redirect](../commentary/uncertainties.md) retains four isolated bytes, classification unchanged at 262,156 of 262,160. [Toolkit report](toolkit-issues.md) unchanged, NES-01 missing feature only. Final audit pending.

## Round 2 · redirect active

Input pass-002. Coordinator checked ReadBossEvent, ChooseGuidedTurn and CallSmallSelector in the refreshed reading copy. Packed operand rules, timing, carry, signed movement and bank restoration are locally explained. No new lead IDs in commentary. Revisit four isolated bytes and assess terminal premises.

## Round 2 · redirect-002 complete, final editorial acceptance active

Pass-002 unchanged. No ready leads consumed or produced. [Rejection review](redirect/r2/review.md) accepted after independently reproducing [the comparison](redirect/r2/results.txt) and checking all four source boundaries. At 29180, 36641 and 38907 the preceding calls end in tail jumps. Each next routine starts independently. Comparable returns have bypass branches or selection words, while other tails of the same kind go straight to a new routine. At 99454 a separate tested shared exit immediately precedes this byte and the encounter has its own return. The matched split audio dispatch control succeeds, but none of the four has analogous support. The bounded split test cannot exclude arbitrary computed addresses. A retained RTS is plausible in each case, but neither an independent stub nor non-code material is identifiable just from a single opcode. Table examples elsewhere contradict only an unrestricted inference from byte value. No further targeted route or supported test identified. Structural outcome terminal incomplete. Current-source acceptance still pending.

## Final handoff · round 2 · pass-002 · terminal incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

The displayed percentage rounds up. Of 262,160 physical bytes, 53,996 are code and 208,160 data including the seven checksummed uploads. Observed PRG instruction spans cover 16,051 bytes including assisted scenarios. Physical offsets 29180 (03:B1EC), 36641 (04:AF11), 38907 (04:B7EB) and 99454 (12:846E) remain ambiguous. See [rejection review](redirect/r2/review.md), [lead history](leads.json) and [scenario checklist](scenarios.json). Credits and restart were reached on the assisted route. No pending actionable lead. Reopen on discriminating evidence as specified in the review.

Both configured-binary validators passed. Current state, exported map, frozen comparison files and [verified checkpoint](pass-002-verification.json) match SHA-256 6cea8e638fd4aacbfcd0905b05e19b5d368bc02e47e8ab498e0e54efbc484c24. [Final editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 1,574 regions and 3,306 units. [Verified source](../commentary/verification.json) matches the original input byte for byte. Reviewed the corrected tile count and sprite carry explanations in the [reading copy](../commentary/reading-after.asm). [NES-01](toolkit-issues.md) is the sole missing feature, addressed locally with RAM listings. No confirmed or suspected bugs or blockers.

[Archive options](../archive-options.json) preserve analysis handoffs and earlier commentary findings. Only superseded copies of workflow instructions are listed for omission. All work remains local. No archive or cleanup performed. At handoff 20 GiB free, analysis/scratch 11 MiB.

## Round 3 · disassembly pass-003 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Independently computed the physical complement of pass-002 by byte coverage and sorted intervals. It matched the authorized decimal offset/length pairs exactly, `[[29180,1],[36641,1],[38907,1],[99454,1]]` (PRG03:$B1EC, PRG04:$AF11, PRG04:$B7EB, PRG12:$846E). The user waived structural proof only for these four bytes. Applied four unlabeled generic Data regions via map.annotate, Manual provenance, confidence 0.0 for unresolved structure. Each isolated $60 may be RTS or non-code. The [prior rejection review](redirect/r2/review.md) remains applicable. Meaning and reachability remain unknown. No new research, gameplay or lead changes. [Lead history](leads.json) has no ready leads.

All 1,570 earlier regions preserved exactly. Only the four additions and next ID changed. Of 53,996 code and 208,164 data bytes, 262,156 retain structural evidence and four rely on authorization. All 1,574 regions annotated. Observed PRG spans remain 16,051 bytes including assisted runs. Loaded and validated internal state, saved and exported identical maps, passed stock validation and [byte-identical verification](pass-003-verification.json). [Map](../maps/pass-003.json) SHA-256 `fd3d4525a2458aa7f008e2bbb46b99fbb114a6c3b1be2ced158f39fae864f2db`. [Generated source](../generated/pass-003/game.asm) ready for commentary refresh and editorial review. [Toolkit issues](toolkit-issues.md) unchanged, NES-01 missing feature only, no blockers.

| 8 KiB unit | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG00 | 0 | 8192 | 8192 | 0 |
| PRG01 | 3304 | 4888 | 8192 | 0 |
| PRG02 | 1747 | 6445 | 8192 | 0 |
| PRG03 | 2912 | 5280 | 8192 | 0 |
| PRG04 | 2602 | 5590 | 8192 | 0 |
| PRG05 | 590 | 7602 | 8192 | 0 |
| PRG06 | 2279 | 5913 | 8192 | 0 |
| PRG07 | 504 | 7688 | 8192 | 0 |
| PRG08 | 2709 | 5483 | 8192 | 0 |
| PRG09 | 0 | 8192 | 8192 | 0 |
| PRG10 | 6971 | 1221 | 8192 | 0 |
| PRG11 | 7741 | 451 | 8192 | 0 |
| PRG12 | 7215 | 977 | 8192 | 0 |
| PRG13 | 6484 | 1708 | 8192 | 0 |
| PRG14 | 6476 | 1716 | 8192 | 0 |
| PRG15 | 2462 | 5730 | 8192 | 0 |
| CHR00 | 0 | 8192 | 8192 | 0 |
| CHR01 | 0 | 8192 | 8192 | 0 |
| CHR02 | 0 | 8192 | 8192 | 0 |
| CHR03 | 0 | 8192 | 8192 | 0 |
| CHR04 | 0 | 8192 | 8192 | 0 |
| CHR05 | 0 | 8192 | 8192 | 0 |
| CHR06 | 0 | 8192 | 8192 | 0 |
| CHR07 | 0 | 8192 | 8192 | 0 |
| CHR08 | 0 | 8192 | 8192 | 0 |
| CHR09 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 8192 | 0 |
| CHR13 | 0 | 8192 | 8192 | 0 |
| CHR14 | 0 | 8192 | 8192 | 0 |
| CHR15 | 0 | 8192 | 8192 | 0 |

## Round 3 · commentary active

Input pass-003. Reconcile four former gaps and reuse the reviewed pass-002 source. No leads consumed or produced.

## Round 3 · commentary complete · pass-003

[Current review](../commentary/progress.md) covers 1,574 regions and 3,306 units. [Previous commentary](round-3/commentary/progress.md) preserved intact. Four generic Data exceptions retain [unresolved meaning](../commentary/uncertainties.md). Clarified carrier clipping and shooter setup in the [reading copy](../commentary/reading-after.asm) at 23663 and 24002. [Fresh verification](../commentary/verification.json) byte-identical. No pending readability ranges, new leads or toolkit issues. Redirect closure and final editorial acceptance pending.

## Round 3 · redirect closure active

Pass-003 unchanged. Coordinator checked all four revised boundaries in the reading copy and followed ReadBossEvent from clock comparison through packed height, operand lengths and restart, ChooseGuidedTurn through carry and subpixel movement, and CallSmallSelector through bank restoration. InitThreeShooters explains fractional speed and independent allocation paths. No outstanding readability gaps identified. Reuse the round 2 rejection review for the four Manual annotations. No open-ended research authorized.

## Round 3 · redirect closed · pass-003

[State](state.json) matches [pass-003](../maps/pass-003.json). Sorted physical intervals cover [0,262160) without gaps or overlaps, 53,996 Code and 208,164 Data, zero residual. Only offsets 29180, 36641, 38907 and 99454 are Manual Data under the user exception. The [round 2 review](redirect/r2/review.md) and [controls](redirect/r2/results.txt) still leave each isolated $60 ambiguous between a return and residual data. Meaning and reachability remain unresolved. All five [leads](leads.json) verified, none ready, added or updated. Redirect proposed and accepted zero bytes. Final editorial audit and verification remain.

## Round 3 · final acceptance active

Input pass-003. No new leads. Audit all reviewed entries and rebuild current source.

## Final handoff · round 3 · pass-003 · complete under the four-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural evidence covers 262,156 bytes. Only the user-authorized Manual Data annotations at decimal offset/length pairs `[[29180,1],[36641,1],[38907,1],[99454,1]]` close the remaining four bytes. Each $60 could be RTS or non-code. No new structural or reachability claim. See [conclusions](investigation.md), [rejection review](redirect/r2/review.md), [lead history](leads.json) and [scenario coverage](scenarios.json). No outstanding lead or editorial work.

Both validators passed. The [checkpoint](pass-003-verification.json), current state, [portable map](../maps/current.json) and frozen commentary inputs agree. The [strict audit](../commentary/audit.json) passed for 1,574 regions and 3,306 units. The [reviewed assembly](../commentary/source/game.asm) and generated checkpoint each rebuilt byte-identically against the unchanged input. [Final review](../commentary/editorial-audit.md), [reading copy](../commentary/reading-after.asm) and [verification](../commentary/verification.json) are current. [NES-01](toolkit-issues.md) remains a missing feature with local RAM listings, no blockers or known bugs.

[Archive options](../archive-options.json) retain the fallback, game profile and additional final documents. Checked selection against scripts/archive.py. Omitted only superseded instruction copies. The PRG and CHR checksum AB41445E matches the [US cartridge listing](https://nescartdb.com/profile/view/405/super-spy-hunter) for 1992. The [manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Super-Spy-Hunter-Game-Manual.pdf#page=4) confirms capsule collection. No archive, cleanup or publication performed. Free space 20 GiB, scratch 11 MiB.

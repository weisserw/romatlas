# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized analysis/state.json, no baseline or prior leads. Inspection and baseline pending.

## Round 1 — disassembly handoff, incomplete

Input hash verified. [Raw baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. Internal map.validate succeeded. State, current export and [checkpoint map](../maps/pass-001.json) shared SHA-256 98a3b44cbf6589eb5dea796ac68d5c9fd69ffc60944cf1ff4560d7c5b9546c14 at handoff. [Generated source](../generated/pass-001/game.asm). No incoming leads. [Evidence and open questions](investigation.md) include the vector/dispatch review, transfers, structural data checks, detached routine contracts and 27 isolated possible RTS bytes. [Scenarios](scenarios.json) reached Shop 00 and 59 by input, then stage completion, helper, interlude and terminal scores with assistance. Separate credits attempt rendered incorrectly. Short trace windows only. All regions have structural evidence. Commentary and editorial review remain separate. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk at handoff 24 GiB free and 1.2 MiB scratch.
ROM classification: 99.98% (131061 / 131088 bytes classified; 27 bytes unknown).

849 regions with evidence. Code 27602, data including text, graphics, header and padding 103459. Observed instruction bytes 7758.

| Physical 8 KiB bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 281 | 7910 | 8191 | 1 |
| 1 | 1510 | 6682 | 8192 | 0 |
| 2 | 672 | 7518 | 8190 | 2 |
| 3 | 1256 | 6936 | 8192 | 0 |
| 4 | 5719 | 2465 | 8184 | 8 |
| 5 | 5441 | 2748 | 8189 | 3 |
| 6 | 2948 | 5238 | 8186 | 6 |
| 7 | 2913 | 5273 | 8186 | 6 |
| 8 | 2114 | 6078 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 742 | 7449 | 8191 | 1 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 1143 | 7049 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 2863 | 5329 | 8192 | 0 |
| 15 | 0 | 8192 | 8192 | 0 |

Unknown physical offsets in hex, each a single $60 byte

001EA 0426A 05B7C 0816E 085D2 08A3D 091DE 0956E 0960A 09667 0A00E 0A655 0AA1C 0B0F1 0C93B 0CB13 0D145 0DE2C 0DE6B 0DE80 0EABE 0F134 0F182 0F256 0F29C 0F2B8 15E1C

3720 sampled opcode starts, 2118 natural and 1602 assisted only.

## Round 1 · commentary active

Input pass-001. No lead IDs consumed or produced by disassembly. Review all 849 classified regions.

## Round 1 · commentary handoff

Pass-001 [source and review summary](../commentary/progress.md) complete for 849 classified regions with 27 explained unknowns. [Fresh byte-identical verification](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No pending readability ranges. Maps unchanged and all 27 physical singleton offsets above remain unresolved. See [redirect questions](../commentary/uncertainties.md) about extra returns, jump boundaries and data-end conventions. Final editorial audit pending. No toolkit issues found ([report](toolkit-issues.md)). Disk at handoff 24 GiB free and 1.2 MiB scratch.

## Round 1 · redirect active

Input pass-001 and verified commentary 806a0356. No incoming lead IDs. Investigate boundary conventions and presentation paths in commentary/uncertainties.md.

## Round 1 · redirect handoff, incomplete

Input and output pass-001, map 98a3b44c and source 806a0356 unchanged. [Review and evidence](redirect/r1-boundaries/review.md) and [exact ledger](redirect/r1-boundaries/audit.txt). No incoming leads. Added [R1-award-read](leads.json) ready for independent one-byte generic data review at 09667, plus R1-returns, R1-jumps and R1-tails blocked. [Natural overread](redirect/r1-boundaries/timing.log) found by tracing the drop selector. The next three bytes are known code. Preserve the overread without claiming a seventh display row. Assisted presentation reached the suspect overlapping stream and a zero-filled RAM target. Updated [scenarios](scenarios.json). No map edits or accepted changes. ROM classification: 99.98% (131061 / 131088 bytes classified; 27 bytes unknown). Prior verification and coverage unchanged. No toolkit issues found ([report](toolkit-issues.md)). Disk 24 GiB free, scratch 1.2 MiB.

## Round 2 · disassembly active

Input pass-001. Independent review of R1-award-read with adjacent code controls. Reuse prior gameplay and preserve the observed behavior regardless of outcome.

## Round 2 · disassembly handoff, incomplete

Pass-001 → [pass-002](../maps/pass-002.json). Internal validation passed, state and export saved, SHA-256 unchanged at 98a3b44cbf6589eb5dea796ac68d5c9fd69ffc60944cf1ff4560d7c5b9546c14. [Fresh source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [R1-award-read decision](investigation.md#round-2--pass-002-incomplete) rejects generic Data on this evidence. Preserve the natural short-drop copy of $60 AD E6 03 into $03F8–FB in commentary. The same read spans a known instruction and the separate score table supplies the points. Other leads unchanged, none ready. Reused [gameplay](scenarios.json) including later progression and credits tests.

ROM classification: 99.98% (131061 / 131088 bytes classified; 27 bytes unknown).

[Recomputed per-bank counts and singleton offsets](r1/counts.md) match the round 1 table above. All 849 regions have evidence, comprising 27,602 code and 103,459 data bytes. Prior sampled execution covers 7,758 instruction bytes. No toolkit issues found ([report](toolkit-issues.md)). Disk 24 GiB free, scratch 1.2 MiB.

## Round 2 · commentary active

Input pass-002, unchanged map. Carry valid review and update drop overread and presentation evidence.

## Round 2 · commentary handoff

Pass-002 [current-source review](../commentary/progress.md) complete for all 849 classified regions and 27 explained unknowns. Incorporated R1-award-read findings and assisted presentation evidence. No new leads or changes to classification. [Fresh verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Remaining uncertainties](../commentary/uncertainties.md) unchanged structurally. Editorial audit pending. No toolkit issues found ([report](toolkit-issues.md)). Disk 24 GiB free, scratch 1.2 MiB.

## Round 2 · redirect active

Pass-002 unchanged map, refreshed commentary. Review R1-award-read rejection and other residual evidence under the terminal policy.

## Round 2 · redirect handoff, incomplete

Pass-002 map 98a3b44c and verified source 9ea286e4 unchanged. [Exact current ledger](redirect/r2-convention/check.txt) and [terminal rejection review](redirect/r2-convention/review.md). [Lead history](leads.json) updated for R1-award-read (rejected), R1-returns, R1-jumps and R1-tails (blocked). No added IDs, ready leads, proposals or acceptances. All four indexed palette setters share a preceding $60, but the placement fits both a reserved return and a separator. No revised test survives. Reused [scenarios](scenarios.json), no new execution claims. No toolkit issues found ([report](toolkit-issues.md)). Free disk 24 GiB, scratch 1.2 MiB. Final editorial and classification gates remain open.

ROM classification: 99.98% (131061 / 131088 bytes classified; 27 bytes unknown).

## Coordinator rejection review · pass-002

I checked the [second review](redirect/r2-convention/review.md) against the [boundary ledger and palette writers](redirect/r2-convention/check.txt), [first review](redirect/r1-boundaries/review.md), [edge comparisons](redirect/r1-boundaries/audit.txt), [raw controls](redirect/r1-boundaries/controls.txt), short-drop trace and source. The 27 offsets in the round 1 table remain the exact complement. Each has a real competing instruction interpretation. None is a uniform unclassified run.

* At 09667 ordinary play copied the disputed byte together with the entire next instruction. The trace establishes a read. That operation also accepts known code as input, so it leaves both structural interpretations viable. The six display rows and separate scoring path do not supply independent support for extending the display data.
* The repeated prefix before the four indexed palette operations survives comparison with unrelated boundaries. But it occurs after both an RTS and sized data, and the matching eight-byte palettes have different successors. The guard targeting a preceding return elsewhere demonstrates a local code convention without proving these four have guards. The association predicts position alone. Neither alignment nor a required data trailer follows.
* The period copies diverge immediately beyond twelve words. Sized copies, masks and the secondary schedule's own stop value exclude a required extra element only. For neighboring returns and jumps the actual branch, call and schedule targets distinguish individual exits. In particular the letter path accounts separately for three of four consecutive returns. The remaining byte could still be an independent return or separation between routines. The relocated wait helpers constrain the following code, leaving the preceding singleton unresolved.

This accepts the localized rejections without requiring natural execution for static code or a precise format for generic data. No independent constraint distinguishes the alternatives on these premises. The assisted presentation tests exhausted the supported transfer paths and do not supply new entry evidence. No ready lead or productive changed method remains. Terminal classification outcome is incomplete. Final editorial checks in progress.

## Terminal handoff · round 2 · classification incomplete

ROM classification: 99.98% (131061 / 131088 bytes classified; 27 bytes unknown).

Confirmed the 849 nonoverlapping evidence-backed regions against the physical image and all 27 offsets against the [ledger](redirect/r2-convention/check.txt). [Pass-002](pass-002-verification.json) is final. Store and portable map validation passed. [Lead history](leads.json) has no ready work. See the coordinator decision above and the [rejection review](redirect/r2-convention/review.md). Broad assisted and natural routes are recorded in [scenarios](scenarios.json). Normal credits entry remains unconfirmed.

[Final editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed 876 entries and 1,220 unit records. [Annotated source](../commentary/source/game.asm) hash 8a0a54b92126f50d7a9bfe653f62963a152854aa3ffe6bc06bb887fa915f792b matched the [byte-identical verification](../commentary/verification.json). [Reading copy](../commentary/reading-after.asm) refreshed. [Archive options](../archive-options.json) retain all five additional Markdown records including both plans and reviews. No disposable Markdown remained. The US release year matches the [cartridge record](https://nescartdb.com/profile/view/1255/hatris) and [NES gameplay reference](https://www.tetris.wiki/Hatris_%28NES%29). No archive, publication or cleanup performed. No toolkit issues found ([report](toolkit-issues.md)). Free space 24 GiB, scratch 1.2 MiB.

# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Input initialized workspace, no baseline or incoming leads.

## Disassembly pass-001 · incomplete
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

18460 code bytes and 243699 data bytes including images and padding. 582 regions with evidence and 63 labels. 5678 unique instruction bytes from 2846 contextualized physical starts across sampled routes including artificial states. Editorial review pending.

| Physical 8 KiB bank | Code | Data | Unknown | Observed code |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 0 | 8192 | 0 | 0 |
| PRG 3 | 924 | 7268 | 0 | 43 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 0 | 8192 | 0 | 0 |
| PRG 11 | 0 | 8192 | 0 | 0 |
| PRG 12 | 488 | 7703 | 1 | 197 |
| PRG 13 | 4639 | 3553 | 0 | 945 |
| PRG 14 | 7337 | 855 | 0 | 1634 |
| PRG 15 | 5072 | 3120 | 0 | 2859 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Only unknown is file $1806C (PRG 12, CPU $805C with [12,13,14,15]). See [flow review](pass1/check.log) and [scenarios](scenarios.json). No incoming leads. Title and file play verified naturally. RAM and PC shortcuts confirmed late rooms, death, final battle, royal victory and terminal loop. Artificial execution establishes no natural progression.

Internal validation and current export succeeded. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. [Frozen map](../maps/pass-001.json) SHA-256 a6d7ce131171bcf0506ed00ca7088936b4eb16aca09c741cfd6e9280709ccaef. [Local source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Investigation and handoff](investigation.md) records structural exceptions and the $1806C question for redirect. Continue with full current-source commentary. No changes to toolkit or cartridge.

## Round 1 · commentary active
Input pass-001, verified map a6d7ce13. One unknown at file $1806C. All classified source pending review.

## Round 1 · commentary complete on pass-001

[Review and handoff](../commentary/progress.md) covers all classified source and explains the single unknown. [Source](../commentary/source/game.asm) rebuilt [byte-identically](../commentary/verification.json), SHA-256 of the linked ROM `99d3aea187b645562bef62b4d0a5d98a5cc91d301ab7d7c645613ba3d5034856`. [Reading copy](../commentary/reading-after.asm) refreshed. Static checks resolved the four, sixteen and seven rectangle sets through the bounded cursor loops and confirmed stack or loop contracts at B9D6, C488 and CD63 without assuming ordinary entry. No changes to map, replay inputs or classification totals.

Next investigate [the single ambiguous byte](../commentary/uncertainties.md) in PRG 12 at file $1806C. No classified commentary backlog. Whole-ROM classification and final editorial acceptance remain open. [No toolkit issues found](toolkit-issues.md).

## Round 1 · redirect active
Input pass-001, commentary 7ddc6bd2, no lead IDs consumed or produced by commentary. Investigate $1806C and assessed continuations.

## Round 1 · redirect r1-service incomplete

[Handoff and rejection review](redirect/r1-service/handoff.md) · [lead pass](leads.json). Verified pass-001 and commentary 7ddc6bd2. No lead IDs added or updated. Zero proposed or accepted bytes. Internal complement remains one byte at file $1806C, PRG 12 CPU $805C [12,13,14,15]. The possible overlapping $A960 word is a register restore tail, all known effect callers supply $60–6D, and a conditional scene read would discard its tile during erasure. No distinguishing evidence for RTS versus data. Reviewed all 13 milestones without replay. No change to map, verified build or current-source readability. Editorial audit pending. [No toolkit issues found](toolkit-issues.md).

## Round 1 · coordinator terminal handoff · ROM incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

The rounded percentage leaves one gap at file $1806C, CPU $805C in PRG 12 with [12,13,14,15]. Final [checkpoint pass-001](pass-001-verification.json) is unchanged through commentary and redirect. The configured binary validated both [state](state.json) and [current map](../maps/current.json). All 582 classified regions carry evidence. Observed code coverage includes artificial scenarios and does not imply natural reachability.

I checked the [rejection review](redirect/r1-service/handoff.md) against the [decoded window and comparison returns](redirect/r1-service/results.txt), [selector and picture checks](redirect/r1-service/follow.txt) and [assembly](../commentary/source/game.asm). The 14th word ends before the gap. DispatchEffect reads words, with no branch to the trailing byte. The seven comparison returns have independent control edges or table entries. The accepted isolated restore tails have specific local register or loop contracts that a lone RTS lacks. A fifteenth word would overlap an independently targeted instruction and land on the restore in PreserveSelectionIndex. CallEffectService restores X anyway, so a harmless return does not establish such a layout. Neither the observed selector limits nor lack of a literal address disprove static code. DrawScene erases before switching banks, but ReadPictureTile replaces that value with a blank. The possible incidental read gives no reason to prefer generic data. There is no discriminating new test or narrower interval. The [lead ledger](leads.json) has no ready IDs. No blocked work remains.

The [editorial audit](../commentary/editorial-audit.md) and [fresh byte-identical verification](../commentary/audit.json) passed for the final [reading copy](../commentary/reading-after.asm). The commentary change after redirect only clarifies the gap. [Archive options](../archive-options.json) preserve both research documents. No disposable Markdown was found. No archive, publication or cleanup was performed. No toolkit issues found in the [report](toolkit-issues.md).

## Round 2 · disassembly active

Resumed pass-001 after r1-service with no lead IDs. Independent physical interval scans of state and current map agree on [[98412,1]]. The user authorizes Manual generic Data for this byte only despite unresolved RTS versus data. Preserve that uncertainty and all prior evidence.

## Round 2 · disassembly pass-002 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence-backed classification remains 262159 bytes. One additional byte is Manual by explicit user authorization. Scans of pass-001, state and current map confirmed the exact physical complement `[[98412,1]]` before editing. File [$1806C,$1806D) including the header is PRG 12 + $005C, CPU $805C with [12,13,14,15]. The [prior review](redirect/r1-service/handoff.md) leaves $60 unresolved between standalone RTS and data. The fourteenth service word ends before it and the adjacent routine starts at $805D. Only this byte received generic Data via map.annotate, ID 583, no label, unknown meaning, confidence 0.0 to express lack of structural proof. No reachability claim. No research, replay or lead changes.

All 582 prior regions match pass-001. The 583 regions have 63 labels and cover 18460 code and 243700 non-code bytes including the exception. The pass-001 bank table above still applies except PRG 12 now has 488 code, 7704 data, 0 unknown and 197 observed bytes. Execution coverage stays at 5678 bytes including artificial scenarios. No change to the evidence-backed counts or input ROM.

[State](state.json) and [current export](../maps/current.json) reloaded and validated. Both and [pass-002](../maps/pass-002.json) have SHA-256 `9ef4c59f44695a753252c6091ccc4353a6e10e79799f87d4cdbddbad885a71fd` and an empty complement. [Generated assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). [No toolkit issues found](toolkit-issues.md).

Handoff to commentary on pass-002. Preserve the Manual exception and unresolved interpretation in the current source. No ready leads or blockers.

## Round 2 · commentary active

Input pass-002, map 9ef4c59f. Reconcile the single Manual Data exception and carry forward valid review. No lead IDs.

## Round 2 · commentary and editorial review complete on pass-002

[Prior commentary](round-1/commentary/progress.md) preserved. [Current review](../commentary/progress.md) reconciled all 583 regions and 1,017 units. Only the [boundary note](../commentary/source/game.asm#L1680) changed in assembly. File $1806C remains unresolved between RTS and data despite the Manual Data exception. No classified source backlog. [Verification](../commentary/verification.json) and [final audit](../commentary/audit.json) passed byte-identically on source 9025a262. [Reading copy](../commentary/reading-after.asm) refreshed. No lead IDs consumed, added or changed. No ready leads, new research or toolkit issues. Handoff to coordinator.

## Round 2 · redirect active

Input pass-002, audited commentary 9025a262. No lead IDs. Verify closure under the user exception without new research.

## Round 2 · redirect r2-closure complete under the user exception

[Handoff](redirect/r2-closure/handoff.md) and [lead ledger](leads.json) confirm pass-002 and commentary 9025a262. Unknown complement `[]` across state, current and frozen maps. Of 262160 classified bytes, 262159 have structural evidence. The one Manual Data byte at $1806C remains ambiguous between RTS and data. Reused r1-service without new research or replay. Zero redirect bytes proposed or accepted. No lead IDs added, updated or pending. [No toolkit issues found](toolkit-issues.md). Return to coordinator.

## Round 2 · coordinator terminal handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the explicit user exception. Structural evidence covers 262159 bytes. The sole fallback is generic Data with Manual provenance at physical [98412,98413), file $1806C. The $60 byte could be a standalone RTS or data. Its meaning and execution remain unproven. The [closure review](redirect/r2-closure/handoff.md) confirms the unchanged [prior rejection](redirect/r1-service/handoff.md). No leads consumed, produced or pending.

Validated the [state](state.json) and [portable map](../maps/current.json) with the configured binary. Both match the [checkpoint](pass-002-verification.json) and frozen commentary inputs. The original 582 regions are intact. The generated and commented builds match the input ROM byte for byte. A fresh [strict audit](../commentary/audit.json) passed all 583 regions and 1,017 units and refreshed the [reading copy](../commentary/reading-after.asm). [Review notes](../commentary/editorial-audit.md) and [remaining uncertainties](../commentary/uncertainties.md) are current.

[Archive options](../archive-options.json) preserve the exception, game profile, redirect records and prior editorial results. Only three superseded copies of commentary instructions are omitted from selection. No archive, cleanup or publication performed. [No toolkit issues found](toolkit-issues.md).

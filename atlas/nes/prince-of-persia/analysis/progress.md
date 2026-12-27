# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized workspace with no baseline or leads. Verification pending.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Counts from internal state. Code 31106 including 11127 bytes of observed instructions (4918 distinct fetched opcode locations across both natural and artificial scenarios), data including text and iNES header 99981. Structural evidence present for 851/851 regions. Editorial commentary pending. Header 16 data bytes separate from physical PRG banks.

|8 KiB PRG|code|data|unknown|observed bytes|
|---|---:|---:|---:|---:|
|0|0|8192|0|0|
|1|0|8192|0|0|
|2|0|8192|0|0|
|3|0|8192|0|0|
|4|1035|7157|0|474|
|5|5444|2748|0|1282|
|6|0|8192|0|0|
|7|0|8192|0|0|
|8|0|8192|0|0|
|9|5564|2628|0|3186|
|10|2658|5533|1|1224|
|11|0|8192|0|0|
|12|0|8192|0|0|
|13|1388|6804|0|1014|
|14|8174|18|0|2276|
|15|6843|1349|0|1671|

No incoming leads. Fresh [baseline](baseline-verification.json) and [pass verification](pass-001-verification.json) byte-identical, internal map.validate OK and exported [pass map](../maps/pass-001.json) checked by checkpoint. Map SHA256 ec3b11c1300876c1391654cb3e829e254e510757824f439b02883364163af3d1. [Local source](../generated/pass-001/game.asm). [Toolkit issues](toolkit-issues.md) NES-001 confirmed input interface/documentation mismatch, workaround successful, no blocker.

[Scenarios](scenarios.json) describe unpatched Level 1, artificial Levels 6/13/14 and win sequence. Gains by trace deduplication order in [graph summary](pass1/result), detailed physical hits in linked scenario aggregates. First 3291 distinct fetch locations unpatched, remaining 1627 unique additions artificial. Jaffar combat unresolved, no further general playback expected to discriminate the isolated residual. No exhaustion claim.

Only residual [0x1471F,0x14720) bank slots [10,11,14,15] CPU $870F. RTS immediately after unconditional JMP CB1D and before independently called 8710. No fallthrough or direct edge found. Redirect should inspect indirect or split target consumers, analogous exit handlers and possible boundary residue. An isolated valid opcode alone does not establish code. Commentary should also review inferred boundaries, especially bank 2 AF07 and 9240. See [investigation](investigation.md).

## Round 1 — commentary active

Input pass-001 verified. One residual byte. No redirect leads consumed.

## Round 1 — commentary complete for pass-001

All classified ranges in [commented source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) reviewed, 852 scaffold entries including the isolated unknown. [Verification](../commentary/verification.json) byte-identical. [Handoff](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md) cover $870F and the $AF07 branch preconditions. Truncated-copy boundary corroborated. No lead IDs consumed or produced. No new toolkit issue. The one-byte residual and final editorial gate remain open.

## Round 1 — redirect active

Input pass-001 and verified commentary. Investigate residual, branch and gameplay questions in handoffs.

## Round 1 — redirect review complete

Pass-001 unchanged. [Rejection review and progression](redirect/r1/results.md), [ledger and attempts](leads.json), [checklist](scenarios.json). R1-870F blocked on role, R1-AF07 rejected. No ready leads or proposed/accepted bytes. Sole residual [0x1471f,0x14720) CPU $870F [10,11,14,15]. Level 13 sword encounter and time loss artificial, password editing via ordinary inputs. No new toolkit issue. Incomplete pending coordinator review.

## Round 1 coordinator rejection review and final editorial acceptance in progress

I inspected [the review](redirect/r1/results.md), [primary checks](redirect/r1/checked.txt), [screening logic](redirect/r1/check.py), the instruction listing and commented source. The 40 JMP/60 cases establish a common byte sequence. The 38 numerical target matches are a screen, not evidence of 38 unreachable stubs. In particular, neighboring returns at $88AB and $8AE8 have separate conditions and $A4FF has a direct jump. The matching opcode alone cannot distinguish a redundant return from residue here. The $CB1D destination leads to initialization and a stack reset, and the dispatch words and local push paths offer no matching return contract. Absence of ordinary entry does not prove data. No independent pad run or repeated redundant stub convention supplies that missing distinction. For $AF07 the SceneVariant gate precedes the TriggerCount increment, consistent with the stage offsets and against interpreting the branch target as a handler. This does not exclude arbitrary interrupt or corrupted states. No revised productive test or ready lead remains. Accept terminal incomplete for pass-001 subject to final editorial and fidelity checks.

## Round 1 — final editorial handoff

Unchanged pass-001. [Editorial notes](../commentary/progress.md), [audit](../commentary/audit.json), [reading copy](../commentary/reading-after.asm) and [verification](../commentary/verification.json). All 852 entries and 1,138 unit records accepted, byte-identical. Updated R1-AF07 and R1-870F explanations and the corrected stage timer and password aliases. No new leads, classified bytes or toolkit issues. Terminal incomplete with one unknown byte at 0x1471F.

## Terminal handoff — round 1, pass-001, incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Rounded percentage only. The sole unresolved interval is [0x1471F,0x14720) in PRG bank 10, CPU $870F with [10,11,14,15]. R1-870F remains unresolved and R1-AF07 rejected. See [decision and replay evidence](redirect/r1/results.md) and [lead ledger](leads.json). No actionable continuation after rejection review. Earlier execution counts describe pass-001 only. Later traces in redirect do not change the map.

Both configured store and map validators passed again. Current and frozen inputs match pass-001 and the ROM identity is unchanged. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current source and the refreshed reading copy was checked directly. [Toolkit report](toolkit-issues.md) records one confirmed controller interface discrepancy with a working input recipe. [Archive selections](../archive-options.json) retain both additional Markdown documents, the redirect plan and results. No disposable Markdown remains to classify. No archiving or publication performed.

## Round 2 disassembly — pass-002, manual exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This counts the user-authorized batch exception. The original evidence standard supports 131087 bytes across 851 regions. The remaining byte has a manual decision record only. All 851 prior regions match pass-001 unchanged.

**Prior evidence.** The physical complement of the saved regions including the header was exactly `[[83743, 1]]` (decimal offset and length), [0x1471F,0x14720), PRG bank 10, CPU $870F in [10,11,14,15]. The $60 follows JMP $CB1D and precedes the separate $8710 entry. [Reference and pattern checks](redirect/r1/checked.txt) and [redirect review](redirect/r1/results.md) leave isolated RTS versus residue unresolved. R1-870F remains blocked as an inference, R1-AF07 remains rejected. No ready leads or new tests.

**Authorization.** The user explicitly waived structural proof for this one byte within the ten-byte batch limit. map.annotate added unlabeled region 853 as generic Data of unknown meaning, Manual provenance and zero structural confidence. No claim of execution, reachability or padding. Revisit if independent evidence appears.

Internal counts are 31106 code and 99982 data including text and 16 header bytes. The observed column counts instruction bytes in the saved map from prior [scenarios](scenarios.json), including artificial runs. No new gameplay, research or trace coverage.

|8 KiB PRG|Code|Data|Unknown|Observed|
|---|---:|---:|---:|---:|
|0|0|8192|0|0|
|1|0|8192|0|0|
|2|0|8192|0|0|
|3|0|8192|0|0|
|4|1035|7157|0|474|
|5|5444|2748|0|1282|
|6|0|8192|0|0|
|7|0|8192|0|0|
|8|0|8192|0|0|
|9|5564|2628|0|3186|
|10|2658|5534|0|1224|
|11|0|8192|0|0|
|12|0|8192|0|0|
|13|1388|6804|0|1014|
|14|8174|18|0|2276|
|15|6843|1349|0|1671|

Internal map.validate passed before and after annotation. Saved state, current export and [validated checkpoint map](../maps/pass-002.json) match SHA-256 afc28c7f3e47266a8cab4857a1af46396c93529af3f45d948ed49fb91db23773. [Generated source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) lists one confirmed controller interface discrepancy NES-001 with a workaround, no new findings or blockers. Next review the current commentary against pass-002 and verify editorial fidelity before final acceptance.

## Round 2 commentary complete for pass-002

Preserved [round 1 commentary](round-1/commentary/) before preparing the current baseline. All 852 entries and 1138 unit records reviewed across 131088 bytes. [Source](../commentary/source/game.asm#L8419) explains the one-byte Manual Data exception at 83743 without inferring execution or purpose. [Handoff](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md), [byte-identical verification](../commentary/verification.json) and [refreshed reading copy](../commentary/reading-after.asm). No deferred readability work, new leads or toolkit issues. Final editorial acceptance pending.

## Round 2 redirect closure — pass-002

Verified all 852 [checkpoint regions](../maps/pass-002.json) are contiguous and disjoint across [0,131088). Exact unknown complement `[]`, 131088/131088 classified including the single authorized Manual Data exception. Region 853 covers [0x1471F,0x14720), PRG 10, CPU $870F in [10,11,14,15].

Reused the [rejection review](redirect/r1/results.md) and [checks](redirect/r1/checked.txt) on unchanged premises. R1-870F remains blocked as an inference. The transfer and adjacent entry bound the byte, but neither a return contract nor a distinctive pattern resolves isolated RTS versus residue. Execution remains unproven. R1-AF07 remains rejected because the variant gate precedes the count increment and reset clears the count, supporting the indexed offsets over a handler. No new research or experiments. [Ledger](leads.json) records no added, updated or ready leads. Final editorial acceptance pending.

## Round 2 final editorial acceptance — pass-002

[Final review](../commentary/progress.md#final-editorial-acceptance-for-pass-002) clarified the damage routine’s carry result and retained the unresolved Manual Data exception at physical 83743. Strict commentary.py audit passed for 852 regions and 1138 unit records. [Fresh byte-identical verification](../commentary/verification.json) passed and the [reading copy](../commentary/reading-after.asm) was refreshed. No editorial backlog or new toolkit issues.

## Terminal coordinator handoff — round 2, pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Map coverage is complete under the explicit batch exception. Structural evidence covers 131087 bytes. The sole Manual Data byte at [83743,83744) remains ambiguous between an isolated RTS and residue. The [decision](investigation.md) and [prior rejection review](redirect/r1/results.md) retain the limits of that inference. No new leads or execution claims. The [ledger](leads.json) has no ready follow-up.

Both configured validators passed. The [checkpoint](pass-002-verification.json), exported map, state and both current commentary inputs agree on the map hash. The [strict audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the final source and unchanged input ROM. The [reading copy](../commentary/reading-after.asm) matches the expanded source. All 852 reviewed regions match the physical inventory. No editorial work remains.

[Archive options](../archive-options.json) preserve the game profile, exception, redirect plan and conclusions, and prior commentary handoffs. All 16 Markdown files accounted for under the toolkit selection rules. Only the three superseded copies of commentary instructions are explicitly omitted. No archive, cleanup or publication performed. [NES-001](toolkit-issues.md) remains a nonblocking controller interface discrepancy.

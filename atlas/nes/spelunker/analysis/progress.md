# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no prior checkpoint or leads.

## Round 1 disassembly handoff, pass-001, incomplete

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 bytes unknown).

Rounding hides one unresolved byte, file $2408 (bank 1 CPU $A3F8). Isolated second RTS after score subtraction, no direct entry. Check synthetic returns and split-pointer contracts in redirect. Full commentary and editorial review pending. No incoming leads. All 95 regions have static evidence and comments. No raw baseline classification. Physical PRG windows [0,1,2,3] fixed.

|Storage|Code|Other classified|Unknown|Sampled instruction bytes including patches|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG0|7745|447|0|3212|
|PRG1|4304|3887|1|1969|
|PRG2|422|7770|0|372|
|PRG3|11|8181|0|10|
|CHR0|0|8192|0|0|
|Total|12482|28493|1|5563|

[Investigation](investigation.md) covers vectors, forced branches, four dispatch tables, static helpers and data consumers. [Replay](scenarios.json) and [gameplay](gameplay.md) cover title, lift, pickups, falls and respawn naturally, then checkpoint scroll, boat, pyramid, congratulations, second adventure and game over under RAM edits. Natural windows account for 4243 bytes. All 2799 sampled instruction starts including artificial branches agreed with static decoding. No claim of complete play or compatibility.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical to workspace ROM. map.validate passed, [state](state.json) saved and [current](../maps/current.json) exported, [checkpoint map](../maps/pass-001.json) SHA-256 4bf9b3778c019b75a858d636d5c9b1693548b1f5500e485709d64b0c605c6026, [source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 commentary active

Input pass-001, no formal leads produced by disassembly. Review all classified regions.

## Round 1 commentary handoff, pass-001

All 95 classified regions reviewed. [Inventory](../commentary/review.json) includes 198 code units, 52 non-code structures and one explained unknown. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](../commentary/verification.json) complete. No map, state or coverage changes. File $2408 remains unresolved. [Redirect notes](../commentary/uncertainties.md) also identify references to the platform strips and blast sites. [Scope](../commentary/progress.md) complete for current-source readability. Whole-ROM classification and final editorial review remain open. No toolkit issues found, see [report](toolkit-issues.md).

## Round 1 redirect active

Input pass-001 and reviewed commentary. No incoming lead IDs. Investigate file $2408 and both data consumers from commentary.

## Round 1 redirect handoff, pass-001

[Leads](leads.json) r1-platform-strips and r1-blast-sites ready together for disassembly review. Label five and ninety existing Data bytes, retaining two generic suffix bytes. Zero newly proposed or accepted coverage bytes. [Review and exact complement](redirect/r1-dispatch/review.md) blocks r1-extra-return on structural ambiguity at file [$2408,$2409), PRG1 CPU $A3F8. Unchanged pass-001 totals and verification. [Artificial blast](redirect/r1-dispatch/lastsite.json) adds 115 sampled starts, union 2914 including patches. Optional flare wait timed out. No toolkit issues found, see [report](toolkit-issues.md).

## Round 2 disassembly active

Input pass-001. Review r1-platform-strips and r1-blast-sites, align two scratch pointer map labels with commentary. Preserve r1-extra-return review.

## Round 2 disassembly handoff, pass-002, incomplete

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 bytes unknown).

[Investigation](investigation.md#pass-002) verified r1-platform-strips and r1-blast-sites, 95 previously classified bytes now labeled. Two trailing bytes retained as generic Data. AdvanceSecondary and AdvanceThird align with commentary. Fixed banks [0,1,2,3], 96 Static regions with evidence and comments. [r1-extra-return review](redirect/r1-dispatch/review.md) still applies to sole unknown file $2408, PRG1 CPU $A3F8. No new contract distinguishing an isolated RTS from residue.

|Storage|Code|Other classified|Unknown|Sampled instruction bytes including patches|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG0|7745|447|0|3433|
|PRG1|4304|3887|1|1969|
|PRG2|422|7770|0|372|
|PRG3|11|8181|0|10|
|CHR0|0|8192|0|0|
|Total|12482|28493|1|5784|

[Recount](r2/verify.py) includes the previous artificial blast trial. Reused [scenarios](scenarios.json) through ending, harder replay and game over, 2914 sampled starts including patches, 2144 natural starts covering 4243 bytes. No unchanged gameplay repeats.

map.validate passed. [State](state.json) saved, [current](../maps/current.json) exported and [pass-002](../maps/pass-002.json) SHA-256 655ec865616365771eb2f5cd117e10ab9c169e4308732b39e003a34e9ce7e1df [verified byte-identical](pass-002-verification.json). Full current-source commentary next, including the new labels and generic suffix in [source](../generated/pass-002/game.asm). No toolkit issues found, see [report](toolkit-issues.md).

## Round 2 commentary active

Input pass-002. Carry forward reviewed pass-001 source and incorporate accepted data refinements.

## Round 2 commentary handoff, pass-002

[Reviewed source](../commentary/source/game.asm) complete for all 96 classified regions. [Inventory](../commentary/review.json) covers 198 code units, 53 other classified units and the explained unknown. Preserved [round 1](round-1/commentary/) and updated [platform strips, blast sites and suffix](../commentary/progress.md). [Fresh verification](../commentary/verification.json) matched all 40,976 bytes. [Reading copy](../commentary/reading-after.asm) refreshed. No map or coverage changes. [File $2408](../commentary/uncertainties.md) remains unresolved, no new structural leads. Editorial audit pending. No toolkit issues found, see [report](toolkit-issues.md).

## Round 2 redirect active

Input pass-002 with current commentary. Both data refinements accepted. Check applicability of r1-extra-return review and any new evidence.

## Round 2 redirect handoff, pass-002, incomplete

[Rejection review](redirect/r2-helpers/review.md) and [full Code reconciliation](redirect/r2-helpers/check.txt) include 51 helper starts beyond the prior 6099. The walking sampler provides no structure-specific read. [Leads](leads.json) has zero ready, two verified and r1-extra-return blocked. Zero proposed or accepted bytes in redirect. Only file [$2408,$2409), fixed PRG1 CPU $A3F8, remains ambiguous. Pass-002 counts, commentary, verification and [scenarios](scenarios.json) unchanged. No actionable revised test. No toolkit issues found, see [report](toolkit-issues.md).

## Coordinator rejection review and final editorial acceptance in progress

I checked both redirect reviews against the [stack and dispatch results](redirect/r1-dispatch/audit.txt), [decoder reconciliation](redirect/r2-helpers/check.txt), their scripts and the current TryDebit, SeedHud, dispatch, scratch helper and SampleRom source. The successful debit and restored score paths share the first RTS. The second byte could implement an independent empty routine, but it has neither a distinct operation like the static helpers nor a vector slot like the other empty returns. The dispatch loads replace scratch results. The possible sliding read treats adjacent instructions alike. It cannot isolate a data object. The first RTS is required, so the apparent pair cannot support a uniform non-code range. This is a role ambiguity even allowing static entries without live callers. Neither forced entry nor more visits to the same systems would resolve it. I accept the [pass-002 rejection](redirect/r2-helpers/review.md) and terminal incomplete disposition, pending editorial and verification checks. No new lead IDs.

## Round 2 terminal handoff — classification incomplete

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 bytes unknown).

The percentage is rounded. The only residual is file [$2408,$2409), fixed PRG1 CPU $A3F8. The [rejection review](redirect/r2-helpers/review.md) stands. [Leads](leads.json) r1-platform-strips and r1-blast-sites verified, r1-extra-return unresolved, none ready. Reopen only on a supported independent entry or layout inference. No active phase remains.

[Pass-002](../maps/pass-002.json) is current. Store and portable map validated. Verified the baseline and both checkpoint reports against ROM and map hashes. [Final editorial acceptance](../commentary/editorial-audit.md) covers 97 regions and 252 units. The [audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the [current assembly](../commentary/source/game.asm) and all 40,976 original bytes. The [reading copy](../commentary/reading-after.asm) matches expansion of that source. See [uncertainties](../commentary/uncertainties.md) and [scenarios](scenarios.json) for limits on semantics and gameplay. No toolkit issues found, see [report](toolkit-issues.md).

[Archive options](../archive-options.json) account for all 19 Markdown files under analysis and commentary, preserving both redirect plans and reviews and the earlier commentary handoff. Three redundant copies of the commentary instructions are marked for omission. The US release profile is documented in [gameplay](gameplay.md). No archive, cleanup or publication performed.

## Round 3 disassembly handoff, pass-003

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

This total includes one user-authorized exception. Independent structural evidence covers 40,975 bytes. Before editing, map.load and map.validate restored and checked pass-002. ROM identity and map hashes matched [pass-002 verification](pass-002-verification.json). The entire loaded complement was exactly `[[9224,1]]` in decimal offset and length. Region 97 now records that byte as unlabeled Manual Data of unknown meaning at file [$2408,$2409), fixed PRG1 CPU $A3F8. The [review](redirect/r2-helpers/review.md) still leaves a separate RTS and residue plausible. Structural confidence is zero. No reachability claim. All 96 Static regions are unchanged.

|Storage|Static code|Static other|Manual Data|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG0|7745|447|0|0|
|PRG1|4304|3887|1|0|
|PRG2|422|7770|0|0|
|PRG3|11|8181|0|0|
|CHR0|0|8192|0|0|
|Total|12482|28493|1|0|

[Investigation](investigation.md#pass-003) retains r1-extra-return as unresolved and both consumer leads as verified. [Scenarios](scenarios.json) unchanged, 4,243 naturally sampled instruction bytes and 5,784 including patches. [State](state.json) reloaded and validated after saving. [Current export](../maps/current.json) matches [pass-003](../maps/pass-003.json), SHA-256 307d516bbdbd9e401e2a6c3fb9f242069576297258a376bdb8f345f7e28a2085. [Fresh rebuild](pass-003-verification.json) matched all 40,976 bytes. Hand off [source](../generated/pass-003/game.asm#L4527) for current commentary and editorial checks. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

## Round 3 commentary handoff, pass-003

Preserved [round 2](round-2/commentary/). [Review](../commentary/editorial-audit.md) complete for 97 regions and 252 units. [File $2408](../commentary/source/game.asm#L6111) remains unlabeled Manual Data of unknown meaning, possibly an independent RTS or residue. No new leads or deferred source. [Fresh rebuild](../commentary/verification.json) matched all 40,976 bytes and [reading copy](../commentary/reading-after.asm) refreshed. Coordinator strict audit pending redirect closure. No toolkit issues found, see [report](toolkit-issues.md).

## Round 3 redirect closure, pass-003

[State](state.json), [current map](../maps/current.json) and [pass-003](../maps/pass-003.json) agree. The exact complement changed from `[[9224,1]]` to `[]` solely through the user-authorized Manual Data fallback. All 40,975 Static bytes are unchanged. At file [$2408,$2409), fixed PRG1 CPU $A3F8, the [source](../commentary/source/game.asm#L6111) and [prior check](redirect/r2-helpers/check.txt) preserve the [rejection](redirect/r2-helpers/review.md). Both debit paths return at $A3F7 and SampleRom can cross neighboring code equally. A separate RTS and residue remain plausible. No reachability claim.

[Leads](leads.json) unchanged with two verified, r1-extra-return blocked and none ready. No experiments or new proposals. Zero bytes accepted in redirect. Coordinator strict audit next. No toolkit issues found, see [report](toolkit-issues.md).

## Round 3 terminal handoff, pass-003

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Coverage is complete under the user exception. Structural evidence covers 40,975 bytes. Only file offset 9224, length 1, is Manual Data of unknown meaning. The [conclusions](investigation.md#pass-003) preserve the competing interpretations. The prior rejection still applies. No lead is ready and no further research is scheduled.

Both store and portable map validated. The [pass-003 verification](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) passed. The frozen baseline and inventory agree with the current map. All 97 regions and 252 units are reviewed. The [commented source](../commentary/source/game.asm) rebuilt [byte-identically](../commentary/verification.json) and its [reading copy](../commentary/reading-after.asm) is current. See [review](../commentary/editorial-audit.md), [uncertainties](../commentary/uncertainties.md), [leads](leads.json) and [scenarios](scenarios.json). No toolkit issues found, see [report](toolkit-issues.md).

[Archive options](../archive-options.json) retain the exception and verified US game profile. All 25 Markdown files are accounted for under the archive selection rules. Nine additional documents preserve the redirect work and earlier commentary handoffs. Only six redundant copies of instructions are marked for omission. No archive, cleanup or publication performed.

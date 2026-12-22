# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized MMC3 workspace (identity in workspace.json), no prior checkpoint or leads. Worker dis1 owns baseline and classification. Pending verified output and gameplay checklist.

### Round 1 disassembly handoff — incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Verified baseline then pass-001 and refined [pass-001-reviewed](pass-001-reviewed-verification.json), map SHA256 db95991a2a1042ae341acff96dad0724a1e47672ed1aacccd945ee8c628f2713. Internal validation and export succeeded, generated/pass-001-reviewed byte-identical. 25,275 code and 236,881 noncode bytes. 619/619 evidence entries, 58 labels. Commentary pending. 4,820 unique observed instruction starts cover 10,194 bytes including artificial samples and alternate entries (10,178 in primary Observed regions). No leads consumed. See investigation.md, scenarios.json and pass1 scripts. One open question, bank 10 $BEA8 password setup fragment vs tail data [15EB8,15EBC). No terminal decision. [Toolkit report](toolkit-issues.md), no toolkit issues found.

|Physical bank|Code|Noncode|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–9 each|0|8192|0|
|10|1611|6577|4|
|11|938|7254|0|
|12|5570|2622|0|
|13|3377|4815|0|
|14|6903|1289|0|
|15|6876|1316|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

## Round 1 — commentary underway

[Disassembly](pass1/handoff.md) produced no ready lead IDs. Input pass-001-reviewed.

### Round 1 commentary results

[Current-source review and verification](c1/handoff.md) complete across the existing map. Four bytes remain structurally unresolved as [documented for redirect](../commentary/uncertainties.md). No changes to the map, input or execution totals. Final editorial audit pending.

## Round 1 — redirect underway

Input pass-001-reviewed and c1 verified commentary. No lead IDs consumed or produced by commentary. Investigate exact four-byte complement.

### Redirect 1 — pass-001-reviewed

[Review and evidence](redirect/r1-tail/handoff.md). Derived downstream raw X/Y contract and confirmed during Continue. Lead password-payload-xy ready for independent review. Four Static code bytes proposed, zero accepted this phase, [89784,89788) still unknown. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — disassembly underway

Input pass-001-reviewed plus password-payload-xy from redirect/r1-tail. Independent review pending.

## Round 2 disassembly — structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Review](pass2/handoff.md) verified password-payload-xy. Region 620 [89784,89788) Static X/Y setup matches adjacent writer and actual transfer source after header increment. No entry established. All 619 previous regions unchanged, 620/620 with evidence. [Pass-002](pass-002-verification.json) validated and byte-identical, internal and exported map SHA256 c9c3b19b858f8eb99f0d28b93c56a9cc40068065a0f3caccb49c6b2409eb6b6f. [Routes reused](scenarios.json), unchanged 4,820 observed instruction starts covering 10,194 bytes including artificial runs. Commentary refresh and editorial review pending. [Toolkit report](toolkit-issues.md), no toolkit issues found.

|Physical bank|Code|Noncode|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–9 each|0|8192|0|
|10|1615|6577|0|
|11|938|7254|0|
|12|5570|2622|0|
|13|3377|4815|0|
|14|6903|1289|0|
|15|6876|1316|0|
|CHR 0–15 each (8 KiB)|0|8192|0|
|Total|25279|236881|0|

## Round 2 — commentary underway

Input pass-002. Carry forward c1 and review password-payload-xy changes.

## Round 2 — redirect underway

Input pass-002, c2 verified review, no new lead IDs. Check zero complement and outstanding evidence.

## Round 2 — redirect complete

[Audit and handoff](redirect/r2-check/handoff.md), input pass-002 unchanged. Exact complement empty, 262160/262160 accepted. Reconciled all retained fetch summaries against map and inspected all five ending selector chains and ranking overlap. No conflict or new proposal. No new execution. Verification and counts unchanged. [No toolkit issues found](toolkit-issues.md). Editorial review pending.

## Round 2 terminal handoff — whole ROM complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) remains current. Both map validators passed. The physical partition contains 25,279 code bytes and 236,881 non-code bytes. [Commentary handoff](c2/handoff.md) and [final editorial findings](../commentary/editorial-audit.md) cover the [reading copy](../commentary/reading-after.asm). [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed, 620 reviewed regions and 1,001 reviewed units, byte-identical rebuild. No pending review.

[Lead history](leads.json) ends with password-payload-xy verified, no new proposals. [Redirect](redirect/r2-check/handoff.md) reconciled fetches without establishing execution of the fragment. [Gameplay](scenarios.json) includes RAM-assisted later stages and two ending pages. Natural completion and [other semantic questions](../commentary/uncertainties.md) remain unproven. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) preserve both rounds' handoffs, research plan and earlier commentary findings. Only duplicate prior instructions are marked for omission. No archive or publication performed.

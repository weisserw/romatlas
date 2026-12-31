# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is initialized state, no prior checkpoint or leads. Baseline pending.

Baseline verified by inspect and baseline, byte identical SHA-256 as workspace.json. [Baseline map](../maps/baseline.json) is export-only. Vectors at file $2000A select reset $FFC0, NMI/IRQ $8002. Start effective PRG [0,1,14,15]. Reset serializes $1A to MMC1 then JMP ($8000), pointer $809B. Working from initialized empty state.

### Round 1 discovery and gameplay

Static-only [vector discovery](d1/vectors.jsond) returned 24 candidates within budget, no diagnostics. The local [control-flow walk](d1/find.py) extends it using bank-pair JMP interfaces, the $8350 dispatcher that consumes the stacked JSR address, $8473 two-byte return-address adjustment, and two sound indirect jumps. Reject false table continuations at $8D6E, $B050 and $B36F (mask 3, direct JSR, direct branch respectively). $CD30 in pair 1 loops while nonzero and borders the $CD32 indexed offsets. Do not continue through that table.

Normal [team menu](d1/pick.png), [kickoff](d1/drive.png), [possession](d1/move.png) reached. Separate artificial [victory](d1/win.png) via main mode 6, stage $0F, score 2–0. Routes, contextual fetches, RAM, edge evidence and frame counts are retained by stem in d1. Inputs after snapshot restore always explicit. No leads on entry.

### D1 pass-001 handoff — incomplete

[Verification](pass-001-verification.json) confirms a byte-identical [assembly rebuild](../generated/pass-001/game.asm) against input SHA-256 a8f1547feb640c1e4dfef299da8c70e441783f0d50a40ee7dedaf722d3f83e9a. map.validate, map.save and map.export succeeded. [Internal state](state.json), [current map](../maps/current.json) and [checkpoint](../maps/pass-001.json) match SHA-256 47e206c7d211987185e3db6bfab89bd860f4ab7717b45e7d4119870556314762. The [baseline](baseline-verification.json) was independently verified first.

[Investigation](investigation.md#d1-structural-batch) documents reset aliases, inline dispatch, data review, ambiguous residuals and confidence limits. [Gameplay](gameplay.md) and [scenarios](scenarios.json) record normal and artificial routes including live USSR play, Brazil kickoff, victory and cast. Sampled ROM starts 5120 unique, 4267 natural plus 853 artificial-only. No incoming leads. Every mapped region has evidence. Full readability and editorial coverage are deferred to commentary. Review overlapping BIT entries using the alternate paths recorded in the evidence. Redirect should test alternate carry and constant-return contracts in pair 0, the null JMP interface slot and three isolated returns in pair 5. No independent entry or format proof yet for these residuals. Whole-ROM classification remains incomplete despite rounding. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262149 / 262160 bytes classified; 11 bytes unknown).

Internal map, 1139 regions with evidence. Code 37403, data including header and CHR 224746. Regions with Observed provenance cover 10473 physical bytes.

|Physical unit|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7647|543|8190|2|
|PRG 1|5884|2305|8189|3|
|PRG 2|4740|3452|8192|0|
|PRG 3|26|8166|8192|0|
|PRG 4|2542|5650|8192|0|
|PRG 5|26|8166|8192|0|
|PRG 6|1110|7082|8192|0|
|PRG 7|173|8019|8192|0|
|PRG 8|2553|5639|8192|0|
|PRG 9|400|7792|8192|0|
|PRG 10|3530|4656|8186|6|
|PRG 11|1957|6235|8192|0|
|PRG 12|6763|1429|8192|0|
|PRG 13|26|8166|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|26|8166|8192|0|
|CHR 0 (4 KiB)|0|4096|4096|0|
|CHR 1 (4 KiB)|0|4096|4096|0|
|CHR 2 (4 KiB)|0|4096|4096|0|
|CHR 3 (4 KiB)|0|4096|4096|0|
|CHR 4 (4 KiB)|0|4096|4096|0|
|CHR 5 (4 KiB)|0|4096|4096|0|
|CHR 6 (4 KiB)|0|4096|4096|0|
|CHR 7 (4 KiB)|0|4096|4096|0|
|CHR 8 (4 KiB)|0|4096|4096|0|
|CHR 9 (4 KiB)|0|4096|4096|0|
|CHR 10 (4 KiB)|0|4096|4096|0|
|CHR 11 (4 KiB)|0|4096|4096|0|
|CHR 12 (4 KiB)|0|4096|4096|0|
|CHR 13 (4 KiB)|0|4096|4096|0|
|CHR 14 (4 KiB)|0|4096|4096|0|
|CHR 15 (4 KiB)|0|4096|4096|0|
|CHR 16 (4 KiB)|0|4096|4096|0|
|CHR 17 (4 KiB)|0|4096|4096|0|
|CHR 18 (4 KiB)|0|4096|4096|0|
|CHR 19 (4 KiB)|0|4096|4096|0|
|CHR 20 (4 KiB)|0|4096|4096|0|
|CHR 21 (4 KiB)|0|4096|4096|0|
|CHR 22 (4 KiB)|0|4096|4096|0|
|CHR 23 (4 KiB)|0|4096|4096|0|
|CHR 24 (4 KiB)|0|4096|4096|0|
|CHR 25 (4 KiB)|0|4096|4096|0|
|CHR 26 (4 KiB)|0|4096|4096|0|
|CHR 27 (4 KiB)|0|4096|4096|0|
|CHR 28 (4 KiB)|0|4096|4096|0|
|CHR 29 (4 KiB)|0|4096|4096|0|
|CHR 30 (4 KiB)|0|4096|4096|0|
|CHR 31 (4 KiB)|0|4096|4096|0|

Unknown file offsets $01D2A, $01D2B, $03229, $0322A, $0322B, $1402B, $1402C, $1402D, $14380, $14395, $14503.

## Round 1 — commentary in progress

Input pass-001, byte-identical. Coordinator reported rounded percentage and 11 unknown bytes before commentary. No redirect batch yet.

### C1 commentary handoff — pass-001

[Current-source review](../commentary/progress.md#round-1-handoff-pass-001) covers all 1,145 physical scaffold entries, including notes on all 11 unknown bytes. No deferred classified ranges. [Assembly](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json) and [byte-identical verification](../commentary/verification.json) are local. Source checks include response arithmetic at line 2951, extended roster bounds at 12488, the timed ending at 20343, memo glyphs and buffer aliases at 23443 and league ranking at 24426. The source hash is 62d20ae58318c144fbe9c7020dc1de455d1d6c1fa7385f841c8d37a544716af1. Baseline, checkpoint and input hashes unchanged. [Unresolved meanings and redirect tests](../commentary/uncertainties.md) preserve the exact six residuals. No classification, execution or gameplay changes. Final editorial audit remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect in progress

Input pass-001 / C1. No prior lead IDs. Coordinator checked reading copy multiplication, message decoding, ending, roster and memo paths including C1 repairs.

### R1 redirect handoff — pass-001 / C1

[Review](redirect/r1/review.md), [tests and ledger](redirect/r1/results.txt), [leads](leads.json). R1-01 $1402B–D packed null veneer, R1-02 $03229–B zero-result routine, R1-03 $01D2A–B alternate carry producer. Eight proposed static bytes, none accepted in redirect. All 11 remain unknown pending disassembly. $14380, $14395, $14503 remain ambiguous between duplicate returns and separators. [Artificial timed ending](redirect/r1/review.md#additional-gameplay-evidence) added 324 sampled physical starts within existing code, total 5444 including 4267 natural. No state, ROM or source changes. No toolkit issues found in R1, no blockers in [report](toolkit-issues.md). Scratch 188 KiB, disk free 19 GiB. Next review the three leads together in disassembly.

## Round 2 — disassembly in progress

Input pass-001, C1 and R1-01 through R1-03 for independent review.

### D2 pass-002 handoff — incomplete

[Review](investigation.md#d2-static-review) verifies R1-01 through R1-03 as static code (+8). [Map validation, save and export](d2/results.txt) succeeded. [State](state.json), [current](../maps/current.json) and [checkpoint](../maps/pass-002.json) match SHA-256 4ab20f41699d498d392f093cf12727fea146f05d7934c782864902eb9f87c7b1. [Verification](pass-002-verification.json) confirms [assembly](../generated/pass-002/game.asm) byte identical to input a8f1547feb640c1e4dfef299da8c70e441783f0d50a40ee7dedaf722d3f83e9a. C2 should review CompareSearchSide, ReturnChoiceZero and NullBankSlot plus full current source. Only unknowns are $14380, $14395 and $14503 in PRG 10, possible return stubs or separators.

Reused [routes](scenarios.json) from D1 and R1 including natural command play and artificial later matches, victory, cast and timed ending. No new run or execution claims. Sampled ROM starts 5444, including 4267 natural and 1177 artificial-only. No distinct milestone suggests evidence for the remaining returns. [Report](toolkit-issues.md) — no toolkit issues found. Disk free 19 GiB, scratch 188 KiB.

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

All 1142 regions carry evidence. Code 37411, data 224746. Observed provenance 10473 bytes. Physical counts below group identical CHR pages by count.

|Unit|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7649|543|8192|0|
|PRG 1|5887|2305|8192|0|
|PRG 2|4740|3452|8192|0|
|PRG 3|26|8166|8192|0|
|PRG 4|2542|5650|8192|0|
|PRG 5|26|8166|8192|0|
|PRG 6|1110|7082|8192|0|
|PRG 7|173|8019|8192|0|
|PRG 8|2553|5639|8192|0|
|PRG 9|400|7792|8192|0|
|PRG 10|3533|4656|8189|3|
|PRG 11|1957|6235|8192|0|
|PRG 12|6763|1429|8192|0|
|PRG 13|26|8166|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|26|8166|8192|0|
|CHR 0–31 each|0|4096|4096|0|

## Round 2 — commentary in progress

Input pass-002 after acceptance of R1-01 through R1-03. Rounded percentage and three unknown bytes reported before C2.

### C2 handoff, pass-002

[Full current-source review](../commentary/progress.md) complete, [fresh rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Prior commentary preserved under round-1/commentary. No classification or replay changes. [Three unresolved bytes](../commentary/uncertainties.md) in PRG 10 remain for redirect. Final editorial audit pending. [Report](toolkit-issues.md) records no toolkit issues found. Free disk 19 GiB, scratch 188 KiB.

## Round 2 — redirect in progress

Input pass-002 and C2, R1-01 through R1-03 accepted. Coordinator inspected changed entries, scene indexing and awards.

[R2 plan](redirect/r2/plan.md) tests implicit return destinations, biased indexing, local handler boundaries and F2 operands on pass-002 after review of the R1 evidence. No classification changes.

### R2 handoff — pass-002 / C2 incomplete

[Rejection review](redirect/r2/review.md), [exact complement](redirect/r2/results.txt), [motion and origin bounds](redirect/r2/tracks.txt) and [leads](leads.json). No ready leads, zero proposed or accepted. File $14380, $14395 and $14503 in PRG 10 [0,1,10,11] still admit empty stubs and separators. The second F2 after a hold in motion 4 uses the same fixed hook. No supported return synthesis, biased data read or slot rule distinguishes the three cases. Code 37,411, data 224,746, unknown 3. Prior gameplay evidence retained, no new runs. Current commentary and byte-identical verification unchanged. Final editorial audit pending. [Report](toolkit-issues.md) — no toolkit issues found. Disk free 19 GiB, scratch 188 KiB. Coordinator review required.

### Coordinator rejection decision — pass-002

Accepted [R2 review](redirect/r2/review.md) after checking [R1 direct references](redirect/r1/results.txt), [stack and boundary controls](redirect/r2/results.txt), [motion operands](redirect/r2/tracks.txt), [part 12](redirect/r2/part17.txt) and C2 ReadMotionParameters through NoMotionArguments and OriginDelta through AnimationAndTeamData. A 20-byte stride predicts $C385 where both remaining dispatch words directly name $C384. It cannot independently settle either $C370 or $C385. Seven F2 arguments take two values but the hook call is fixed to $C4F2 and control resumes in the reader. The independently based directory at $C4F4 supplies no backward record. The mixed tile run only counters a universal return rule. Neither physical alignment nor single-byte repetition distinguishes a separator from an empty stub at these three sites. Unlike the accepted constant-result helper, the only proposed contract is the return itself. No corrected inference or discriminating test remains. Stop structural work incomplete. Final editorial acceptance pending on C2 with R2 record bounds.

## Terminal handoff — round 2, incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

The percentage rounds up. Independent interval check of [state](state.json) confirms 37,411 code and 224,746 data bytes with evidence and no overlap. File offsets $14380, $14395 and $14503 remain unresolved in PRG 10. See the decision above and [lead history](leads.json). All three R1 proposals verified in D2, none added in R2. No pending phase or blocker. Reopen only with a discriminating contract or corrected inference.

[Pass-002](../maps/pass-002.json) matches the state, exported map and both C2 frozen inputs. [Checkpoint verification](pass-002-verification.json) and [final commentary verification](../commentary/verification.json) are byte-identical. [Final editorial acceptance](../commentary/progress.md#final-editorial-acceptance-after-r2) supersedes pending audit notes. [Audit](../commentary/audit.json) passed for 1,145 regions and 2,340 units. Final source SHA-256 3e2a0042cbac914279473ac1fa2be8ebf15daf7ecbe67ea63ad0a8cc6bca1a2b. Checked [reading copy](../commentary/reading-after.asm) including animation stream commands, hold handling and origin bounds. [Gameplay](scenarios.json) includes RAM-assisted endings, with 5,444 distinct sampled instruction starts including 4,267 natural. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive selection](../archive-options.json) retains both research plans and reviews, the D1 handoff and prior commentary conclusions. Only duplicate round-one operating instructions are explicitly omitted. The US title and year are documented in [gameplay](gameplay.md). No archive or publication performed.

## D3 pass-003 handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes three manual fallback bytes. Evidence-backed coverage remains 262,157 bytes (37,411 code and 224,746 data including header and CHR). Mapped data totals 224,749 bytes. All 1,142 original regions are unchanged. The other three annotations document the exception.

The user explicitly authorized this batch to waive structural proof only for the exact remaining physical ranges `[[82816,1],[82837,1],[83203,1]]` (decimal offset and length including header). Rechecking the internal complement against [pass-002](../maps/pass-002.json) before editing confirmed exactly these three singletons, below the ten-byte limit. Each could be an empty RTS stub or a separator. [R2 review](redirect/r2/review.md) remains valid. Added unlabeled generic Data via map.annotate, Manual provenance, confidence 0, meaning unknown. No code, execution or padding inference follows.

|Region|File offset|Length|CPU alias in PRG [0,1,10,11]|Remaining ambiguity|
|---|---|---|---|---|
|1143|$14380|1|$C370|The proposed 20-byte stride fails at the third handler.|
|1144|$14395|1|$C385|Both upper selectors target $C384. A fourth handler is unproven.|
|1145|$14503|1|$C4F3|Both F2 arguments use $C4F2. The directory begins at $C4F4.|

[Lead history](leads.json) unchanged. R1-01 through R1-03 remain verified and R2 supplied no ready leads. No new research or gameplay. [Prior routes](scenarios.json) retain 5,444 sampled starts including 4,267 natural. Observed provenance remains 10,473 bytes.

Internal validation and export validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) match SHA-256 `c1b4ba5897daef99ed0840fb553d2c0027468d55d4867b0035ed2159783739c3`. [Rebuild](pass-003-verification.json) byte-identical to unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk free 19 GiB, scratch 188 KiB. D3 complete under the user exception. Current-source commentary and editorial review for pass-003 remain separate.

[Retained fallback conclusions](fallback.md). Physical bank totals count fallback separately from supported data.

|Unit|Code|Supported data|Manual fallback|Mapped|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG 0|7649|543|0|8192|0|
|PRG 1|5887|2305|0|8192|0|
|PRG 2|4740|3452|0|8192|0|
|PRG 3|26|8166|0|8192|0|
|PRG 4|2542|5650|0|8192|0|
|PRG 5|26|8166|0|8192|0|
|PRG 6|1110|7082|0|8192|0|
|PRG 7|173|8019|0|8192|0|
|PRG 8|2553|5639|0|8192|0|
|PRG 9|400|7792|0|8192|0|
|PRG 10|3533|4656|3|8192|0|
|PRG 11|1957|6235|0|8192|0|
|PRG 12|6763|1429|0|8192|0|
|PRG 13|26|8166|0|8192|0|
|PRG 14|0|8192|0|8192|0|
|PRG 15|26|8166|0|8192|0|
|CHR 0–31 each|0|4096|0|4096|0|

## Round 3 — C3 accepted, redirect closure

D3 pass-003 to C3 pass-003. [Commentary](../commentary/progress.md) covers all 1,145 regions and 2,340 units. [Verification](../commentary/verification.json) byte-identical. No leads consumed or produced. Coordinator checked the refreshed reading copy through packed motion headers, inline dispatch, shared returns, holds and resume, plus nibble selection, palette indexing and portrait descriptors. The three Manual annotations retain the R2 uncertainty. No unreviewed ranges. [Report](toolkit-issues.md) — no toolkit issues found. R3 limited to closure under the user exception, with no renewed research. Final editorial acceptance pending.

### R3 closure

Sorted [state](state.json) intervals cover [pass-003](../maps/pass-003.json) from file offset 0 through 262,159 exactly once. The current export and checkpoint match state. The unknown complement is empty. All 1,142 prior regions remain unchanged. Coverage includes 37,411 code bytes, 224,746 supported data bytes and the three [Manual exceptions](fallback.md) in PRG 10. The [R2 decision](redirect/r2/review.md) stands. Dispatch selectors 2 and 3 share a target and the argument hook remains fixed. Empty stubs and separators remain indistinguishable.

[Lead history](leads.json) records no new or updated IDs, no ready leads and zero bytes proposed or accepted in R3. No experiments or new structural claims. Final editorial audit pending.

## Round 3 terminal handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the explicit batch exception. Evidence supports 262,157 bytes. The other three bytes at decimal offsets 82816, 82837 and 83203 are each one byte of Manual Data by user authorization. Their original roles remain unresolved as [documented](fallback.md). The [R2 review](redirect/r2/review.md) still applies. [Execution and gameplay](scenarios.json) unchanged. [R3](leads.json) closed without new leads.

[State](state.json) and [export](../maps/current.json) passed both validators and match the [checkpoint](../maps/pass-003.json) and frozen commentary inputs. [Checkpoint verification](pass-003-verification.json) and [fresh final rebuild](../commentary/verification.json) matched the original ROM SHA-256 a8f1547feb640c1e4dfef299da8c70e441783f0d50a40ee7dedaf722d3f83e9a. [Final review](../commentary/progress.md#final-editorial-acceptance-after-r3) and [strict audit](../commentary/audit.json) passed for all 1,145 regions and 2,340 units, superseding pending notes. Checked [reading copy](../commentary/reading-after.asm) against source SHA-256 9e520cc89534e3f669f30b0e1d5735f2fc333e4963468c7d9aefe333a86fcfb1.

[Archive options](../archive-options.json) account for all 25 Markdown files under the toolkit selection contract. Ten additional documents include the fallback and earlier handoffs. Six duplicate historical instruction files are marked for omission. Preserved the [US game profile](gameplay.md#us-release-metadata). No archive, cleanup or publication performed. [Report](toolkit-issues.md) — no toolkit issues found. Disk free 19 GiB, scratch 188 KiB.

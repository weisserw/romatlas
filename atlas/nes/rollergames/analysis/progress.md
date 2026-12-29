# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress
Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 disassembly, pass-001, incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Counts from [internal state](state.json). Eight KiB physical banks, data includes header, image and text. Fetch bytes are the subset of classified code backed by sampled execution.

|Bank|Code|Data|Classified|Unknown|Fetch bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG00|3858|4334|8192|0|438|
|PRG01|1887|6305|8192|0|0|
|PRG02|0|8192|8192|0|0|
|PRG03|0|8192|8192|0|0|
|PRG04|0|8192|8192|0|0|
|PRG05|2546|5646|8192|0|112|
|PRG06|7158|1032|8190|2|2377|
|PRG07|6611|1581|8192|0|495|
|PRG08|952|7240|8192|0|823|
|PRG09|0|8192|8192|0|0|
|PRG10|2775|5417|8192|0|997|
|PRG11|0|8192|8192|0|0|
|PRG12|3203|4989|8192|0|2678|
|PRG13|303|7889|8192|0|114|
|PRG14|6143|2048|8191|1|3341|
|PRG15|5863|2328|8191|1|2992|
|CHR00|0|8192|8192|0|0|
|CHR01|0|8192|8192|0|0|
|CHR02|0|8192|8192|0|0|
|CHR03|0|8192|8192|0|0|
|CHR04|0|8192|8192|0|0|
|CHR05|0|8192|8192|0|0|
|CHR06|0|8192|8192|0|0|
|CHR07|0|8192|8192|0|0|
|CHR08|0|8192|8192|0|0|
|CHR09|0|8192|8192|0|0|
|CHR10|0|8192|8192|0|0|
|CHR11|0|8192|8192|0|0|
|CHR12|0|8192|8192|0|0|
|CHR13|0|8192|8192|0|0|
|CHR14|0|8192|8192|0|0|
|CHR15|0|8192|8192|0|0|
|Total|41299|220857|262156|4|14367|

[Pass record](pass1/record.md) covers evidence, anchors, lead outcomes and open bytes. [Routes](scenarios.json) and [trace aggregates](pass1/complete.json) distinguish normal and edited states. Internal validation and [portable map](../maps/pass-001.json) validation succeeded. [Generated assembly](../generated/pass-001/game.asm) verified byte-identically in the [checkpoint report](pass-001-verification.json). No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


## Round 1 — commentary in progress

Input pass-001, verified map 07e1a5e159eb8ec0bb8aca35f4e2c9f5856a834083990141b4d4257ff9150347. No lead IDs consumed or produced in disassembly. Four open singleton questions in [handoff](pass1/record.md). Coordinator checked the physical complement and reported the rounded percentage before commentary.

## Round 1 — commentary handoff

[Commentary progress](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json). All 1,256 scaffold entries received current-source review, including honest notes on the four unknowns. No structural change to pass-001 and no new execution claims. Final commentary rebuild byte-identical. [Questions](../commentary/uncertainties.md) for redirect concern the four $60 singletons at physical $CDEA, $D0D6, $1C174 and $1F891. No toolkit issues found. Final editorial acceptance pending.

Round 1 commentary complete on pass-001, no lead IDs consumed or produced. [All-bank handoff](../commentary/progress.md) and [byte-identical source verification](../commentary/verification.json) at 07c49eac66333be24a6f153bb3585de7cb52e9c2a836d6347acbf99c29c3a0e6. Reading refreshed, editorial acceptance pending. No toolkit issues found.

## Round 1 — redirect in progress

Input pass-001 and [commentary questions](../commentary/uncertainties.md), no existing leads.

## Round 1 redirect handoff, r01

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Incomplete. Input [pass-001](pass-001-verification.json) and [commentary 07c49eac](../commentary/verification.json). No edits to classification, map, ROM or source. No proposed or accepted bytes. [Rejection review and exact ledger](redirect/r01/review.md) and [graph audit](redirect/r01/audit.txt) examine alternatives to direct entry, including the known return peers, mode and stack contracts, independently bounded stage and graphic groups, and PRG aliases. [Leads](leads.json) added R01-0CDEA, R01-0D0D6, R01-1C174 and R01-1F891 for the corresponding singleton offsets, all blocked, none ready. [Scenarios](scenarios.json) include the final actor reveal and terminal Start gate on artificial branches. These are research samples, separate from the saved map execution counts. No remaining actionable method identified. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Coordinator rejection review and final editorial acceptance in progress

I checked the [r01 reasoning](redirect/r01/review.md), [reference and peer results](redirect/r01/audit.txt), [fetch samples](redirect/r01/contexts.txt) and pass-001 assembly. DispatchInline consumes the return address. Extending the eleven exit words would overlap the first team graphic and target a PPU mirror. CallStageDisplay returns to the summary caller via a balanced bank switch. The twelve-stage display and suffix arrays independently support the later start. ClearDescending returns before the third byte in question and DispatchStageClear starts after the fourth. The intervening mode path already returns. Comparing all four as one pattern reinforces a spare-return hypothesis but they occupy different boundaries and have no shared control contract. The 38 adjacent RTS peers have independent entry evidence, unlike these gaps. No matching non-code run or tag convention supports generic data. Lack of sampled execution alone would settle none of these claims. A live caller is unnecessary, but neither the one-byte decoding nor location provides an independent role. The selector, bank and stack tests leave no concrete improved method on this evidence. I accept terminal incomplete for structural investigation at pass-001, with no interrupted phase or ready lead. Final editorial acceptance remains separate.

## Round 1 — final editorial acceptance

[Editorial handoff](../commentary/progress.md), [audit](../commentary/audit.json), [reading copy](../commentary/reading-after.asm). Pass-001 unchanged. Final audit passed with 1,256 reviewed entries, 1,996 unit records and a fresh byte-identical rebuild after restoring two displaced return lines. Source hash prefix 430ee2fb. Incorporated the r01 findings for R01-0CDEA, R01-0D0D6, R01-1C174 and R01-1F891. All four remain structurally unknown and no new leads were produced. No toolkit issues found.

## Terminal handoff — round 1, pass-001, classification incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounding hides four unresolved $60 bytes at file $0CDEA, $0D0D6, $1C174 and $1F891. [r01 review](redirect/r01/review.md) and [lead history](leads.json) retain the four dispositions. No ready lead or outstanding worker task remains. The [execution checklist](scenarios.json) distinguishes edited runs from normal gameplay. Neither a natural victory nor full staff text was verified.

Both configured store and portable map validation returned ok. The internal state, pass-001 map, current map and frozen commentary copies match SHA-256 07e1a5e159eb8ec0bb8aca35f4e2c9f5856a834083990141b4d4257ff9150347. [Editorial acceptance](../commentary/progress.md) supersedes the pre-editorial source hash. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed byte-identically for 430ee2fb7d1090b60b5a94239e85379de655c5d730dcf2465aca1347344c172c. Checked source against [reading copy](../commentary/reading-after.asm), 1,256 reviewed regions and 1,996 unit records covering exactly the classified bytes. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 21 GiB free, no scratch directory.

[Selection](../archive-options.json) retains the extra pass record, redirect plan and rejection review alongside the default documents. No disposable Markdown required omission. Archive execution, publication and cleanup were not performed.

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's four-byte batch exception. 262156 bytes retain structural evidence. The other 4 are user-authorized generic Data with unknown meaning, Manual provenance and confidence 0.0 because their structural role is unresolved. The [pass-001 map](../maps/pass-001.json) complement including header matched exactly before map.annotate. Each range below has length one. All four $60 values could be isolated RTS instructions or standalone data. The [redirect review](redirect/r01/review.md) found no decisive contract.

|File offset|Decimal|Bank and CPU view|Prior ambiguity|Lead|
|---|---:|---|---|---|
|$0CDEA|52714|PRG06 $8DDA|Exit words end before this byte and team graphics start after it.|R01-0CDEA|
|$0D0D6|53462|PRG06 $90C6|The tail jump bypasses it and the stage array begins one byte later.|R01-0D0D6|
|$1C174|115060|PRG14 $C164|ClearDescending already returned before this gap.|R01-1C174|
|$1F891|129169|PRG15 $F881|The life mode already returned and stage clear dispatch begins next.|R01-1F891|

The [four historical leads](leads.json) remain blocked on proof. No new leads, experiments or execution claims. [Scenario evidence](scenarios.json) unchanged with 14367 sampled fetch bytes. All 1252 prior regions are unchanged. IDs 1253–1256 carry only the authorized fallback.

|Physical bank|Code|Data including fallback|Fallback|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG00|3858|4334|0|0|
|PRG01|1887|6305|0|0|
|PRG02|0|8192|0|0|
|PRG03|0|8192|0|0|
|PRG04|0|8192|0|0|
|PRG05|2546|5646|0|0|
|PRG06|7158|1034|2|0|
|PRG07|6611|1581|0|0|
|PRG08|952|7240|0|0|
|PRG09|0|8192|0|0|
|PRG10|2775|5417|0|0|
|PRG11|0|8192|0|0|
|PRG12|3203|4989|0|0|
|PRG13|303|7889|0|0|
|PRG14|6143|2049|1|0|
|PRG15|5863|2329|1|0|
|CHR00–15 each|0|8192|0|0|
|Total|41299|220861|4|0|

[Store](state.json) and [portable checkpoint](../maps/pass-002.json) validation passed. Store, checkpoint and [current export](../maps/current.json) share SHA-256 c9f89fa2fe9b4ee9814471ebd1cde28085d3fbe78449fd87bdda8581d4cc348a. The [generated assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). Input hash unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 21 GiB free, no scratch directory. Commentary and editorial checks for pass-002 remain separate.

## Round 2 redirect closure

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Checked [pass-002](../maps/pass-002.json) c9f89fa2 and [commented source](../commentary/source/game.asm) a46ad921 against the [handoff](../commentary/progress.md) and [byte-identical verification](../commentary/verification.json). The [r01 review](redirect/r01/review.md) still applies. The exit words and stage numbers exclude the two PRG06 gaps. The PRG14 and PRG15 paths already return before their gaps. At each boundary a detached RTS and an unrelated literal remain possible without an independent entry or record contract. The [four singletons](../commentary/uncertainties.md) count as Manual Data at confidence 0.0 solely under the user's exception.

[Leads](leads.json) R01-0CDEA, R01-0D0D6, R01-1C174 and R01-1F891 remain blocked on structural evidence. No leads added, updated or ready. Redirect proposed and accepted zero bytes. No new experiments or reachability claims. Final editorial acceptance remains pending.

## Round 2 terminal handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The disassembly, commentary and redirect workers ran in sequence. [Commentary](../commentary/progress.md) took pass-002 to source a46ad921 before redirect, with no leads consumed or produced. Redirect retained the four r01 dispositions above. Final acceptance checked every changed boundary against the preserved source. The [strict editorial audit](../commentary/audit.json) passed for 1,256 reviewed regions and 2,000 unit records covering the entire image. The [fresh commentary rebuild](../commentary/verification.json) and [pass-002 checkpoint](pass-002-verification.json) both matched the original ROM. The [reading copy](../commentary/reading-after.asm) contains the verified source. The frozen commentary state and map match pass-002 exactly.

Coverage is complete under the explicit user exception only. The 262,156 evidence-backed bytes are unchanged. Manual Data covers exactly [[52714,1],[53462,1],[115060,1],[129169,1]] in decimal file offsets and lengths. Each $60 remains ambiguous between a standalone literal and a possible return. No additional structural or gameplay claim follows. [Conclusions](investigation.md), [review](redirect/r01/review.md) and [source uncertainties](../commentary/uncertainties.md) retain the distinction.

Checked all 17 Markdown paths against the toolkit selection contract. [Archive options](../archive-options.json) preserve the game profile, fallback record, pass record, r01 plan and review, and both previous commentary handoff documents. Only the three superseded copies of commentary instructions are selected for omission. No archive, cleanup or publication performed. 21 GiB free, no scratch directory. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No pending phase.

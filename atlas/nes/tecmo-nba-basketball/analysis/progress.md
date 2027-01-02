# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly active

Input initialized workspace, no prior checkpoint or leads. Baseline pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (393219 / 393232 bytes classified; 13 bytes unknown).

Internal state counts include 55785 code and 337434 non-code (including the header and CHR). All 1292 regions have evidence, 91 labels. Editorial review pending. Execution sampled 6336 unique PRG instruction starts out of 25704 classified, including 5063 ordinary (10829 bytes) and 1273 additional artificial-only (2711 bytes). Remaining 42245 code bytes Static. No incoming leads in leads.json.

| Physical PRG 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
|0|0|8192|0|
|1|3069|5123|0|
|2|0|8192|0|
|3|700|7492|0|
|4|0|8192|0|
|5|4456|3736|0|
|6|6497|1691|4|
|7|3729|4463|0|
|8|2445|5747|0|
|9|665|7527|0|
|10|7292|898|2|
|11|5746|2445|1|
|12|6704|1485|3|
|13|2219|5972|1|
|14|4663|3529|0|
|15|7600|590|2|
|Header|0|16|0|
|CHR 0–31 each (8 KiB)|0|8192|0|

[Contracts and data review](d1/evidence.md) • [Scenarios](scenarios.json) • [Game](gameplay.md) • [Traces and inputs](d1/routes.jsonl). Title, preseason action, scoring, team/player records and automatic regular season confirmed. RAM shortcuts independently demonstrated overtime, final stats, playoffs and championship scroll. No natural late-season claim. Static discoveries exhausted straightforward dispatch closure. Later action sampled more already-classified paths.

[Baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both byte-identical. Internal map.validate and portable validation passed. [Map](../maps/pass-001.json) SHA-256 64bf4b1b40d5a2069929632b374207bf31edf2b81c60d357269b04f71f349212. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next phase should review the current source. Redirect should check alternate entry and indexed extents in these physical gaps, with pair conventions in evidence.md. At D879–D87A pair 3 CPU 9869, B1 86 could load (86),Y before the ASL table path at 986B. Check callers and uses of 86, plus alternate pointer interpretation. Remaining bytes all 60. C0F4 follows menu tiles, C441 follows a JMP, 149D0 follows a JMP, 15F20 precedes the 9F11 indexed constants, 16236 precedes A227 dispatch, 187BC–187BD follow paired actor constants, 1928F and 1A119 follow tail calls, 1E177 precedes E168 constants, 1ED8F follows the banked JMP at ED7C. Check indexing and independent return contracts or repeated compiler patterns across equivalent JMP exits. An isolated RTS encoding or absence of an edge alone does not distinguish code from data. No promising direct button route to these individual bytes. This is an easy-gain handoff, not terminal exhaustion.

## Round 1 · Commentary active

Input pass-001 verified. No formal lead IDs consumed or produced. Coordinator confirmed internal count and printed rounded percentage. Review all classified source.

## Round 1 · Commentary accepted, redirect active

Input and output pass-001 unchanged. [Commentary handoff](../commentary/progress.md) covers all 1,303 regions including 11 gaps. [Verification](../commentary/verification.json) byte-identical on source 241ff9f660c387257c7f5ebe6ec460711b9a45ec4b5e3100711f7fdff5050e3b. Coordinator followed AdvanceBracket from completion masks through successor traversal to participant lookup, MultiplySigned through sign correction and ExpandPackedScreen through control pairs, source-relative copy and buffered writes in [reading copy](../commentary/reading-after.asm). Alias and wrapping literal corrections confirmed. No lead IDs consumed or produced. Redirect from [open questions](../commentary/uncertainties.md) and exact complement above. No toolkit issues found.

## Round 1 redirect • pass-001 unchanged • handoff to disassembly

ROM classification: 100.00% (393219 / 393232 bytes classified; 13 bytes unknown).

No prior leads. [R1-S and R1-T](leads.json) ready. [Ledger and rejection review](redirect/r1/review.md) links the unchanged verified input, 11 gaps, bounds, comparative controls and recipes. Proposed 8 Static code bytes, accepted 0 during redirect. High confidence D879–D87A plus corrected F53F–FE96 schedule data evidence. Independently assess weaker post-JMP return candidates C441, 149D0, 15F20, 1928F, 1A119 and 1ED8F. Outside proposals C0F4, 16236, 187BC–187BD and 1E177 still ambiguous. No concrete further test identified pending review. [Scenarios](scenarios.json) now include staff roll and return to menu, 54 new artificial switchable starts within classified code. See review for commentary corrections. Pass-001 verification and commentary byte-identical reports still apply, no source or map edits. Final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Disassembly active

Input pass-001, R1-S and R1-T for independent review. Preserve the earlier commentary for migration.

## Round 2 disassembly • pass-001 → pass-002 • incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

55794 code, 337434 non-code. All 1311 regions evidenced, 93 labels. [R1-S and R1-T](leads.json) verified, no new IDs. [Review and evidence](d2/review.md) covers the regular-side prefix D879–D87A, corrected schedule attribution F53F–FE96, six inferred detached returns and an additional indirect dispatch peer at 16236. Nine new Static bytes, no new reachable-path claim.

| Physical PRG 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
|0|0|8192|0|
|1|3069|5123|0|
|2|0|8192|0|
|3|700|7492|0|
|4|0|8192|0|
|5|4456|3736|0|
|6|6500|1691|1|
|7|3729|4463|0|
|8|2445|5747|0|
|9|665|7527|0|
|10|7294|898|0|
|11|5747|2445|0|
|12|6705|1485|2|
|13|2220|5972|0|
|14|4663|3529|0|
|15|7601|590|1|
|Header|0|16|0|
|CHR 0–31 each (8 KiB)|0|8192|0|

[Scenarios](scenarios.json) reused through staff roll and menu return. [Trace check](d2/check.txt) adds 54 artificial-only starts (110 bytes). Sampled 6390 of 25712 starts, 5063 ordinary (10829 bytes) and 1327 additional artificial-only (2821 bytes). 42144 Static code bytes. No further productive gameplay route identified.

Internal and portable map validation passed. [Map](../maps/pass-002.json) matches state and current, SHA-256 b871acd4e78ca1610d0701da4664d9e43147e0d0ebb4583faefb6eae6cb45bed. [Source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Commentary unchanged pending migration, including the [redirect corrections](redirect/r1/review.md) on prompt width, page XOR and zero-width sends. Recheck source after observed region splits. Open C0F4, 187BC–187BD and 1E177 still ambiguous between return bytes and adjacent data or padding. Redirect should weigh the newly accepted post-jump evidence against these different boundaries. Editorial acceptance pending.

## Round 2 · Commentary active

Input pass-002. R1-S and R1-T accepted in disassembly. Percentage printed. Preserve round 1 before migrating.

## Round 2 · Commentary accepted, redirect active

Pass-002 unchanged. [Handoff](../commentary/progress.md) and [byte-identical verification](../commentary/verification.json) after preserving [prior commentary](round-1/commentary/progress.md). No new lead IDs. In the [reading copy](../commentary/reading-after.asm) coordinator checked the 165-key calendar search and page reconstruction, playoff versus regular participant handling, score doubling and the repaired page toggles and tile widths. Review the three remaining boundaries against the new comparative evidence and [uncertainties](../commentary/uncertainties.md). No toolkit issues found.

## Round 2 redirect • pass-002 unchanged • incomplete for coordinator review

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

[Exact complement and rejection review](redirect/r2/review.md) • [results](redirect/r2/results.txt) • [matched bytes](redirect/r2/peers.txt) • [leads](leads.json). R1-S and R1-T verified history retained, no ready IDs consumed, added or updated. Proposed 0 bytes, accepted 0 this phase. C0F4, 187BC–187BD and 1E177 remain ambiguous. Independent prompt copy, coordinate controls, paired exits, alignment and split immediate checks narrow interpretations without identifying an extra data or code role. No credible remaining recipe identified. [Gameplay](scenarios.json) reused through staff and menu return. Current [map verification](pass-002-verification.json), [commentary](../commentary/progress.md) and [byte-identical verification](../commentary/verification.json) unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Final editorial acceptance pending.

## Round 2 · Coordinator rejection review accepted, editorial acceptance active

Pass-002 unchanged. Reviewed [R2 reasoning](redirect/r2/review.md), [controls](redirect/r2/results.txt), [local matches](redirect/r2/peers.txt), [comparison method](redirect/r2/check.py), [R1 references](redirect/r1/results.txt) and [accepted evidence](d2/review.md) against the current listing. Prior withholding of $60 cases precludes treating their frequency as proof. The positive common feature of the seven inferred stubs is an adjacent stack-compatible jump at a delimited exit, absent here. A live caller is not required.

* C0F4. QueuePrompt and WriteRectangleRow select exactly ten bytes per address. The duplicate letters at pair zero 872C end before FF there. A ten-tile boundary identifies neither the suffix nor a separate return. The independent 8107 example has six bypasses across the dispatch, unlike this display.
* 187BC and 187BD. FilterOpeningActor takes the indexed path only for Y below two, with four two-byte planes. ChooseOpeningRow returns on both paths before the planes. Neither spare byte inherits a return contract. Repeated coordinate and sprite bytes elsewhere have supporting planes or tuples. The doublet also matches known return pairs, so neither a joint nor a mixed reading wins.
* 1E177. UploadColumnAttributes exhausts seven rows and returns. PlanEndShortDivision illustrates a second return that independently completes a sign bypass. Here no comparable second operation is apparent. The six camera constants start one byte later, and other short tables have varied alignment. Local alignment remains possible.

These comparisons exclude particular extensions only. No positive alternative supports a narrower classification or discriminatory next test. Accepted terminal structural incompleteness, no further ready IDs. Prior broad progression includes staff and menu return. Final editorial review still required.

## Round 2 · Terminal handoff — structural classification incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

The displayed percentage rounds up. Final [pass-002](../maps/pass-002.json) has 55,794 code and 337,434 non-code bytes. C0F4, 187BC–187BD and 1E177 remain unknown after [rejection review](redirect/r2/review.md) and the coordinator check above. Both [leads](leads.json) verified, none ready, no unresolved productive test or blocked phase. The seven inferred returns remain lower-confidence static interpretations. See the round 2 bank and execution counts above.

[Editorial handoff](../commentary/progress.md) and [audit](../commentary/audit.json) accepted all 1,314 regions and 2,067 units. [Reading copy](../commentary/reading-after.asm) contains the full [source](../commentary/source/game.asm), SHA-256 655df0bbb9abdc63401d3ad0f29d4e3e8a16473b09653359277ba3c66a7cdfc1 for game.asm. [Commentary](../commentary/verification.json) and [generated checkpoint](pass-002-verification.json) rebuilt byte-identically. Coordinator revalidated internal and portable maps, reverified generated source, matched frozen inputs, checked scenario evidence paths and confirmed original ROM SHA-256 e94ca84505098185858bfaac91e9f196052d3aa4b33e01927d6916c8bb22ce50. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) account for all 23 Markdown files under analysis and commentary against scripts/archive.py. Ten additional documents selected, four omitted (superseded edit instructions and duplicate workflow files). [Game metadata sources](gameplay.md) checked. Archive preparation only. No archive, publication or cleanup performed.

## Round 3 disassembly · pass-002 → pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data of unknown meaning for the four bytes at $C0F4, $187BC–$187BD and $1E177. Internal and portable complements both matched [[49396,1],[100284,2],[123255,1]] before editing. [Manual annotations and prior review](d3/review.md) preserve the ambiguity between returns, data and padding after the prompt, after the actor planes and before the camera constants. The map counts 55,794 code and 337,438 non-code. Evidence supports 393,228 bytes. Four Manual bytes have zero confidence and count only under this exception. All 1,311 prior regions remain unchanged, with three fallback records added.

| 8 KiB PRG bank | Code | Evidence-backed non-code | Manual Data | Unknown |
|---|---:|---:|---:|---:|
|0|0|8192|0|0|
|1|3069|5123|0|0|
|2|0|8192|0|0|
|3|700|7492|0|0|
|4|0|8192|0|0|
|5|4456|3736|0|0|
|6|6500|1691|1|0|
|7|3729|4463|0|0|
|8|2445|5747|0|0|
|9|665|7527|0|0|
|10|7294|898|0|0|
|11|5747|2445|0|0|
|12|6705|1485|2|0|
|13|2220|5972|0|0|
|14|4663|3529|0|0|
|15|7601|590|1|0|
|Header|0|16|0|0|
|CHR 0–31 each|0|8192|0|0|

[Leads](leads.json) R1-S and R1-T remain verified, none ready. No new scenarios or redirect work. [Execution sample](d2/check.txt) remains 6,390 of 25,712 starts including 1,327 artificial-only. Internal and portable validation passed. State and current match [pass-003](../maps/pass-003.json), SHA-256 baf868b7416b20e8c335029d4f2a370c85e4202fcc578a1897e79c7560891b38. [Generated source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Current-source editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · Commentary accepted, redirect closure active

Pass-003 unchanged. [Readability handoff](../commentary/progress.md) and [fresh verification](../commentary/verification.json) accepted. Preserved the [round 2 tree](round-2/commentary/progress.md). All 1,314 region bounds, kinds and evidence match the map. The three generic regions carry reviewed local explanations. All 2,067 named units have matching source anchors. In the reading copy I followed the counted event payload and zero wrap, impulse damping and reversal, contact sign masks, inclusive row copy, opening player selection and near camera latch. No remaining readability gaps identified. No leads consumed or produced. Close redirect against the empty complement without reopening research.

## Round 3 · Terminal redirect handoff

After [commentary acceptance](../commentary/progress.md), checked [pass-003](../maps/pass-003.json), [state](state.json) and [current map](../maps/current.json). Each covers 393,232 bytes exactly once. Unknown complement `[]`. [R1-S and R1-T](leads.json) remain verified. No ready, added or updated IDs. Redirect proposed and accepted zero bytes.

The [user-authorized exception](d3/review.md) covers only decimal physical offset and length pairs `[[49396,1],[100284,2],[123255,1]]`. These four Manual generic Data bytes remain ambiguous between returns, data and padding. Evidence supports 393,228 bytes. The [round 2 review](redirect/r2/review.md) still applies. No new experiments or research cycle. Final editorial audit and verification remain with the coordinator.

## Round 3 · Terminal coordinator handoff, pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Map coverage is complete under the explicit user exception. Evidence supports 393,228 bytes. The [four Manual Data bytes](d3/review.md) at decimal physical offset and length pairs [[49396,1],[100284,2],[123255,1]] retain unknown meaning. Return instructions, independent data and padding remain possible. No change to the earlier rejection findings or reachability claims. No pending leads or editorial work.

Revalidated internal state and the [portable map](../maps/current.json) with the configured release binary. All prior records match pass-002. [Checkpoint verification](pass-003-verification.json) and [commented source verification](../commentary/verification.json) passed byte-identically. Original ROM SHA-256 e94ca84505098185858bfaac91e9f196052d3aa4b33e01927d6916c8bb22ce50 unchanged. Frozen inputs match state and map. [Final review](../commentary/progress.md) and [strict audit](../commentary/audit.json) accepted 1,314 regions and 2,067 units. [Reading copy](../commentary/reading-after.asm) contains the final source. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) account for 29 Markdown files under the archive.py selection rules. Thirteen additional documents retained, including both prior commentary handoffs and the fallback review. Seven omissions cover superseded edit instructions and duplicate phase instructions. Rechecked [game metadata](gameplay.md) against the US cartridge PRG CRC and Coach mode description. Ready for archive. No archive execution, cleanup, publication or toolkit edits.

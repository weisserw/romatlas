# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized input 52cf4ada…1302, no prior checkpoint or leads. Verification pending.

## Pass 001 • incomplete, verified

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

[Internal map](state.json) contains 27,154 code bytes (8,079 Observed including artificial scenarios, 19,075 Static) and 366,077 non-code (145,868 Data, 131,072 Image, 89,121 Padding, 16 Text). Header 16/0 classified/unknown, PRG 00–13 and 15–31 each 8192/0, PRG 14 8191/1, CHR 00–15 each 8192/0. [Bank ledger](pass1/banks.md). Execution, readability and editorial gates separate. No incoming lead IDs or failed leads.

[Scenarios](scenarios.json), [log](pass1/play.log) and [gameplay](gameplay.md) record routes, gains and evidence. Normal 1P clay progressed from 244 traced instruction offsets at boot to 717 at menu, 1147 at match load, 1921 during serve and 2535 by scrolling rally. Additional routes cover profiles, Continue, two-controller grass, artificial hard-court final and champion. Later matches use the same engine. Broad play yielded no flow into the residual. [Static evidence](pass1/evidence.md) covers dispatcher, bank assumptions, boundaries and independent contracts.

Only file $1CFF8 (PRG 14, CPU $CFE8 with [0,1,14,15]) remains unknown. $60 between unconditional JMP $CFC2 and next menu handler, no established inbound edge. Redirect should assess structural return versus spare byte using independent menu layout evidence. Rounding to 100% does not complete classification. Proceed to current-source commentary.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical to input SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302. map.validate succeeded before save and export, checkpoint validated and rebuilt [map](../maps/pass-001.json) SHA-256 c2b44cb29f56ac19e988912fc44f4b7491625317ef8f47cdb1e6592a1751e57b to [source](../generated/pass-001/game.asm). [Toolkit issues](toolkit-issues.md) records one confirmed protocol mismatch NES-01, no suspected bugs, missing features or blockers. Use full buttons arrays.

## Round 1 — commentary active
Input pass-001 verified, one unknown at $1CFF8. No incoming redirect leads. Full initial readability review pending.

## Round 1 • commentary complete on pass-001

[Source and scope](../commentary/progress.md) • [review](../commentary/review.json) • [reading copy](../commentary/reading-after.asm) • [verification](../commentary/verification.json). All 773 entries and 13,568 instructions reviewed, including bank-aware names for inline dispatch, scoring, sound streams and computer control. No deferred classified ranges. Byte-identical SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302. No new scenarios or changes to classification or execution. No incoming or produced lead IDs. [Redirect question](../commentary/uncertainties.md) remains file $1CFF8 only, between the menu footer jump and the next state. Check independently supported end-of-handler layouts. Some gesture, rating and asset meanings remain tentative. Final editorial audit pending. [Toolkit issues](toolkit-issues.md) retains one confirmed mismatch NES-01, no suspected issues, missing features or blockers.

## Round 1 — redirect active
Input pass-001 and verified commentary 794fc432…98d7. No existing lead IDs. Investigate $1CFF8 and review remaining avenues.

## Round 1 redirect • pass-001 incomplete
[Review and exact ledger](redirect/r1-footer/review.md) • [decoded comparisons](redirect/r1-footer/check.log) • [leads](leads.json). Compared stack and dispatch contracts, JMP/RTS analogues including backward branches, data references, alignment and state writers. No ready IDs, zero bytes proposed or accepted. Only $1CFF8 in PRG 14 remains ambiguous between a detached RTS and spare storage. No revised test survived review. No map, source, coverage or gameplay changes. [Toolkit report](toolkit-issues.md) retains one confirmed mismatch NES-01, no suspected bugs, missing features or blockers.

## Round 1 — coordinator review and final acceptance
I inspected [r1-footer](redirect/r1-footer/review.md), its decoded comparison log and script, and the assembly for DispatchInline, CallBankService, the menu footer and both adjacent states. Table entries $CFD9/$CFDB/$CFDD converge on a tail jump, with the next entry at $CFE9. No return to $CFE8 is installed. The nine contrasted sequences each have a separate edge to the RTS, so their shape alone fails to discriminate a vestige from spare storage here. Absence of a caller does not rule out code. The isolated $60 has neither a non-code pattern nor a supported use as data. There is no smaller interval or remaining discriminating method supported by this evidence. Accepted incomplete stop, no new round. Final editorial acceptance on unchanged pass-001 pending.

## Round 1 • final editorial acceptance passed, classification incomplete

Unchanged pass-001. [Findings](../commentary/progress.md) • [audit](../commentary/audit.json) • [fresh verification](../commentary/verification.json) • [reading copy](../commentary/reading-after.asm). Reviewed all 773 regions and 1033 unit records. Named tile and voice table bases, clarified the OAM activity flag and footer stack, and removed speculative sample categories. Source SHA-256 7098fbd28bd2040dd18fce92f2e0b4315806c7fdccf595ffde1e59f81ec368e1. Rebuild matches input SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302. [Previous source and review](notes1/pre-acceptance/) preserved. No pending editorial work, lead IDs, new execution claims or structural changes. File $1CFF8 in PRG 14 remains unknown. [Toolkit issues](toolkit-issues.md) retains one confirmed mismatch NES-01, no suspected issues, missing features or blockers.

## Round 1 terminal handoff — classification incomplete
ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

The sole unknown is $1CFF8, PRG 14 $CFE8. [Review](redirect/r1-footer/review.md) accepted above, [lead register](leads.json) has no ready leads. Checkpoint pass-001 stands. Configured store and portable map validations both returned ok. Internal, portable, checkpoint and both frozen maps share SHA-256 c2b44cb29f56ac19e988912fc44f4b7491625317ef8f47cdb1e6592a1751e57b. [Editorial acceptance](../commentary/progress.md) supersedes pending notes. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current assembly 7098fbd28bd2040dd18fce92f2e0b4315806c7fdccf595ffde1e59f81ec368e1. The linked image matches the original byte for byte and the expanded reading copy matches source. No new toolkit findings or blockers. All four additional Markdown files selected in [archive options](../archive-options.json), no disposable Markdown. No archive run.

## Round 2 disassembly • pass-002 verified under user exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

This count includes one user-authorized fallback. The 393,231 evidence-backed bytes remain unchanged, with 27,154 code (8,079 Observed and 19,075 Static) and 366,077 Static non-code. The physical complement of [pass-001](../maps/pass-001.json) was independently checked against the input size and matched exactly [[118776,1]], one byte within the ten-byte cap. The user waived structural proof for this batch only. Applied map.annotate as generic Data, Manual, confidence 0, meaning unknown, at file [$1CFF8,$1CFF9), PRG 14, CPU $CFE8 under [0,1,14,15]. The [prior review](redirect/r1-footer/review.md) found the tail jump skips $60 and no required return reaches it. Detached RTS versus spare storage remains unresolved. No new execution claims, gameplay or research. No [lead IDs](leads.json) open or attempted.

| Physical unit | Proven | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG 00–13 each | 8192 | 0 | 8192 | 0 |
| PRG 14 | 8191 | 1 | 8192 | 0 |
| PRG 15–31 each | 8192 | 0 | 8192 | 0 |
| CHR 00–15 each | 8192 | 0 | 8192 | 0 |

Validated [saved state](state.json) after reload and validated the [checkpoint map](../maps/pass-002.json). Both and [current export](../maps/current.json) share SHA-256 ba684110b392894f82c825bbd9817e11ebac63552ead5556c99a8c962fd34c5d. [Verification](pass-002-verification.json) and direct comparison confirm the [generated source](../generated/pass-002/game.asm) rebuild matches input SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302. Handoff to commentary for pass-002. [Toolkit issues](toolkit-issues.md) retains NES-01, one confirmed mismatch, no new findings or blockers.

## Round 2 • pass-002 commentary complete

[Prior commentary](round-2/commentary/) preserved. [Current review](../commentary/progress.md) covers 773 entries and 1,033 units with no deferred ranges. File $1CFF8 is Manual Data by exception. [The menu note](../commentary/source/game.asm#L14754) leaves detached RTS versus spare storage unresolved. Some rating, gesture and asset meanings remain tentative. No new execution, scenarios, lead IDs or toolkit findings. [Verification](../commentary/verification.json) matched input byte for byte, source SHA-256 dcbb375d9b4beb1ab785c9618823d58264e851d5017884de48b5ab46e7aa8bae. [Reading copy](../commentary/reading-after.asm) refreshed. Ready for redirect closure before final editorial acceptance.

## Round 2 • pass-002 redirect closed

Sorted [internal regions](state.json) cover [0,393232) exactly once. The unknown complement is `[]`. Of 393,232 bytes, 393,231 have structural support and one is Manual Data by user exception (file $1CFF8, PRG 14, CPU $CFE8 under [0,1,14,15]). The [accepted review](redirect/r1-footer/review.md) still applies. The [footer jump](../commentary/source/game.asm#L14750) excludes a required return here, leaving detached RTS versus spare storage unresolved. No new evidence, research or execution. [Lead register](leads.json) records no added, updated or ready IDs and zero bytes proposed or accepted in redirect. Ready for final editorial acceptance.

## Round 2 • pass-002 final editorial acceptance passed

[Findings](../commentary/progress.md) • [strict audit](../commentary/audit.json) • [verification](../commentary/verification.json) • [reading copy](../commentary/reading-after.asm). All 773 regions and 1,033 unit records accepted. Rebuild byte-identical and reading copy checked against source. No pending editorial work, map changes or execution claims. The sole Manual Data exception at file $1CFF8 remains unexplained.

## Round 2 terminal handoff • pass-002 accepted with one manual exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Bank counts](pass-002-banks.md) separate the 393,231 structurally supported bytes from [[118776,1]], the sole user-authorized Manual Data fallback. Original meaning remains unknown. No new reachability evidence or [ready leads](leads.json). All 772 prior map regions remain identical. The saved state, [portable map](../maps/current.json), [checkpoint](../maps/pass-002.json) and both frozen inputs match. Store and map validation passed. The [checkpoint rebuild](pass-002-verification.json) and [commented rebuild](../commentary/verification.json) both matched the original ROM.

[Strict editorial audit](../commentary/audit.json) and the toolkit editorial status check passed with 773 reviewed regions and 1,033 reviewed units. Only the exception's review record changed. The expanded [reading copy](../commentary/reading-after.asm) matches current source. The [archive options](../archive-options.json) retain the game profile, exception and seven additional documents. All 19 Markdown files are accounted for under the toolkit selection rules. Only the three historical copies of commentary instructions are marked for omission. No archive, publishing or cleanup performed. [NES-01](toolkit-issues.md) remains the sole confirmed protocol mismatch, with no suspected bugs, missing features or blockers.

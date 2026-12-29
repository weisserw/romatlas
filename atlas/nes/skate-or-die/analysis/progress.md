# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## pass-001 • Incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Only unknown is file $19595, bank 12 $9585, isolated $60 after JMP $C19D and before two four-byte tables. Redirect should examine return idioms and biased reads. No incoming leads. [Investigation and handoff](investigation.md) explains static graph, independent contracts, data inspection and remaining ambiguity. 423 Static regions with evidence and 98 labels. All 183 code regions have explicit views. Editorial review pending. 31,307 code, 99,780 non-code including 16 header bytes, 50,060 Image, 12 Text and 5,129 Padding. Header additional to PRG below.

|PRG bank|Code|Data incl. image, text, padding|Unknown|
|---|---:|---:|---:|
|0|2511|5681|0|
|1|0|8192|0|
|2|1634|6558|0|
|3|1148|7044|0|
|4|0|8192|0|
|5|0|8192|0|
|6|1384|6808|0|
|7|6240|1952|0|
|8|159|8033|0|
|9|0|8192|0|
|10|0|8192|0|
|11|0|8192|0|
|12|6539|1652|1|
|13|1000|7192|0|
|14|7012|1180|0|
|15|3680|4512|0|

[Controller and shortcut routes](scenarios.json) and [game research](gameplay.md) cover shop, practice map, ordinary Jam against Lester, pause/resume, all five events via RAM transitions, replay prompt and forced contest results. Natural sample 2,888 unique instruction starts / 6,101 instruction bytes. Combined sample 4,760 starts / 10,112 bytes. Traces have no aggregate drops. See [inspection log](pass1/inspection.txt). Baseline and classified checkpoint both validated and rebuilt byte-identically. Internal map.validate passed, map.save and map.export succeeded. [Baseline](baseline-verification.json) • [State](state.json) • [Map](../maps/pass-001.json) • [Source](../generated/pass-001/game.asm) • [Verification](pass-001-verification.json).

[Toolkit issues](toolkit-issues.md) records one confirmed controller documentation/API mismatch NES-001. Workaround uses full buttons arrays, no blocker. No toolkit edits.

## Round 1 coordinator • commentary underway

Disassembly from initialization via baseline to pass-001 verified. No lead IDs consumed or produced. Submitted the unresolved bank 12 byte for later redirect. Commentary input pass-001.

## Round 1 • commentary complete on pass-001

[Handoff](../commentary/progress.md) · [review](../commentary/review.json) · [reading copy](../commentary/reading-after.asm) · [verification](../commentary/verification.json). Input and output map/state unchanged. Reviewed 424 entries including the explanatory unknown, 938 units across all pages. Fresh rebuild byte-identical. No lead IDs consumed or produced. Editorial audit pending. Redirect should compare the ten separately targeted JMP/RTS boundaries with the [isolated byte at file $19595](../commentary/uncertainties.md).

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

## Round 1 • redirect r1-9585 on pass-001

[Exact residual, decisive artifacts and rejection review](redirect/r1-9585/review.md) · [leads](leads.json) · [late Freestyle scenario](scenarios.json). Added R1-9585 blocked. No ready leads, 0 bytes proposed or accepted. The sole unknown remains file $19595 / CPU $9585 [12,13,14,15]. Bounds on seven other indexed reads, the two reward arrays, return stack and ten JMP/RTS comparators leave the isolated $60 ambiguous. Artificial reward execution sampled the outer continuation and reaction. No remaining actionable method identified. Incomplete pending coordinator assessment. Same verified map and source. [Toolkit report](toolkit-issues.md) retains one confirmed NES-001 input mismatch, full buttons array workaround, no new issues or blocker.

## Round 1 • final commentary acceptance

Following redirect r1-9585, [editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed on unchanged pass-001 map/state with 424 reviewed regions and 938 units. Fresh verification byte-identical, reading copy refreshed. No lead IDs consumed or produced. The one-byte structural gap remains.

## Round 1 • terminal incomplete handoff

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

The percentage rounds up. Final checkpoint [pass-001](pass-001-verification.json) remains unchanged through commentary and redirect. Both store and map validate. [Editorial acceptance](../commentary/editorial-audit.md), [reading copy](../commentary/reading-after.asm) and [byte-identical verification](../commentary/verification.json) cover the current source. Natural and assisted execution samples are reported separately above and in [scenarios](scenarios.json). NES-001 has a working input workaround.

Coordinator reviewed [R1-9585](redirect/r1-9585/review.md), its decoded comparisons, indexed readers, both callers, sound wrapper and late trace. The last JMP does not push a return address. Both exits from PlayCue can return directly to the outer caller and the assisted run sampled that continuation. Unlike the ten other JMP/RTS pairs with separate entries, the lone $60 at file $19595 (bank 12, CPU $9585) has no independent control-flow or stack contract. Lack of a caller alone would not reject code. Conversely X starts at zero and increments at most three times for reads at $9586 and $958A. The bounded earlier readers cannot include the extra byte either. These constraints establish both neighboring structures without resolving a leftover RTS versus a spare literal. Neither a repeated data pattern nor a discriminating alternative test emerged. Forcing entry or replaying the same score bands would not distinguish the alternatives.

[Lead history](leads.json) has no ready work. Reopen on independent evidence for an entry, reader or layout. This concludes the workflow with structural classification incomplete. [Archive selection](../archive-options.json) retains the additional plan and review. No archive, cleanup or publication performed.

## Round 2 • pass-002 disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This map total includes 131087 evidence-backed Static bytes and 1 user-authorized Manual Data byte. The physical complement independently matched [[103829,1]] in the verified pass-001 map, saved state and current export. Only file [103829,103830) ($19595, PRG 12, CPU $9585 with [12,13,14,15]) changed via map.annotate. Meaning unknown. [R1-9585](redirect/r1-9585/review.md) remains blocked on isolated RTS versus spare literal. The user explicitly authorized generic data despite that ambiguity. No new structural or execution evidence, gameplay or lead changes.

All 423 prior regions preserved. 31307 code and 99781 non-code including the 16-byte header. Each PRG bank 0–15 has 8192 classified and 0 unknown. Only row 12 above changes to 6539 code and 1653 data. map.validate, save and export passed. [State](state.json), [current export](../maps/current.json) and [pass-002](../maps/pass-002.json) match. [Rebuild](pass-002-verification.json) byte-identical. [NES-001](toolkit-issues.md) remains nonblocking with full button arrays. Commentary handoff covers region 424 and the changed [source](../generated/pass-002/game.asm).

## Round 2 • pass-002 commentary complete

[Handoff](../commentary/progress.md) · [prior tree](round-1/commentary/) · [current inventory](../commentary/review.json) · [verification](../commentary/verification.json) · [reading copy](../commentary/reading-after.asm). All 424 entries and 938 units reviewed, no readability gaps. Byte-identical rebuild. Map and state unchanged during commentary. Region 424 records the user-authorized Manual Data fallback for file $19595. Meaning unresolved, no new evidence or lead changes. R1-9585 remains blocked. Redirect next, then final editorial acceptance.

## Round 2 • redirect closure on pass-002

Checked [pass-002](../maps/pass-002.json) against saved state and current export. All 424 intervals cover 131088 bytes exactly once. Unknown complement `[]`. The 423 prior regions match pass-001. Disassembly covered its sole gap `[[103829,1]]` with user-authorized Manual Data at file $19595, CPU $9585 [12,13,14,15].

The [current source](../commentary/source/game.asm#L11943) preserves the [R1-9585 rejection review](redirect/r1-9585/review.md) premises. The tail JMP supplies no separate return and the four reward pairs begin at $9586. Isolated RTS versus spare literal remains unresolved. No new entry, reader or layout evidence in the [handoff](../commentary/progress.md). [r2-closure](leads.json) leaves R1-9585 blocked, with no added, updated or ready leads and zero bytes proposed or accepted in redirect. Final editorial acceptance pending.

## Round 2 • final editorial acceptance on pass-002

[Editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for all 424 entries and 938 units. [Fresh rebuild](../commentary/verification.json) matched all 131088 bytes. [Reading copy](../commentary/reading-after.asm) refreshed and checked. The boundary note for region 424 preserves the user-authorized Manual Data exception and unresolved purpose. No editorial gaps or lead changes. Map and state unchanged.

## Round 2 • terminal coordinator handoff on pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Coverage is complete under the explicit batch exception. Independent structural evidence covers 131087 bytes. The user authorized Manual Data for the exact pass-001 complement `[[103829,1]]` only. At file $19595 the original role remains unresolved between an isolated RTS and a spare literal. [R1-9585](redirect/r1-9585/review.md) remains blocked as a research question. No new lead was consumed or produced. No additional execution claims.

The coordinator revalidated the store and portable map, checked that every earlier region survived unchanged, and matched the frozen commentary inputs to [pass-002](pass-002-verification.json). The [strict audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed. All 938 units partition the 424 regions and resolve to the expected labels in the [source](../commentary/source/game.asm). The [reading copy](../commentary/reading-after.asm) is current. [NES-001](toolkit-issues.md) is the sole confirmed documentation/API issue and has a workaround.

[Archive options](../archive-options.json) retain the fallback record, game profile, redirect findings and earlier editorial handoffs. All 18 Markdown paths are accounted for under the archive selection rules. The three omitted files are superseded instruction templates. No toolkit changes, archive run, cleanup or publication.

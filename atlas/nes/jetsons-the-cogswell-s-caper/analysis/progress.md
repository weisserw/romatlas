# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized workspace, no baseline or incoming leads. Verification pending.

## Round 1 disassembly — pass-001, incomplete

No incoming lead IDs. [Raw baseline](baseline-verification.json) and [checkpoint report](pass-001-verification.json) byte-identical, internal validation and portable verification passed. [Pass map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [batch log](d1/batches.log), [exact unknown complement](d1/unknown.txt) in half-open hexadecimal physical offsets. State saved to analysis/state.json and maps/current.json exported. Map SHA-256 d99f6a04c0cf26c22a4943102b98f61222d5407d1077f36f1ecb086007482df1. First monolithic annotation attempt terminated before saving, so [map.py](d1/map.py) applies 125-entry map.annotate batches and revalidates merged entries. Do not rerun over newer state.

25,296 code and 318,833 non-code storage bytes. All 2,341 regions have structural evidence, 99 labels, 118 comments. Editorial review pending. [Trace gains](d1/batches.log) are first-seen physical opcode starts in merge order. 8,052 observed PRG instruction starts covering 16,947 bytes including artificial runs, of which 4,752 starts have natural evidence. 11,944 total starts with static expansion. [Code index](d1/code.txt) uses N natural, A edited only, S static. [Scenarios](scenarios.json) cover normal title through play and patched stage, boss, dialogue and staff visits. See [gameplay](gameplay.md). No natural victory or exhaustive behavior claim. Traces include all effective bank tuples. Each map view is a representative valid tuple, static values outside the executing slot do not prove actual concurrent switch state.

[Vector discovery](d1/vectors.json) returned 78 candidates. Reset $FFF0 selects MMC3 mode 0 before jumping to $C000. NMI and IRQ use $C003/$C006. Across 16 KiB pairs, matching trailer vectors, veneer opcodes and matching direct destinations support the mirrored reset code even when not selected. $D316..$D34x switches paired slots while retaining banks 14/15. JMP veneers and handler table contracts are explicit in map.py. $D367/$C02A removes the JSR return and consumes inline words, hence no default JSR fallthrough. Static expansion followed branch paths, local direct targets and fixed targets and stopped at indirect transfers and ambiguous switches. [Data scan](d1/scan.py), indexed references and boundary checks distinguish pointer/record clusters and repeated graphics, room and sound blocks from mixed gaps. No claim of exact subformats across these aggregates. CHR review included 4 KiB page starts, middles, tails, embedded ASCII tags and instruction-like runs. $B857 in bank 2 reads via $2007 from paired MMC3 CHR selections 8/10. $B8C1 supplies six distinct offsets at 640-byte spacing, with matching headers or code and signature tails. $0580..$07FF matches physical $22010 in staff.ram and $22510 in end2.ram. These are source payloads with RAM programs, classified as binary storage, never direct CPU code views.

Redirect should inspect actor dispatch in pairs 8/9 and 10/11, e.g. $162F2 physical loads indexed state then calls $C02A. Recover table endpoints and return contracts, then connect unobserved handlers. Check $1BD8F inline $D3 dispatch, veneers' ending RTS bytes, and mixed bank 2/3 room and script gaps. These require separating indexed data from code and nonreturning dispatcher calls before automatic continuation. Narrow ordinary tests added little after distinct environments and boss. Additional boss patterns and ending outcomes not tested. [Toolkit report](toolkit-issues.md) records NES-01, one missing feature for uploaded execution views, no blocking issue or confirmed/suspected bugs.

ROM classification: 87.51% (344129 / 393232 bytes classified; 49103 bytes unknown).

|Physical bank|Code|Data incl. text/images|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 00|775|6507|910|
|PRG 01|570|4823|2799|
|PRG 02|3312|1448|3432|
|PRG 03|1828|47|6317|
|PRG 04|334|7857|1|
|PRG 05|9|8183|0|
|PRG 06|549|7022|621|
|PRG 07|9|8183|0|
|PRG 08|430|0|7762|
|PRG 09|1793|23|6376|
|PRG 10|2389|0|5803|
|PRG 11|711|23|7458|
|PRG 12|2537|4782|873|
|PRG 13|121|7566|505|
|PRG 14|5025|186|2981|
|PRG 15|4904|23|3265|
|CHR 00|0|8192|0|
|CHR 01|0|8192|0|
|CHR 02|0|8192|0|
|CHR 03|0|8192|0|
|CHR 04|0|8192|0|
|CHR 05|0|8192|0|
|CHR 06|0|8192|0|
|CHR 07|0|8192|0|
|CHR 08|0|8192|0|
|CHR 09|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|CHR 16|0|8192|0|
|CHR 17|0|8192|0|
|CHR 18|0|8192|0|
|CHR 19|0|8192|0|
|CHR 20|0|8192|0|
|CHR 21|0|8192|0|
|CHR 22|0|8192|0|
|CHR 23|0|8192|0|
|CHR 24|0|8192|0|
|CHR 25|0|8192|0|
|CHR 26|0|8192|0|
|CHR 27|0|8192|0|
|CHR 28|0|8192|0|
|CHR 29|0|8192|0|
|CHR 30|0|8192|0|
|CHR 31|0|8192|0|

## Round 1 — commentary active

Input pass-001 verified. See [disassembly handoff](d1/handoff.md). No lead IDs consumed or issued.

### Round 1 commentary batch

Prepared once from pass-001. [Source](../commentary/source/game.asm) rebuilt byte-identically after cross-linking direct control flow and RAM/table references. Finishing condition and scratch aliases, inventory and reading refresh. [Questions](../commentary/uncertainties.md) include inline dispatch endpoint tests. Map, checkpoint and execution evidence unchanged.

### Round 1 commentary handoff

[Complete for the verified pass-001 source](c1/handoff.md). Fresh byte-identical verification and reading refresh passed after the last edits. No current-source backlog. Structural unknowns, reachability and audit are separate. Continue with [the redirect questions](../commentary/uncertainties.md).

## Round 1 — redirect active

Input pass-001, [verified commentary](c1/handoff.md), no incoming lead IDs.

### R1 redirect from verified pass-001

[Research and handoff](redirect/r1/handoff.md), [exact complement](redirect/r1/ledger.tsv), [static proposals](redirect/r1/proposal.tsv) and [ready leads](leads.json). Extended ordinary return paths and two-level dispatch with explicit inline barriers, followed actor/device, room, event, IRQ and sound continuations, checked repeated islands against references. Split three position thresholds from the apparent 16D89 array. R1-flow, R1-data, R1-veneers propose 49,098 bytes for independent review, five post-JMP bytes unresolved. No map or gameplay changes. 344,129 classified, 49,103 unknown. Existing verification and scenarios unchanged. No new toolkit finding.

## Round 2 — disassembly active

Input pass-001. Review R1-flow, R1-data and R1-veneers independently using [redirect handoff](redirect/r1/handoff.md).

## Round 2 disassembly — pass-002, incomplete

[Verified checkpoint](pass-002-verification.json), [portable map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [handoff and evidence](d2/handoff.md). Internal validation, portable validation and byte-identical verification passed. State and current map SHA-256 ffb011d5eba889b4cc566e95d480c5afd95ef95e56f4d18b75ff9de29dfd61ef.

R1-flow verified 40,219 bytes including handlers and dispatch groups. Retained the $9FFF instruction across banks 8/9. R1-data verified 8,870 bytes from references and bounded patterns. R1-veneers verified 9 bytes by repeated service array endings and adjacent explicit entries. [Review output](d2/check.log). All gains Static. 61,654 code and 331,573 data bytes. All 3,225 regions have evidence, 321 labels and 492 comments. Commentary refresh pending. Reused [scenarios](scenarios.json) through patched boss, ending and staff. Observed execution unchanged at 8,052 PRG starts including 4,752 natural starts, 16,947 bytes overall. No new gameplay experiment or natural victory claim. No identified input route distinguishes the five post-JMP returns from spacers at physical $05EE8, $0790C, $13027, $13B80 and $17A81. Compare split callbacks like $18277 in redirect. [Toolkit report](toolkit-issues.md) has one nonblocking missing feature NES-01 and no confirmed or suspected bugs.

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

|Physical bank|Code|Data incl. text/images|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 00|1563|6629|0|
|PRG 01|2111|6081|0|
|PRG 02|5184|3007|1|
|PRG 03|4043|4148|1|
|PRG 04|335|7857|0|
|PRG 05|9|8183|0|
|PRG 06|871|7321|0|
|PRG 07|9|8183|0|
|PRG 08|7061|1131|0|
|PRG 09|6817|1373|2|
|PRG 10|7440|752|0|
|PRG 11|7467|724|1|
|PRG 12|3023|5169|0|
|PRG 13|490|7702|0|
|PRG 14|7468|724|0|
|PRG 15|7763|429|0|
|CHR 00|0|8192|0|
|CHR 01|0|8192|0|
|CHR 02|0|8192|0|
|CHR 03|0|8192|0|
|CHR 04|0|8192|0|
|CHR 05|0|8192|0|
|CHR 06|0|8192|0|
|CHR 07|0|8192|0|
|CHR 08|0|8192|0|
|CHR 09|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|CHR 16|0|8192|0|
|CHR 17|0|8192|0|
|CHR 18|0|8192|0|
|CHR 19|0|8192|0|
|CHR 20|0|8192|0|
|CHR 21|0|8192|0|
|CHR 22|0|8192|0|
|CHR 23|0|8192|0|
|CHR 24|0|8192|0|
|CHR 25|0|8192|0|
|CHR 26|0|8192|0|
|CHR 27|0|8192|0|
|CHR 28|0|8192|0|
|CHR 29|0|8192|0|
|CHR 30|0|8192|0|
|CHR 31|0|8192|0|

## Round 2 — commentary active

Input [pass-002](d2/handoff.md) verified, all three R1 leads accepted. Prior commentary retained for carry-forward.

## Round 2 — commentary verified, redirect active

[Handoff](c2/handoff.md) covers 28,532 instructions and 492 non-code regions on pass-002. Refreshed reading copy and byte-identical verification checked. No new lead IDs. Five isolated bytes remain for redirect.

## Round 2 redirect, incomplete

[Pass-002 rejection review and exact complement](redirect/r2/handoff.md), [lead history](leads.json). Split callback and upload searches, indexed bounds and comparison of 108 jump/return sites leave five isolated bytes ambiguous. No ready leads, no changes to classification (393,227 / 393,232), execution, verified source or toolkit findings. Coordinator review pending.

## Coordinator rejection review — pass-002

I accept [R2's localized rejection](redirect/r2/handoff.md). I inspected [the raw census](redirect/r2/results), [search implementation](redirect/r2/test.py), [decoder checks](redirect/r2/probes) and surrounding [assembly](../commentary/source/game.asm), including InstallRestCallback. The two-piece voice address materializes the silent return at $18277. No matching construction appears for these five within the measured window. This rules out that local pattern only. The $B017 coincidence in StageDataA belongs to a different pair and lacks a cross-bank reader. The indexed candidates require offsets outside the selector ranges. All five sit between a tail transfer and a separately entered instruction, including the match success branch into TYA at $13028. The 92 directly entered comparison sites cannot establish a universal epilogue convention since the path into the return is itself why they were classified. The other accepted examples have callback, table or repeated service-array evidence. The five unrelated tails share neither a repeated interface nor a distinct padding layout. An uncalled residual RTS is credible but a separating byte fits equally well. Even the same jump destinations elsewhere admit different successors. Neither role is supported independently enough, and forcing execution cannot distinguish them. No corrected inference, promising new test or unvisited progression prerequisite emerged. Retain all five unknown, no ready leads. Proceed to final editorial acceptance on the current source.

## Terminal handoff — round 2, pass-002, ROM incomplete

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

Rounding hides five one-byte holes at physical offsets $05EE8, $0790C, $13027, $13B80 and $17A81. [Per-bank totals](d2/counts.md) include 61,654 Code, 106,045 Data, 225,280 Image and 248 Text bytes. Every one of the 3,225 classified regions has evidence. [Scenarios](scenarios.json) and their evidence remain local. 8,052 observed PRG instruction starts include edited scenarios, with natural evidence for 4,752. Static classifications do not establish gameplay reach. R1-flow, R1-data and R1-veneers verified in pass-002. R2 produced no ready leads. [History](leads.json) and [rejection review](redirect/r2/handoff.md) close this investigation.

[Checkpoint](pass-002-verification.json), [portable map](../maps/current.json), state and frozen inputs agree at SHA-256 ffb011d5eba889b4cc566e95d480c5afd95ef95e56f4d18b75ff9de29dfd61ef for the map. Configured store and map validators passed. [Editorial acceptance](../commentary/editorial-audit.md) passed for 3,230 regions and 4,476 unit records including split records. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) matched the unchanged original byte for byte. Checked source hashes and exact include expansion against the [reading copy](../commentary/reading-after.asm). [NES-01](toolkit-issues.md) remains a nonblocking missing upload-view feature. No confirmed or suspected bugs.

[Archive options](../archive-options.json) account for all 25 Markdown files, selecting 12 extra documents and omitting only three superseded instruction copies. The NES profile passed format checks. No archive, publication or cleanup performed. Free space 23 GiB, no scratch directory present.

## Round 3 disassembly — pass-003 complete under user exception

[Pass-002](pass-002-verification.json) matched both the loaded state and current map before editing. The physical complement computed over the whole file matched exactly `[[24296,1],[30988,1],[77863,1],[80768,1],[96897,1]]` in decimal offset and length. These are $05EE8, $0790C, $13027, $13B80 and $17A81, one byte each. [R2 review](redirect/r2/handoff.md) and [bank contexts](redirect/r2/results) remain valid. Each $60 follows JMP before a separately entered instruction. A residual RTS and a separator remain plausible. No direct entry or discriminating consumer was established.

The user authorized generic Data of unknown meaning for exactly these five bytes. map.annotate added Manual IDs 3226–3230. Structural evidence covers the original 393,227 bytes in 3,225 unchanged regions. Only authorization accounts for the last five. No new reachability or semantic claim. [R1-flow, R1-data and R1-veneers](leads.json) stay verified. R2 had no ready leads. Reused [scenarios](scenarios.json) with 8,052 observed PRG starts including artificial runs, 4,752 natural, 16,947 observed bytes. No further trials.

Internal validation, map.save and map.export succeeded. [Checkpoint validation and byte-identical verification](pass-003-verification.json) passed for the [map](../maps/pass-003.json) and [source](../generated/pass-003/game.asm). Map, current export and state SHA-256 6b15119c9710ab084bb5e19e9cc0b9388afb7fcc3600eb8431cd5e1a9c717305. [Physical census](d3/report.py) sorted the appended records and verified contiguous coverage without overlaps. Disregard d3/invalid-unsorted-scan.txt from the first reporting attempt which assumed physical order. 61,654 code and 331,578 non-code bytes. 3,230 rationale fields, 321 labels and 497 comments. [NES-01](toolkit-issues.md) remains one nonblocking missing feature, no bugs reported. Commentary and editorial acceptance for pass-003 pending.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

|Physical bank|Code|Data incl. text/images|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 00|1563|6629|0|
|PRG 01|2111|6081|0|
|PRG 02|5184|3008|0|
|PRG 03|4043|4149|0|
|PRG 04|335|7857|0|
|PRG 05|9|8183|0|
|PRG 06|871|7321|0|
|PRG 07|9|8183|0|
|PRG 08|7061|1131|0|
|PRG 09|6817|1375|0|
|PRG 10|7440|752|0|
|PRG 11|7467|725|0|
|PRG 12|3023|5169|0|
|PRG 13|490|7702|0|
|PRG 14|7468|724|0|
|PRG 15|7763|429|0|
|CHR 00|0|8192|0|
|CHR 01|0|8192|0|
|CHR 02|0|8192|0|
|CHR 03|0|8192|0|
|CHR 04|0|8192|0|
|CHR 05|0|8192|0|
|CHR 06|0|8192|0|
|CHR 07|0|8192|0|
|CHR 08|0|8192|0|
|CHR 09|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|CHR 16|0|8192|0|
|CHR 17|0|8192|0|
|CHR 18|0|8192|0|
|CHR 19|0|8192|0|
|CHR 20|0|8192|0|
|CHR 21|0|8192|0|
|CHR 22|0|8192|0|
|CHR 23|0|8192|0|
|CHR 24|0|8192|0|
|CHR 25|0|8192|0|
|CHR 26|0|8192|0|
|CHR 27|0|8192|0|
|CHR 28|0|8192|0|
|CHR 29|0|8192|0|
|CHR 30|0|8192|0|
|CHR 31|0|8192|0|

## Round 3 commentary

[Pass-003 readability complete](c3/handoff.md). Preserved the round two edition and reconciled all 3,230 regions and 4,476 units. The five Manual Data bytes still have unknown roles. Fresh verification matched every byte and the reading copy is current. No deferred readability work. Redirect and final editorial acceptance pending.

## Round 3 redirect closure

[Pass-003 redirect](redirect/r3/handoff.md) closed with zero unknown bytes. The user authorized one byte of Manual Data each at $05EE8, $0790C, $13027, $13B80 and $17A81. The [R2 review](redirect/r2/handoff.md) leaves residual RTS versus separator unresolved. [R1-flow, R1-data and R1-veneers](leads.json) remain verified. No added, updated or ready leads. No research resumed. Final editorial audit pending.

## Terminal handoff for round 3 under the five-byte exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Disassembly](d3/handoff.md) advanced pass-002 to [pass-003](pass-003-verification.json). [Commentary](c3/handoff.md) and [redirect closure](redirect/r3/handoff.md) used that checkpoint unchanged. No new leads consumed or produced. [Scenarios](scenarios.json) and [lead history](leads.json) remain local. [Bank totals](d3/counts.md) include 61,654 Code, 106,050 Data, 225,280 Image and 248 Text bytes. All 3,225 prior records remain identical.

Structural evidence covers 393,227 bytes. The other five are user-authorized Manual Data of unknown meaning at physical decimal offset and length pairs `[[24296,1],[30988,1],[77863,1],[80768,1],[96897,1]]`. The [prior review](redirect/r2/handoff.md) could not distinguish a residual RTS from a separator. Default Manual confidence supplies no structural proof or execution evidence. This exception alone closes the map.

The configured validators passed for [state](state.json) and the [portable map](../maps/current.json). Both match the checkpoint and frozen commentary inputs. [Final editorial acceptance](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for 3,230 regions and 4,476 units. [Source verification](../commentary/verification.json) matched the unchanged original byte for byte. Checked source hashes and [reading copy](../commentary/reading-after.asm) expansion independently. No deferred ranges. [NES-01](toolkit-issues.md) remains a nonblocking missing feature. No confirmed or suspected bugs reported.

[Archive options](../archive-options.json) preserve the exception and verified NES profile. All 35 Markdown paths accounted for, including 19 explicit selections and six superseded instruction copies omitted. No archive execution, cleanup, toolkit edits or publication. Free space 23 GiB, no scratch directory.

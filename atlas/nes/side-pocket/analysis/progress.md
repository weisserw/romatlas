# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized workspace, no baseline or input checkpoint, no incoming leads.

* Verified [baseline](baseline-verification.json) with configured release binary. Loaded empty store. Mapper 2, PRG pairs 0/1 through 14/15 with fixed upper pair 14/15. Confirmed vectors via analysis.pointers and reset PC at $CDF9, NMI $CE70. Side Pocket title in PRG trailer.

* [Gameplay](gameplay.md) tested ordinary City break, lessons and both two-player menus. Patched class and result transitions produced [World championship](d1/trick.png), [ultra trick](d1/ultimate.png), [win](d1/end.png) and [loss](d1/over.png). Static discovery extended by decoder under matched UxROM stubs. Reviewed branch-over-data at pair 8/9 $941A and 10/11 $9EC1. Detailed classification pending.

## Round 1 · pass-001 result

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

|8 KiB bank|Code|Data incl. header|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|0|8192|8192|0|0|
|1|0|8192|8192|0|0|
|2|0|8192|8192|0|0|
|3|0|8192|8192|0|0|
|4|632|7560|8192|0|272|
|5|2918|5272|8190|2|1336|
|6|6638|1554|8192|0|183|
|7|281|7911|8192|0|78|
|8|7811|381|8192|0|1833|
|9|225|7967|8192|0|21|
|10|4865|3327|8192|0|2165|
|11|6235|1956|8191|1|626|
|12|0|8192|8192|0|0|
|13|0|8192|8192|0|0|
|14|4558|3633|8191|1|360|
|15|5562|2629|8191|1|600|
|Total|39725|91358|131083|5|7474|

877 internal regions with evidence. 3565 observed opcode locations include 2896 from ordinary routes (6079 bytes) and 669 additional from artificial routes. Observed totals count whole decoded instructions at accepted fetches. Editorial review pending.

Residual physical intervals (inclusive) 0A6C2–0A6C3, 16814–16814, 1CE9D–1CE9D, 1E292–1E292.

No incoming leads. [Discovery](d1/discovery.log) and [gameplay checklist](scenarios.json) support this pass. Internal validation and export succeeded. The [checkpoint](../maps/pass-001.json) validated and [verified byte-identical](pass-001-verification.json) with [local assembly](../generated/pass-001/game.asm). Incomplete. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Handoff and residual tests](investigation.md#entry-ledger-and-scope) · [inputs and snapshots](scenarios.json) · [instruction list](d1/flow.tsv). Continue with full commentary, then redirect on the four short intervals. No lead IDs to update. Free disk 21 GiB, scratch 288 KiB.

## Round 1 · commentary active

Input pass-001. Preserve all five unknown bytes for redirect.

## Round 1 · commentary finished · pass-001

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

Current-source review finished across 39725 code bytes and 91358 classified non-code bytes. No map, execution, checkpoint or lead-ID changes. [Handoff](../commentary/progress.md) · [review](../commentary/review.json) · [byte-identical verification](../commentary/verification.json) · [refreshed reading copy](../commentary/reading-after.asm). The full source names direct transfers and data operands and explains the four raw boundaries. The [opening intro sequence](gameplay.md#static-input-lead-from-commentary) and blank 24-tile hint panel are static findings. No fresh gameplay assertions.

Redirect should examine [four residual questions](../commentary/uncertainties.md) at 0A6C2–0A6C3, 16814, 1CE9D and 1E292 inclusive. Classification still incomplete. Editorial audit reserved for final acceptance. No toolkit issues found in [report](toolkit-issues.md). 21 GiB free and 288 KiB scratch.

## Round 1 · redirect active

Input pass-001 with verified current commentary. No incoming lead IDs.

## Round 1 · redirect finished · pass-001

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

Incomplete. [Review and handoff](redirect/r1/review.md) · [entry and pattern tests](redirect/r1/check.log) · [leads](leads.json). Added R1-01 through R1-04 blocked, none ready. Physical inclusive 0A6C2–0A6C3, 16814, 1CE9D and 1E292. Relative, split, pushed and aliased address checks, repeated endings, index constraints and the counterexample to lost-mask reasoning did not establish distinct roles. No productive frontier remaining under the tested premises. Coordinator rejection review pending.

[Ordinary City sequence and control](redirect/r1/intro.log) added to [scenarios](scenarios.json) and [gameplay](gameplay.md). $FF vs $05 turns, no edits or fetch claims. No source/map changes. Prior [verification](../commentary/verification.json) retained. 21 GiB free, 288 KiB scratch. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · coordinator rejection decision and final acceptance input

Reviewed [R1-01 through R1-04](redirect/r1/review.md) with [actual search and comparison results](redirect/r1/check.log), ROM bytes and the linked assembly. Accept terminal incomplete on pass-001. A discarded mask does occur in EvaluateShot, so loss of flags alone cannot reject the audio prefix. That example has fallthrough and the prefix does not. Neither the duty values needed to read these bytes nor a continuation of an audio stream supports generic data. The two other double RTS cases on page five have distinct dispatch words. The isolated tally return lacks that structure. The NMI already consumes the frame, and the vector words do not assign the second RTI another frame. Both heading loads index forward from the byte after the matched return. The training copy independently uses that return as a branch target. This rules out extending the known indexed layout backward on this evidence, while leaving an unassigned stub and copied residue plausible. No role depends solely on absence of observed execution. The paired ordinary intro test changes the counter, with no new dispatch. No improved discriminating test or ready lead. Retain all five unknown bytes. Final editorial acceptance active against unchanged pass-001.

## Round 1 · final editorial acceptance finished · pass-001

[Editorial audit](../commentary/audit.json) passed for 881 intervals and 1364 unit records (929 distinct starts). [Fresh verification](../commentary/verification.json) byte-identical across 131088 bytes and [reading copy](../commentary/reading-after.asm) refreshed. [Findings](../commentary/progress.md) include the confirmed City turn award, role-specific handler labels, corrected inventory locations and [four residual explanations](../commentary/uncertainties.md). Redirect source anchors preserved. No changes to maps, lead IDs or execution claims. Classification remains incomplete with five unknown bytes. No toolkit issues found in the [report](toolkit-issues.md).

## Terminal handoff · round 1 · incomplete ROM

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

Rounding conceals five unknown bytes at physical 0A6C2–0A6C3, 16814, 1CE9D and 1E292 inclusive. [Pass-001](../maps/pass-001.json) remains current. Configured store and map validation both returned ok. Frozen inputs, checkpoint and source digests agree with the [manifest](../commentary/manifest.json) and [audit](../commentary/audit.json). The rebuilt image matches the input and the reading copy contains the current assembly. Sampled instruction coverage remains 7474 bytes. No pending phase or ready proposal. Retain [R1-01 through R1-04](leads.json) and [their rejection review](redirect/r1/review.md) for any changed evidence. [Archive options](../archive-options.json) select that review in addition to standard documents. No disposable Markdown found. No archive or publication performed. No toolkit issues found. Free disk 21 GiB, scratch 288 KiB.

## Round 2 · pass-002 · user-authorized fallback

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized generic Data of unknown meaning for this batch alone as an exception to structural proof. The exact complement of [pass-001](../maps/pass-001.json) matched all four authorized ranges, five bytes within the ten-byte limit. Physical offsets include the header. The map now counts 131083 evidence-backed bytes plus five Manual bytes with zero structural confidence. Code versus data remains unresolved for those five. No new execution or reachability claims.

|Lead|Decimal offset, length|Inclusive file hex|CPU hex|PRG slots|Prior ambiguity|
|---|---|---|---|---|---|
|R1-01|42690, 2|0A6C2–0A6C3|A6B2–A6B3|4/5/14/15|Possible mask prefix or audio fragment. The setter overwrites the mask and no stream origin was established.|
|R1-02|92180, 1|16814|A804|10/11/14/15|Second RTS could be a stub or leftover byte. No separate dispatch slot.|
|R1-03|118429, 1|1CE9D|CE8D|any/any/14/15|Second RTI could be a spare handler or residue. No second frame or vector.|
|R1-04|123538, 1|1E292|E282|any/any/14/15|Spare RTS or copied residue. Heading lookup begins at E283.|

[Redirect review](redirect/r1/review.md) and [tests](redirect/r1/check.log) remain decisive for the [blocked hypotheses](leads.json). No retries, new research or gameplay. Loaded the saved store and used map.annotate for IDs 878–881 only. All 877 earlier regions match pass-001. Internal validation, save, export and checkpoint validation succeeded. The [pass-002 map](../maps/pass-002.json), current map and saved state agree. The [assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) across 131088 bytes. Sampled execution remains 7474 bytes. No toolkit issues found in the [report](toolkit-issues.md). Free space 21 GiB and scratch 288 KiB. Hand off for current-source commentary and editorial verification.

|8 KiB bank|Code|Supported non-code|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|0|8192|0|8192|0|
|1|0|8192|0|8192|0|
|2|0|8192|0|8192|0|
|3|0|8192|0|8192|0|
|4|632|7560|0|8192|0|
|5|2918|5272|2|8192|0|
|6|6638|1554|0|8192|0|
|7|281|7911|0|8192|0|
|8|7811|381|0|8192|0|
|9|225|7967|0|8192|0|
|10|4865|3327|0|8192|0|
|11|6235|1956|1|8192|0|
|12|0|8192|0|8192|0|
|13|0|8192|0|8192|0|
|14|4558|3633|1|8192|0|
|15|5562|2629|1|8192|0|
|Total|39725|91358|5|131088|0|

[Durable fallback record](fallback.md)

## Round 2 · commentary finished · pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Handoff](../commentary/progress.md) · [review](../commentary/review.json) · [verification](../commentary/verification.json) · [reading copy](../commentary/reading-after.asm). Reviewed all 39725 code bytes, 91358 supported non-code bytes and five [Manual Data exceptions](fallback.md). Preserved [round 1](round-1/commentary/) before refreshing the baseline. The four [source notes](../commentary/uncertainties.md) retain the uncertainty about code versus data. No new leads or changed premises for R1-01 through R1-04. No readability backlog. Ready for redirect closure and subsequent editorial audit. No toolkit issues found in [report](toolkit-issues.md). 21 GiB free and 288 KiB scratch.

## Round 2 redirect closure

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) includes 131083 evidence-backed bytes and five [Manual Data exceptions](fallback.md). The [commentary handoff](../commentary/progress.md) confirms unchanged instruction and execution evidence. The [prior review](redirect/r1/review.md) and [test results](redirect/r1/check.log) still leave the mask or audio origin and three possible return entries unresolved. No independent consumer or entry contract emerged. [Redirect-002](leads.json) retains R1-01 through R1-04 as blocked, with no added, updated or ready leads. No experiments repeated. Final editorial audit pending. Free space 21 GiB and scratch 288 KiB.

## Round 2 · editorial acceptance · pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Strict audit](../commentary/audit.json) passed after redirect closure. All 881 regions and 1364 unit records are reviewed. [Rebuild](../commentary/verification.json) matched all bytes and the refreshed [reading copy](../commentary/reading-after.asm) contains the current assembly. [Findings](../commentary/progress.md) retain the five [Manual Data exceptions](fallback.md) as unresolved in meaning. No editorial backlog. No toolkit issues found in [report](toolkit-issues.md).

## Round 2 · terminal coordinator handoff · pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Complete under the user’s batch exception. The 877 pass-001 regions retain 131083 evidence-backed bytes. Only physical offset/length pairs [[42690,2],[92180,1],[118429,1],[123538,1]] were added as [Manual Data](fallback.md) with zero structural confidence. Code versus data remains unresolved there. Observed code stays at 7474 bytes. [R1-01 through R1-04](leads.json) retain their prior blocked outcomes. No ready leads or pending phases.

Validated the saved store and [current map](../maps/current.json) with the configured binary. Both match [pass-002](../maps/pass-002.json) and the frozen commentary inputs. The [checkpoint](pass-002-verification.json) and [reviewed source](../commentary/verification.json) rebuilt byte-identically. Checked every review interval against the map, full code coverage by reviewed units, [strict audit](../commentary/audit.json) and [reading copy](../commentary/reading-after.asm).

[Archive options](../archive-options.json) retain the fallback, rejection review and earlier commentary conclusions. All Markdown accounted for under the toolkit selection rules. Only duplicate working instructions were marked for omission. Preserved the game profile after checking [gameplay](gameplay.md), the [US release listing](https://nescartdb.com/profile/view/949/side-pocket) and [scoring reference](https://www.mobygames.com/game/17479/side-pocket/screenshots/nes/954009/). No archive, publication or cleanup performed. No toolkit issues found in the [report](toolkit-issues.md). Free disk 21 GiB, scratch 288 KiB.

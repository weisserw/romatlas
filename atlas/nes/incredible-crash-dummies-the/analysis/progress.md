# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no prior checkpoint or leads. Separate sequential workers.

## Round 1 disassembly — pass-001 verified, incomplete

ROM classification: 100.00% (393223 / 393232 bytes classified; 9 bytes unknown).

Code 28,027 (12,250 observed, including artificial scenarios), Data 92,009, Image 262,144, Padding 11,043. Total Static 380,973. Header 16/0 and all 32 physical 8 KiB CHR slices 8192/0 each. PRG counts in decimal, by 8 KiB physical bank.

|Bank|Classified|Unknown|Code|
|---|---:|---:|---:|
|0|8188|4|5119|
|1|8192|0|0|
|2|8191|1|6219|
|3|8192|0|2|
|4|8192|0|32|
|5|8192|0|57|
|6|8192|0|26|
|7|8192|0|0|
|8|8192|0|2|
|9|8192|0|307|
|10|8192|0|94|
|11|8192|0|1243|
|12|8192|0|56|
|13|8192|0|0|
|14|8191|1|7100|
|15|8189|3|7770|

Exact unknown physical bytes in hex are 00A9A, 00C20, 01154, 0128A (BIT absolute skip prefixes sharing operands with alternate LDA entries), 05D89, 1C1FD, 1FB9C, 20008 (isolated RTS), 20009 (A8 before vectors). [Investigation](investigation.md) details structural contracts, limitations and remaining tests. No initial leads. No commentary or editorial completion claim.

[Scenarios](scenarios.json) list full held buttons, releases by replacement, frames, edits and incremental gains for 5,789 distinct ROM starts. Each step used frame units in chunks up to 30 frames, max_operations 1000000 and timeout_ms 10000. Sampled final windows only via [helpers](r1play.py), trace.clear before samples, capacity zero, detail dropped intentionally, all aggregate_dropped zero. RAM arrays show $019B..$01A2, $056B and $07FA..$07FF. Snapshots session-local. Exploratory long step timed out at frame 21, a 70-frame step reached the operation cap at frame 54. Neither entered saved evidence. Earlier idle intro attempts to frame 2148 and [neutral loop](r1/natural2.log) superseded after input correction. The separate exploratory menu reset at frame 1410, PC $C009 SP $FF, 100 idle plus 165 neutral, remained in story. Chosen replay [r1route](r1route.py) uses the post-menu continuation instead. Natural repeated Start and directional play reached score 50. Stage edits exposed later systems and ending dialogue. Further victory forcing offers little leverage on the isolated gaps.

Inspection and raw [baseline](baseline-verification.json) verified once. map.validate succeeded and [state](state.json) and [current map](../maps/current.json) saved. python3 run.py checkpoint pass-001 validated and rebuilt [source](../generated/pass-001/game.asm) byte-identically. [Report](pass-001-verification.json) has map SHA-256 b145e9dc87a6ab544b3de88b3230ad00ea614bc188e33ab090b50d8c0b97a410 and unchanged ROM 3fecf382ac3f6b6e5f7398950c844d54097e6e5fcfca3a3448909b97f492afa0. [Toolkit issues](toolkit-issues.md) records one input interface issue with workaround and one overlapping-stream mapping limitation affecting four bytes. No toolkit edits. Next phase is full current-source commentary, then redirect.

## Round 1 — commentary active

Input pass-001, verified identical. Coordinator confirmed 393223 unique classified bytes. No prior commentary.

Round 1 commentary complete on unchanged pass-001. [Scope](../commentary/progress.md) covers 1,468 entries with [fresh identical verification](../commentary/round1-verify.json) and refreshed reading copy. No input lead IDs. Inline argument and alternate switch questions in [uncertainties](../commentary/uncertainties.md).

## Round 1 — redirect active

Input pass-001 and current commentary. Investigate nine residual bytes and the commentary findings.

## Round 1 redirect — pass-001 unchanged

[Report and exact complement](redirect/r1-inline/report.md), [three ready leads](leads.json), [updated scenarios](scenarios.json). R1-ARG corrects two inline bytes. R1-MODE and R1-NOISE propose four new code bytes, with actual artificial fetches for two. No bytes accepted by redirect, still 393223 / 393232. Five isolated bytes lack independent discrimination. Extended ending to factory fade. [Toolkit issues](toolkit-issues.md) one confirmed input issue, one overlapping-view limitation with canonical workaround for physical classification pending independent review. Next disassembly then commentary and redirect.

## Round 2 — disassembly active

Input pass-001. Review R1-ARG, R1-MODE and R1-NOISE independently.

## Round 2 disassembly — pass-002 verified, incomplete

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

All 1466 regions have evidence. Code 28029 includes 12254 bytes mapped Observed including artificial execution, not exhaustive fetch coverage. Data 92011, Padding 11043, Image 262144. Header 16 Data and 32 CHR slices each 8192 Image with zero unknown. PRG by physical 8 KiB bank follows.

|Bank|Classified|Code|Data|Padding|Unknown|
|---|---:|---:|---:|---:|---:|
|0|8192|5123|3069|0|0|
|1|8192|0|8192|0|0|
|2|8191|6219|1939|33|1|
|3|8192|2|6982|1208|0|
|4|8192|32|8160|0|0|
|5|8192|57|8099|36|0|
|6|8192|26|8166|0|0|
|7|8192|0|7209|983|0|
|8|8192|2|8190|0|0|
|9|8192|307|7657|228|0|
|10|8192|94|8098|0|0|
|11|8192|1243|6861|88|0|
|12|8192|56|7937|199|0|
|13|8192|0|0|8192|0|
|14|8191|7098|1017|76|1|
|15|8189|7770|419|0|3|

[Independent checks and map edits](pass2.py) on pass-001 verified all three [leads](leads.json) using existing [routes](scenarios.json) and [redirect captures](redirect/r1-inline/report.md). No input replay or fresh runtime claim. R1-ARG corrects two bytes to inline Data. R1-MODE adds two static dispatch prefixes, R1-NOISE two artificially fetched prefixes. Five unknown physical bytes remain at $5D89, $1C1FD, $1FB9C, $20008 and $20009. No repeat of the ending or stage edits warranted for isolated returns and pre-vector residue. [State](state.json) map.validate succeeded. [Export](../maps/current.json) and python3 run.py checkpoint pass-002 yielded [byte-identical verification](pass-002-verification.json), map SHA-256 b1bf1feb6852af3f9f313c998d279778db9f30d7ff07959d128ae37962d4f47e. [Toolkit report](toolkit-issues.md) has one confirmed input issue and one missing overlap feature, both worked around for physical classification.

Next is full [pass-002 source](../generated/pass-002/game.asm) commentary, then redirect. See [alignment notes](investigation.md).

## Round 2 — commentary active

Input pass-002. Carry valid review forward from pass-001 and revise affected entries.

Round 2 commentary complete on unchanged pass-002. [Handoff](../commentary/progress.md) covers 1,470 entries, 894 units, [identical verification](../commentary/round2-verify.json) and refreshed reading copy. No new IDs.

## Round 2 — redirect active

Input pass-002. Compare epilogues and assess pre-vector residue independently.

Round 2 redirect finished on pass-002. [Report and exact ledger](redirect/r2-returns/report.md) compare return families and independently decode the vector boundary. [R2-VECTOR](leads.json) ready for independent review, one proposed Static Data byte at $20009. No classification edits. Four isolated returns remain ambiguous. [Artificial ending and credits](scenarios.json) reached through stage request, then title and restart. No new toolkit issues.

## Round 3 — disassembly active

Input pass-002. Independent review of R2-VECTOR.

## Round 3 disassembly — pass-003 verified, incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

[Independent review](pass3.py) verified [R2-VECTOR](leads.json) as Static Data at [$20009,$2000A). All 1467 regions have evidence. Static 380974, Observed 12254 code bytes including artificial execution. No new fetch claim. Code 28029, Data 92012, Padding 11043, Image 262144. Header 16 Data and each of 32 CHR slices 8192 Image, all classified. PRG by physical 8 KiB bank follows.

|Bank|Classified|Code|Data|Padding|Unknown|
|---|---:|---:|---:|---:|---:|
|0|8192|5123|3069|0|0|
|1|8192|0|8192|0|0|
|2|8191|6219|1939|33|1|
|3|8192|2|6982|1208|0|
|4|8192|32|8160|0|0|
|5|8192|57|8099|36|0|
|6|8192|26|8166|0|0|
|7|8192|0|7209|983|0|
|8|8192|2|8190|0|0|
|9|8192|307|7657|228|0|
|10|8192|94|8098|0|0|
|11|8192|1243|6861|88|0|
|12|8192|56|7937|199|0|
|13|8192|0|0|8192|0|
|14|8191|7098|1017|76|1|
|15|8190|7770|420|0|2|

[State](state.json) passed map.validate. [Export](../maps/current.json) and python3 run.py checkpoint pass-003 yielded [byte-identical verification](pass-003-verification.json), map SHA-256 ffd325dd9a2b2e66049621816465292afa5e4da817b9e461af54201de4162e7c. [Toolkit report](toolkit-issues.md) retains one confirmed input issue and one overlap feature gap with workarounds, neither blocking. Reused [scenarios](scenarios.json) through artificial credits, title and restart. No replay or additional patch discriminates the four isolated $60 bytes at $5D89, $1C1FD, $1FB9C and $20008 under current leads. Next is [pass-003 source](../generated/pass-003/game.asm) commentary then redirect review.

## Round 3 — commentary active

Input pass-003, carry prior review and update R2-VECTOR dependencies.

## Round 3 commentary complete on pass-003

[Handoff](../commentary/progress.md) covers 393,228 classified bytes and explains four unknown bytes. [Verification](../commentary/round3-verify.json) byte-identical, reading copy refreshed. Ready for redirect. Editorial acceptance pending.

Round 3 commentary complete on unchanged pass-003. [Handoff and verification](../commentary/progress.md) cover current inventory and 894 units. No new IDs.

## Round 3 — redirect active

Input pass-003 with four isolated returns. Assess changed premises and rejection evidence.

## Round 3 redirect complete, incomplete classification

Pass-003 unchanged. [Placement controls and rejection review](redirect/r3-placement/report.md) test the four isolated bytes collectively and separate the FFF9 inference. Ten matching returns have independent entries. No transferable contract or repeated data field resolves the four unknown bytes. [Leads](leads.json) has no ready items. Zero proposed or accepted. No new gameplay or toolkit change. Coordinator review pending.

## Coordinator rejection review and acceptance phase

I accept the [round 3 review](redirect/r3-placement/report.md) for pass-003. Checked the physical bytes, [control construction](redirect/r3-placement/check.py), [placements](redirect/r3-placement/check.log), [incoming edges](redirect/r2-returns/compare.log), [pickup words](redirect/r2-returns/inspect.log), [reference results](redirect/r1-inline/audit2.log) and source exits. The ten controls are explained by eight transfers and two table entries. A separate structural contract could suffice without a live caller, but the repeated terminal placement is equally compatible with a spare return byte. The mode setup and wait paths already return, the script tail jump already returns through its target and the analogous roaming bypass is local to that routine. The pre-vector TAY argument cannot exclude an RTS ending before it. No recurring data field or changed dispatch premise distinguishes the alternatives. The four bytes remain unknown. Prior gameplay covers the artificial credits and restart. No promising revised test or pending lead. Classification incomplete, final editorial acceptance active on unchanged pass-003.

## Terminal handoff — incomplete ROM classification

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

The displayed percentage rounds up. Physical $5D89, $1C1FD, $1FB9C and $20008 remain unknown after the rejection review above. All four [leads](leads.json) verified over three rounds, none ready. Reopen for a discriminating entry contract, data pattern or equivalent new inference. Final [pass-003](pass-003-verification.json), current map, state and frozen commentary baselines match. Store and map validation passed. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed with 1,471 reviewed regions and 1,703 unit records. [Current source](../commentary/source/game.asm) rebuilt byte-identically and [reading copy](../commentary/reading-after.asm) matches. [Toolkit report](toolkit-issues.md) has one confirmed input issue and one overlapping-stream limitation with workarounds. No active blocker.

[Document selection](../archive-options.json) checked against scripts/archive.py. Ten additional Markdown plans, results and handoffs selected. Only six duplicate historical instruction files omitted. US game metadata checked against the sources in [gameplay](gameplay.md). No archive, cleanup or publication performed.

## Pass-004 — user-authorized residual fallback

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

393228 bytes retain prior structural evidence. The user waived structural proof only for four one-byte physical ranges, independently verified as the entire unknown complement in the [saved state](state-pass-003.json), current export and [pass-003 map](../maps/pass-003.json) before edits. Exact decimal [offset, length] pairs were [[23945,1],[115197,1],[129948,1],[131080,1]]. The [placement review](redirect/r3-placement/report.md) could not distinguish independent RTS instructions from residue. Meaning and reachability remain unknown. No new research or lead changes.

map.annotate added unlabeled Manual Data regions 1476–1479 with confidence 0.0 in that order. All prior regions match exactly. PRG banks 2, 14 and 15 have 8191+1, 8191+1 and 8190+2 evidence-backed plus fallback bytes respectively. Every other PRG bank retains 8192 evidence-backed bytes. Header and CHR unchanged, no gaps anywhere.

map.validate passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-004.json) match. python3 run.py checkpoint pass-004 [verified](pass-004-verification.json) a byte-identical rebuild against the original ROM. [Toolkit issues](toolkit-issues.md) unchanged. Hand off [pass-004 source](../generated/pass-004/game.asm) for commentary review including the four fallback regions. Prior editorial acceptance covers pass-003 only.

## Round 4 commentary active

Input and structural output pass-004. No lead IDs consumed or produced. The four Manual annotations are the only differences from pass-003. Prior code coverage remains 12,254 observed bytes including artificial scenarios and 15,775 static bytes. No new execution. NES-01 (controller input) and NES-02 (overlapping streams) retain the documented [workarounds](toolkit-issues.md). Neither blocks acceptance.

## Pass-004 commentary complete

[Handoff](../commentary/progress.md) covers all 1,471 regions and 1,703 unit records. The four [Manual Data fallbacks](../commentary/uncertainties.md) retain unknown meaning and reachability. [Verification](../commentary/round4-verify.json) passed byte-identically and reading copy refreshed. [Prior acceptance](round-3/commentary/editorial-audit.md) preserved. Pass-004 final editorial acceptance pending.

## Pass-004 redirect closed

Verified continuous [map](../maps/pass-004.json) coverage of all 393,232 bytes. All pass-003 regions match. Only the four user-authorized Manual Data bytes were added. The [round 3 review](redirect/r3-placement/report.md) still applies. The [matching returns](redirect/r3-placement/check.log) had independent entries, and no changed structural premise distinguishes a stub from residue at the four sites. Meaning and reachability remain unresolved. All four [leads](leads.json) remain verified, none ready, added or updated. Proceed to final editorial acceptance.

## Round 4 terminal handoff under the user exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) partitions the image into 28,029 Code, 92,016 Data, 262,144 Image and 11,043 Padding bytes. Of these, 393,228 have structural evidence. The other four are user-authorized Manual Data at decimal [[23945,1],[115197,1],[129948,1],[131080,1]]. Each $60 could be an independent return or residue. Neither meaning nor execution was established. The [investigation](investigation.md) preserves this distinction. No pending [leads](leads.json) or additional research.

Both store and map validation passed. State, export, [pass-004](pass-004-verification.json) map and commentary baselines share SHA-256 d918d98498e24bfb6763ce9971e9fca59307bc2de8015e08b893079b68c0a977. The checkpoint and [current commentary](../commentary/progress.md) rebuilt byte-identically against the unchanged input. [Strict audit](../commentary/audit.json) passed for 1,471 regions and 1,703 unit records. Reading copy checked against current source. No remaining editorial work or active blocker. One confirmed input issue and one overlapping-stream feature gap retain [workarounds](toolkit-issues.md).

Checked all 32 Markdown paths against scripts/archive.py. [Archive options](../archive-options.json) retain the exception and verified game profile, select 13 additional results and omit nine duplicate instruction files. No archive, cleanup or publication performed.

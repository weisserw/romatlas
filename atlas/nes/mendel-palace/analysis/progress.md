# Disassembly progress

**Terminal handoff · incomplete ROM** — [final results](#final-results) and [rejection review](redirect/r3/handoff.md). Earlier pending states below are historical.

### Initial state before round 1

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input was the initialized empty store, with no prior handoff or ready leads. The worker established the [verified baseline](baseline-verification.json) and is testing the room loader and banked handlers. Baseline raw emission does not count toward classification. Output checkpoint pending.

## Disassembly pass 001 • incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

The percentage rounds up. All 1,326 regions have structural evidence. 71,340 code bytes and 190,812 data/image/padding bytes. 18,075 bytes marked Observed, with 8,451 distinct traced opcode starts including overlapping views and patched scenarios. Editorial review pending. No ready leads on entry. [Investigation and seven residual intervals](investigation.md), [routes](scenarios.json), [gameplay](gameplay.md). [Toolkit report](toolkit-issues.md) records one nonblocking missing feature for overlapping instruction starts.

Baseline and [pass-001](pass-001-verification.json) validate and rebuild identically to ROM SHA-256 78f80948338e1c70cdb52f167b9f7d4ec6a1758ffa081a57da36b4dc669a7d06. [State](state.json), [export](../maps/current.json), [frozen map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). Map SHA-256 054f2784f2650aeb0bbc496bfd2894830c1c6a8d4bd2932c02bf7af4e1706afb. Next is full-source commentary and redirect investigation.

|Physical section|Code|Data including image and padding|Unknown|Fetched opcode sites|
|---|---:|---:|---:|---:|
|PRG 0|7116|1074|2|48|
|PRG 1|7470|722|0|533|
|PRG 2|7384|807|1|414|
|PRG 3|7876|314|2|1922|
|PRG 4|7680|512|0|1514|
|PRG 5|0|8192|0|0|
|PRG 6|0|8192|0|0|
|PRG 7|7609|583|0|156|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|7471|719|2|261|
|PRG 11|6881|1310|1|680|
|PRG 12|0|8192|0|0|
|PRG 13|2305|5887|0|847|
|PRG 14|6980|1212|0|1291|
|PRG 15|2568|5624|0|785|
|Header|0|16|0|0|
|CHR 0–15 each|0|8192|0|0|
|Total|71340|190812|8|8451|

## Round 1 · commentary

Input [pass-001](pass-001-verification.json) and [disassembly handoff](pass1/handoff.md). No lead IDs consumed or produced. Current-source review pending.

### Round 1 · commentary handoff

[Pass 001](pass-001-verification.json) to [commentary checkpoint](comment1/handoff.md). Reviewed 1,333 entries across 33,045 instructions and all data, image, padding and unknown intervals. No classified range deferred. Fresh [byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). Map unchanged, 8 bytes still unknown. No lead IDs consumed or produced. [Redirect questions](../commentary/uncertainties.md) cover panel opcodes, aliases and the room stride. Final audit pending.

## Round 1 · redirect in progress

Input [commentary handoff](comment1/handoff.md) on pass-001. No prior lead IDs. Review seven gaps, bank aliases, dispatch and ending transitions under the continuous investigation policy.

## Redirect 1 · pass-001

[Attempt](redirect/r1/) starts from the current-source commentary handoff and seven unchanged intervals. Check competing entries and parallel handler structure, bounded command and room streams, and the victory path before handoff.

[Redirect 1 handoff](redirect/r1/handoff.md) completed against unchanged pass-001 and commentary 1. Displaced-code comparison and duplicate frame setup support R1-filter and R1-frame, two proposed bytes pending independent review. Panel parser corrected for parity and persistent mode, 156 distinct origins checked including the PRG 11 block. First and last credit pages visited artificially after tracing type $22. Remaining six bytes have separate rejection reasoning. No mapping or classification changes.

## Round 2 · disassembly in progress

Input pass-001 and [redirect 1](redirect/r1/handoff.md). Review R1-filter and R1-frame, preserving the six other residuals unless independent evidence resolves them.

## Disassembly pass 002 • incomplete

[Pass-001](pass-001-verification.json) and [redirect 1](redirect/r1/handoff.md) to [pass-002](pass-002-verification.json). R1-frame and R1-filter verified as Static Data. PRG 4 $94FA changed from Data to a static null handler. [Investigation](investigation.md), [handoff](pass2/handoff.md), [state](state.json), [export](../maps/current.json), [frozen map](../maps/pass-002.json) and [assembly](../generated/pass-002/game.asm). Map SHA-256 512d32b97c91cf9ed2105581dba53ad8001344d1a6645d2ac98eec0e3bcb7f77. Validation passed and rebuild matched the unchanged input byte for byte.

Reused [gameplay and artificial credits](scenarios.json). The pass-001 capture union of 8,451 opcode sites excludes the later filtered credit logs. No fresh gameplay or provenance upgrades. [Toolkit report](toolkit-issues.md) retains one nonblocking missing feature, NES-01. Commentary and redirect review pending. The percentage rounds up.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

|Physical section|Code|Data, image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7116|1075|8191|1|
|PRG 1|7470|722|8192|0|
|PRG 2|7384|807|8191|1|
|PRG 3|7876|314|8190|2|
|PRG 4|7681|511|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|7609|583|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|7471|720|8191|1|
|PRG 11|6881|1310|8191|1|
|PRG 12|0|8192|8192|0|
|PRG 13|2305|5887|8192|0|
|PRG 14|6980|1212|8192|0|
|PRG 15|2568|5624|8192|0|
|CHR 0–15 each|0|8192|8192|0|
|Total|71341|190813|262154|6|

Unknown physical bytes in hex are $FE4, $54FA, $7D2F, $7D30, $143C9, $1614E.
1329 regions with evidence. 18075 bytes marked Observed.

## Round 2 · commentary

Input [pass-002](pass-002-verification.json), [delta](pass2/handoff.md) and redirect 1. Carry verified review and revise affected ranges.

[Round 2 commentary handoff](comment2/handoff.md) checked against current verification hash. All 1,334 entries and 3,200 units reviewed, no leads consumed or produced. Final audit pending.

## Round 2 · redirect

Input pass-002 and commentary 2. Reassess six residual bytes against static null handler and actual BRK error paths, investigate palette window dependency. R1-filter and R1-frame verified, no ready incoming IDs.

[Redirect 2 handoff](redirect/r2/handoff.md) proposes R2-panel-trap ($7D2F) for independent review. Known exceptional BRKs invalidate the normal return prerequisite. All six unknown bytes remain unchanged on pass-002. [Room 61](redirect/r2/natural.log) reached normally, confirming the temporary PRG 4 palette read and replacement. NES-01 remains nonblocking.

## Round 3 · disassembly

Input pass-002, [redirect 2](redirect/r2/handoff.md), R2-panel-trap. Independent structural review pending.

### Pass 003 · incomplete

Verified R2-panel-trap as one Static BRK. [Evidence and residuals](investigation.md), [handoff](pass3/handoff.md), [validated state](state.json), [export](../maps/current.json), [frozen map](../maps/pass-003.json), [assembly](../generated/pass-003/game.asm) and [byte-identical verification](pass-003-verification.json). Map SHA-256 0a6a36172360cbbb7f07745d842625fb4d10fc670c7f524e4018d36b1687289a. Reused [scenarios](scenarios.json) without new execution. The earlier union of 8,451 fetched opcode starts excludes the later filtered credits logs. [NES-01](toolkit-issues.md) remains one nonblocking missing feature. Commentary and redirect review pending. The percentage rounds up.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

|Physical section|Code|Data, image and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7116|1075|8191|1|
|PRG 1|7470|722|8192|0|
|PRG 2|7384|807|8191|1|
|PRG 3|7877|314|8191|1|
|PRG 4|7681|511|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|7609|583|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|7471|720|8191|1|
|PRG 11|6881|1310|8191|1|
|PRG 12|0|8192|8192|0|
|PRG 13|2305|5887|8192|0|
|PRG 14|6980|1212|8192|0|
|PRG 15|2568|5624|8192|0|
|CHR 0–15 each|0|8192|8192|0|
|Total|71342|190813|262155|5|

Unknown physical bytes in hex are $FE4, $54FA, $7D30, $143C9, $1614E.
1330 regions with evidence. 18075 bytes marked Observed.

## Round 3 · commentary

Input [pass-003](pass3/handoff.md), including R2-panel-trap. Review affected dependencies and room 61 findings.

[Commentary 3 handoff](comment3/handoff.md) checked against verified source. 1,335 regions, 3,205 units, no backlog or new IDs. No map change.

## Round 3 · redirect

Input pass-003 and commentary 3. R2-panel-trap verified. No ready leads. Check final five isolated $60 bytes against the updated evidence and prior rejections.

Redirect 3 opened after pass-003 and comment3. [Plan](redirect/r3/plan.md) tests selection and homologous branch structure, plus the newly classified trap's successor.

[Redirect 3 handoff](redirect/r3/handoff.md) and [ledger](redirect/r3/ledger.log). Five unknown bytes, zero proposals. Unfiltered singleton comparison and complete callback wrapper comparison found no reliable spare exit convention. BD20 remains ambiguous after BRK. No useful next test identified. Coordinator review pending.

### Coordinator rejection review · pass-003

I accept the [round 3 stopping rationale](redirect/r3/handoff.md) for **incomplete** structural classification. The [singleton comparison](redirect/r3/ledger.log) includes the two isolated data bytes before conditioning on unknown status. Their alternative instruction decodes conflict with independently established setup or mask logic. No equivalent contradiction exists for these five legal single-byte returns. Nor does repetition prove a return entry.

* At $FE4 and $143C9 the two stores to $0628,X share phase logic. Three other store-and-jump sequences have different successors. The preceding jumps already transfer to complete handlers. A prior exit left in place would look like a separate return.
* At $54FA the banked wrapper has a complete calling contract without the extra byte. The [branch comparison](redirect/r2/contrast.log) distinguishes the corresponding $4C8D from this case. PRG 4's indexed $B4EA identifies a different physical byte from PRG 2's. At $1614E the preceding loop ends at $1614D. Six comparable pairs have distinct second entries. These controls establish a possible role but cannot establish the role here.
* At $7D30 the [panel dispatch and IRQ listing](pass3/review.log) shows an indirect JMP, no pointer increment, and RTI beyond the byte. The [comparison traps](redirect/r2/windows.log) skip independently used instructions. Skipping alone proves neither data nor code. No signature read, independent handler contract or alternative use resolves the distinction.

These conclusions combine the [alias and adjacency checks](redirect/r1/check.log), current source and stack behavior. They do not require a live caller. No supported intervention would distinguish an independent return from residue at these locations. [Scenario history](scenarios.json) includes the later successful artificial credits visits after the earlier deferral. Natural victory remains unverified. R1-frame, R1-filter and R2-panel-trap verified, no ready leads. The structural investigation stops here. Final editorial verification follows separately.

## Final results

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

The percentage rounds up. [Pass 003](pass-003-verification.json) has 71,342 code bytes, 190,813 data/image/padding bytes and five ambiguous $60 bytes at file $FE4, $54FA, $7D30, $143C9 and $1614E. [Counts by bank](pass3/counts.md) include 18,075 bytes marked Observed, separate from structural classification. All three checkpoint reports match their map identities and original ROM. The configured binary validated the internal store and portable map. Current state, current map, pass-003 and commentary frozen inputs all have SHA-256 0a6a36172360cbbb7f07745d842625fb4d10fc670c7f524e4018d36b1687289a.

[Final editorial acceptance](editorial/handoff.md) supersedes pending notes. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed across 1,335 regions and 3,207 units. The [reading copy](../commentary/reading-after.asm) contains the verified source. The five unresolved cases have explicit explanations. See [limits](../commentary/uncertainties.md), [lead outcomes](leads.json), [final redirect](redirect/r3/handoff.md) and the coordinator review above. [NES-01](toolkit-issues.md) is a nonblocking limitation on overlapping opcode starts. No interrupted work remains.

[Archive options](../archive-options.json) retain the final handoffs, per-bank counts, research plans and earlier commentary findings. Only duplicate instruction files from the two prior commentary trees are marked for omission. No archive, deletion or publication performed. At handoff 24 GiB free, scratch 6.1 MiB.

## Round 4 · disassembly pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Under the user’s batch-only allowance for at most ten residual bytes, [pass 004](pass4/handoff.md) assigned generic Manual Data of unknown meaning to exactly five one-byte gaps at file $FE4, $54FA, $7D30, $143C9 and $1614E. Their roles remain ambiguous under the coordinator review above. Evidence-backed coverage remains 262,155 bytes. All prior annotations and lead outcomes stand. [Bank counts](pass4/counts.md) give 71,342 code and 190,818 other bytes, with 18,075 marked Observed. [Validation and rebuild](pass-004-verification.json) passed byte-identically. [NES-01](toolkit-issues.md) unchanged. Pass-003 editorial acceptance predates this map.

## Round 4 · commentary

[Current-source review](comment4/handoff.md) complete across 1,335 regions and 3,207 units. Reconciled five Manual Data exceptions and preserved the [pass-003 tree](round-3/commentary/). No unresolved review gaps. The five meanings remain unknown. [Rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial audit pending.

## Round 4 · redirect

[Pass-004 closure](redirect/r4/handoff.md) found only comment changes at the five Manual Data exceptions. Zero gaps, no new or updated leads, no ready work or redirect blockers. Prior findings stand. Final editorial acceptance pending.

## Round 4 · final acceptance and terminal handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This supersedes the pass-003 result and pending review notes above. [Pass 004](pass4/handoff.md) preserves 244,080 Static and 18,075 Observed bytes. Under the user's batch-only authorization for at most ten remaining bytes, exactly five one-byte regions at physical $00FE4, $054FA, $07D30, $143C9 and $1614E are generic Manual Data with zero confidence. The preceding transfers bypass them or already return. Each $60 could still be a separate RTS or residual material. Their interpretation remains unresolved. See the [retained final conclusions](../commentary/editorial-audit.md) for each bank, alias and ambiguity.

The [checkpoint](pass-004-verification.json) and [final commentary rebuild](../commentary/verification.json) match the original ROM byte for byte. The saved state, current export, pass-004 map and both frozen inputs share SHA-256 4d396b19ba84c9ae9e62d3c526bd79e19bfd8576eab9eebb00abad833ad4a746. The [strict audit](../commentary/audit.json) passed for 1,335 regions and 3,207 units. All physical extents, source labels and the [reading copy](../commentary/reading-after.asm) were checked. No pending review, redirect leads or blockers. [NES-01](toolkit-issues.md) remains a nonblocking missing feature.

[Archive options](../archive-options.json) select 26 additional documents including the fallback handoff. Only nine duplicate instruction files from the three preserved commentary trees are marked for omission. The final editorial report is selected automatically. The existing game metadata was checked against [release research](gameplay.md). No archive, deletion, publication or toolkit edit. At handoff 24 GiB free, scratch 6.1 MiB.

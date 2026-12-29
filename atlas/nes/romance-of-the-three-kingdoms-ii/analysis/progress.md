# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized workspace, no baseline or leads. Verification and output pending.

Round 1 baseline established via inspect + baseline, byte-identical per [report](baseline-verification.json). Raw only. Boot trace through frame 32 retained in r1-boot.json with effective PRG/RAM contexts. Work in progress on interpreter, gameplay and classification.

## Round 1 disassembly handoff, pass-001 • incomplete

ROM classification: 100.00% (524284 / 524304 bytes classified; 20 bytes unknown).

26377 code bytes, 497907 non-code (Data 240715, Text 11432, Image 245760). Evidence on all 4183 annotations. Observed instruction spans 5193 bytes including operands. Trace windows covered 2,486 distinct physical ROM opcode starts naturally plus 61 additional starts under edits. Zero aggregate drops. Capacity zero deliberately discarded all detail. See [scenarios](scenarios.json) and [execution log](r1-log.json) for full controls, snapshots, patches, budgets, measured gains and bank context. No incoming leads. No outstanding playback lead for these gaps.

Internal [state](state.json) validated with map.validate. [Portable export](../maps/current.json) matches [checkpoint](../maps/pass-001.json). [Verification](pass-001-verification.json) confirms identical rebuilt SHA-256 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a. Map SHA-256 01b4eec20f26cdf6b8ed95f75608abfe2c55fb3aa42a11d58e9f6407816d6793. Source in generated/pass-001. Editorial review pending. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

Exact unknown file ranges in inclusive hex, header included: 11A2D–11A2D, 19D4F–19D4F, 29D10–29D12, 3DDCD–3DDCD, 3EC62–3EC66, 3F473–3F473, 3F94D–3F94D, 3FA2D–3FA32, 3FAA0–3FAA0.

### 8 KiB physical bank accounting

Header separately 16 data bytes. CHR00–31 each 0 code, 8192 data, 8192 classified, 0 unknown. PRG indices below decimal.

|PRG|Code|Data incl. text|Classified|Unknown|
|---:|---:|---:|---:|---:|
|0|976|7216|8192|0|
|1|545|7647|8192|0|
|2|177|8015|8192|0|
|3|520|7672|8192|0|
|4|165|8027|8192|0|
|5|96|8096|8192|0|
|6|162|8030|8192|0|
|7|126|8066|8192|0|
|8|1283|6908|8191|1|
|9|180|8012|8192|0|
|10|171|8021|8192|0|
|11|156|8036|8192|0|
|12|778|7413|8191|1|
|13|704|7488|8192|0|
|14|2084|6108|8192|0|
|15|216|7976|8192|0|
|16|2026|6166|8192|0|
|17|1193|6999|8192|0|
|18|63|8129|8192|0|
|19|4011|4181|8192|0|
|20|402|7787|8189|3|
|21|75|8117|8192|0|
|22|0|8192|8192|0|
|23|0|8192|8192|0|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|0|8192|8192|0|
|27|0|8192|8192|0|
|28|1326|6866|8192|0|
|29|0|8192|8192|0|
|30|2316|5875|8191|1|
|31|6626|1552|8178|14|

[Pass-001 structural evidence, gameplay limits and redirect questions](r1-notes.md).

## Round 1 · commentary active

Input pass-001 verified, no lead IDs consumed or produced by disassembly. Nine open intervals per r1-notes.md. Output pending.

## Round 1 · commentary handoff

Input and output checkpoint pass-001 unchanged. [Readability handoff](../commentary/progress.md) covers all 4,192 current-source intervals including the nine explained unknowns. [Source](../commentary/source/game.asm), [reading](../commentary/reading-after.asm), [inventory](../commentary/review.json) and [verification](../commentary/verification.json) refreshed. Byte-identical rebuild SHA-256 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a. No classified range deferred. Final audit pending. No lead IDs consumed or produced. [Redirect notes](../commentary/uncertainties.md) include the absence of trap selectors in statically walked wrapper paths and synthetic-return comparisons. 20 structural bytes remain open. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

Round 1 commentary → [handoff](../commentary/progress.md), pass-001 unchanged. Reviewed across 4,192 ranges with 3,811 unit records, reading copy refreshed, [byte-identical](../commentary/verification.json). No lead IDs. Editorial audit reserved.

## Round 1 · redirect active

Input pass-001 and current commentary. Nine intervals, 20 bytes. No ready IDs on entry.

## Round 1 · redirect handoff

Pass-001 unchanged, 524284 classified, nine intervals and 20 unknown bytes. [A01](redirect/a01/handoff.md) compares native and interpreted epilogues, aligned module headers, runtime boundaries, BRK return paths, synthetic NOP labels and frame-hook alternatives. [Ledger](redirect/a01/check.txt) and [leads](leads.json) record 10 ready IDs totaling 14 proposed bytes, 0 newly accepted. hook-tail blocked on six bytes. Send combined batch for independent review. Existing artificial unification route reviewed, no new gameplay edits. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 2 · disassembly active

Input pass-001. A01 produced tail-shift, tail-retry, page-header, zero-text, vm-default, vm-ff, vm-resume, zero-tail, service-anchor, bank-anchor for review. hook-tail remains unresolved. Revisit deferred battle with a frontier province.

## Round 2 disassembly handoff, pass-002 • incomplete

ROM classification: 100.00% (524298 / 524304 bytes classified; 6 bytes unknown).

26,386 code, 497,912 non-code (240,720 Data, 11,432 Text, 245,760 Image). [Independent review](r2-notes.md) and [lead history](leads.json) verify tail-shift, tail-retry, page-header, zero-text, vm-default, vm-ff, vm-resume, zero-tail, service-anchor and bank-anchor. All 14 added bytes Static. Only hook-tail at physical 3FA2D–3FA32 inclusive remains unresolved, PRG31 $FA1D–22. No change to earlier observations. [Replay](scenarios.json) and [log](r2-log.json) cover province 18 invading 28 and personal combat. [Deploy](r2-deploy.json) includes 1,265 distinct physical opcode starts, 220 additional relative to all prior windows, all within classified code. Zero aggregate drops, 164,319 discarded details by design. No RAM edits this round.

[State](state.json) map.validate ok. [Export](../maps/current.json) identical to [checkpoint](../maps/pass-002.json), map SHA-256 4fa5a17f7652362c87032a9a46a6153f55335bfa3f9c301353397864777c23f1. [Verification](pass-002-verification.json) rebuilt generated/pass-002 byte-identical to 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a. Refresh commentary with 10 new regions, then reconsider six ambiguous bytes in redirect. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

Header 16 data, CHR banks 0–31 each 8192 data, 0 code and 0 unknown. PRG indices decimal.

|PRG|Code|Data incl. text|Classified|Unknown|
|---:|---:|---:|---:|---:|
|0|976|7216|8192|0|
|1|545|7647|8192|0|
|2|177|8015|8192|0|
|3|520|7672|8192|0|
|4|165|8027|8192|0|
|5|96|8096|8192|0|
|6|162|8030|8192|0|
|7|126|8066|8192|0|
|8|1284|6908|8192|0|
|9|180|8012|8192|0|
|10|171|8021|8192|0|
|11|156|8036|8192|0|
|12|779|7413|8192|0|
|13|704|7488|8192|0|
|14|2084|6108|8192|0|
|15|216|7976|8192|0|
|16|2026|6166|8192|0|
|17|1193|6999|8192|0|
|18|63|8129|8192|0|
|19|4011|4181|8192|0|
|20|402|7790|8192|0|
|21|75|8117|8192|0|
|22|0|8192|8192|0|
|23|0|8192|8192|0|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|0|8192|8192|0|
|27|0|8192|8192|0|
|28|1326|6866|8192|0|
|29|0|8192|8192|0|
|30|2316|5876|8192|0|
|31|6633|1553|8186|6|

## Round 2 · commentary active

Input pass-002, verified. Carry reviewed source from pass-001 with updated evidence and boundaries. No ready IDs remain.

## Round 2 · commentary handoff

Pass-002 unchanged. [Readability complete](../commentary/progress.md) across 4,194 ranges and 3,822 unit records. [Verified byte-identically](../commentary/verification.json) and [reading copy refreshed](../commentary/reading-after.asm). No lead IDs consumed or produced. [hook-tail](../commentary/uncertainties.md) remains open for redirect, six bytes at physical 3FA2D–3FA32. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · redirect active

Input pass-002 unchanged following [commentary](../commentary/progress.md), 4194 ranges covered and rebuild verified. No commentary lead changes. Reassess hook-tail using A01 and pass-002 evidence.

## Round 2 · redirect a02 handoff • incomplete

[Pass-002](../maps/pass-002.json) unchanged. [Rejection review](redirect/a02/handoff.md) and [exact complement](redirect/a02/test.txt) reassess hook-tail with calculated dispatch, alias, patch space and accepted instruction-padding comparisons. Six bytes physical [3FA2D,3FA33), PRG31 $FA1D..22 remain ambiguous between return stubs and reserve. [Leads](leads.json) updated hook-tail, none ready. 0 proposed, 0 accepted. Prior per-bank counts, execution coverage and [source verification](../commentary/verification.json) unchanged. No new gameplay or edits to map or source. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Coordinator decision after A02 · final editorial acceptance active

I accept [A02's rejection review](redirect/a02/handoff.md) for pass-002. Checked [tests](redirect/a02/test.txt), reproducer, original bytes and matching source. Physical 3FA2B begins eight 60 bytes. The palette branch and NMI call explain the first two separately, with no fallthrough. Physical 3F97A encodes FD0A, FD0B and FD0C separately, establishing that the module uses consecutive RTS stubs. That precedent blocks a simple uniform data inference but supplies no slot count here. Conversely the loop exit and explicit stacked NOP conventions in [round 2](r2-notes.md) do not recur in the tail. The entry at FA23 bounds the run without imposing a patch length. Selector overrun would read 6060 or A960 outside the supported literal domain, and the apparent VM aliases have different bank contracts. These constraints fail to distinguish any subinterval from reserve. A forced entry would work equally well under both models. No corrected inference or discriminating next experiment surfaced. Retain hook-tail unresolved, no ready leads. Terminal classification incomplete, editorial audit and document selection pending.

## Final editorial handoff · pass-002

[Editorial review](../commentary/progress.md) and [audit](../commentary/audit.json) passed across 4,194 ranges and 3,822 unit records, with a [byte-identical rebuild](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). No pending editorial ranges, lead changes, map changes or new toolkit issues. Structural classification remains incomplete at [hook-tail](redirect/a02/handoff.md), six bytes [3FA2D,3FA33) in PRG 31. Existing bank counts and execution coverage stand.

## Round 2 · terminal handoff · classification incomplete

ROM classification: 100.00% (524298 / 524304 bytes classified; 6 bytes unknown).

[Pass-002](../maps/pass-002.json) is final for this workflow. The rounded value includes 26,386 code and 497,912 non-code bytes in its numerator. The sole gap at physical 3FA2D–3FA32 inclusive is PRG31 $FA1D–$FA22 in the high slot. See the [coordinator assessment above](#coordinator-decision-after-a02--final-editorial-acceptance-active) and [A02](redirect/a02/handoff.md). [Lead history](leads.json) has ten verified and one unresolved, no ready follow-up. Reopen only on a discriminating entry, reserve layout or corrected inference. Natural battle and artificial epilogue remain distinct in [scenarios](scenarios.json).

Final checks passed for store validate, map validate, [checkpoint rebuild](pass-002-verification.json), [commentary audit](../commentary/audit.json), source hash, expanded reading copy and frozen comparisons. [Archive options](../archive-options.json) validated against the NES profile and document-selection rules. Eight additional records selected, three duplicate instruction files omitted, all Markdown accounted for. No archive, publication or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · disassembly active

Resume pass-002 under the user-authorized Manual Data exception limited to [[260653,6]]. Verify before writing. Reuse A02 and prior progression. No new research.

## Round 3 · disassembly handoff · pass-003

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Evidence supports 524,298 bytes. The remaining six count only under the user's batch exception. The [saved pass-002 state](state-pass-002.json) matched [pass-002](../maps/pass-002.json) exactly. Its full physical complement was `[[260653,6]]`, below the ten-byte limit. Only this interval, physical 3FA2D–3FA32 inclusive in PRG31 at $FA1D–$FA22, changed. Region 4194 records unlabeled generic Data via map.annotate with Manual provenance and zero confidence. Meaning unknown. [A02](redirect/a02/handoff.md) could not distinguish RTS stubs from reserve. The [hook-tail hypothesis](leads.json) remains unresolved. No new reachability claims, leads or experiments. Prior [gameplay](scenarios.json) and execution coverage stand.

26,386 code and 497,918 non-code including the fallback. Header 16/16 classified, each PRG and CHR bank 0–31 classified 8192/8192 with zero unknown. PRG31 now has 6,633 code and 1,559 data. All other per-bank splits match the round 2 table above.

[State](state.json) validated before and after annotation and on reload. [Export](../maps/current.json) matches [pass-003](../maps/pass-003.json). [Verification](pass-003-verification.json) confirms byte-identical rebuild. Refresh commentary for region 4194. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 3 · commentary and final editorial handoff

Pass-003 unchanged. [Review](../commentary/progress.md) and [strict audit](../commentary/audit.json) passed for 4,194 ranges and 3,822 units. [Rebuild](../commentary/verification.json) byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. Compared the entire inventory with the current map scaffold and the prior review. Only 4194 changed, with the ambiguity retained. No pending ranges or lead changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · redirect handoff review active

Pass-003 input. Reuse A02 under the six-byte exception without further research.

## Round 3 · terminal redirect handoff · pass-003

[Pass-003](../maps/pass-003.json) unchanged and identical to the current export. Map and source hashes match the [byte-identical rebuild](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json). All 524,304 bytes classified, zero unknown. Only `[[260653,6]]` (PRG31 $FA1D–$FA22) counts by user exception as Manual generic Data. [A02](redirect/a02/handoff.md) found no entry or layout evidence distinguishing RTS stubs from reserve. [Leads](leads.json) unchanged, ten verified, hook-tail blocked, none ready, added or updated. No new experiments or reachability claims.

## Round 3 · coordinator terminal handoff · pass-003

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

The user-authorized Manual Data fallback accounts for exactly `[[260653,6]]`. Structural proof covers 524,298 bytes. The [A02 review](redirect/a02/handoff.md) still applies. The adjacent returns have independent entries, while no comparable selector or reserve boundary distinguishes the six bytes after FrameHook. The exception changes only how the map records them. See [conclusions](investigation.md) and [source uncertainties](../commentary/uncertainties.md).

[Checkpoint](../maps/pass-003.json), current export, saved state and frozen commentary inputs agree. Store and map validation, [checkpoint rebuild](pass-003-verification.json), [editorial audit](../commentary/audit.json), [source verification](../commentary/verification.json) and reading copy comparison passed. [Archive options](../archive-options.json) retain the exception and verified NES profile. All Markdown accounted for under scripts/archive.py, with ten additional documents selected and six superseded instruction copies omitted. No archival, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

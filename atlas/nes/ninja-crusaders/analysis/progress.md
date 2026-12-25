# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace, no baseline or prior checkpoint. No incoming leads.

## Round 1 · pass-001 · incomplete

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

|8 KiB PRG bank|code|noncode|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0–5 each|0|8192|8192|0|
|6|1424|6768|8192|0|
|7–9 each|0|8192|8192|0|
|10|1228|6964|8192|0|
|11–12 each|0|8192|8192|0|
|13|7918|274|8192|0|
|14|7410|782|8192|0|
|15|3046|5139|8185|7|

728 regions with evidence. Code 21,026 bytes including 9,323 observed from 4,482 unique physical instruction starts, 11,703 static. Noncode 110,055 includes 49,152 image and 737 text. Count splits the $BFFF instruction across banks 13/14. No incoming lead IDs. [Routes and execution evidence](scenarios.json) include normal one/two player and artificial 3-1, 5-2, both boss phases, ending and game over. No aggregate drops or budget stops. Detail deliberately discarded at capacity zero. Earlier exploratory branches in p1end share aggregate history across restores, treated as mixed only. No toolkit issues found, see [report](toolkit-issues.md).

Static direct graph from traced roots, additional routine contracts and format inspection in [investigation](investigation.md). Only unknowns are physical $1E874–77 ($E864–67) and $1E904–06 ($E8F4–F6) in fixed bank 15. Redirect should inspect indirect or biased reads and routine stubs. Do not infer execution from the raw bytes. Commentary should review static paths and supply behavior labels and comments.

Baseline and [pass-001](pass-001-verification.json) byte-identical. map.validate succeeded, [internal](state.json), [current](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Map SHA256 9e5657b7ed187cc5ad37042d228a11ca9963150ac96661d5183ab568ee11f3cd.

## Round 1 · commentary active

Input pass-001. No lead IDs produced by disassembly.

## Round 1 · pass-001 commentary complete

Input and output structural checkpoint pass-001, unchanged at 131081/131088 classified (99.99%). Reviewed all 730 scaffold entries with 400 distinct units. All current-source naming and prose covered, including unknown boundary notes. [Commentary progress](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/pass-001-verification.json). No final audit. No incoming lead IDs. Produced [C1](../commentary/uncertainties.md) for redirect. The second phase builds $E864 from split immediates for a three-byte actor spawn, with a possible fourth-byte roster terminator. Check the boss type template and the fourth byte separately. Physical $1E904–06 remains ambiguous. Form identities, some data tails and static callers remain uncertain. No toolkit issues found, see [report](toolkit-issues.md).

## Round 1 · redirect active

Input pass-001 and commentary C1. Investigate both residual intervals.

## Round 1 redirect · pass-001 unchanged

[Review and residual ledger](redirect/r1-fixed/review.md) · [leads](leads.json). 131081/131088 classified, bank 15 only unknown. R1-A $1E874–76 ready from split pointer, template and artificial paired reads. R1-B $1E877 ready separately as static data from roster and code boundaries. Four proposed, zero accepted in redirect. R1-C $1E904–06 blocked after indexed, split, dispatch and word review, ambiguous returns versus padding. See [scenarios](scenarios.json) for final page and actor tests. No other actionable continuation. Next disassembly should independently review A and B. No toolkit issues found, see [report](toolkit-issues.md).

## Round 2 · disassembly active

Input pass-001, ready R1-A and R1-B from C1. Retain R1-C review.

## Round 2 · pass-002 · incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

|8 KiB PRG bank|code|noncode|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0–5 each|0|8192|8192|0|
|6|1424|6768|8192|0|
|7–9 each|0|8192|8192|0|
|10|1228|6964|8192|0|
|11–12 each|0|8192|8192|0|
|13|7918|274|8192|0|
|14|7410|782|8192|0|
|15|3046|5143|8189|3|

730 annotated regions. 21,026 code bytes including 9,323 Observed and 11,703 Static, 110,059 noncode. [Leads](leads.json) R1-A and B verified as separate Static Data at $1E874–76 and $1E877. R1-C blocked at $1E904–06 ($E8F4–F6). Reused [gameplay](scenarios.json) including 3-1, 5-2, both boss phases, game over, ending pages and [paired artificial test](redirect/r1-fixed/paired.log). No additional play or code coverage claimed. See [investigation](investigation.md) and [review](redirect/r1-fixed/review.md). Commentary should update UnresolvedPhaseBytes and its split reference for PhaseActorSpawn, preserve uncertainty about traversal of the zero and the three possible return stubs.

map.validate passed. [State](state.json), [current](../maps/current.json), [pass-002](../maps/pass-002.json), [assembly](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Map SHA256 3a737cfbdfd3cce9aa9b30fdd92814d455a7ffaf507ba4d8a0e4cc1b9b9998ec. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active

Input pass-002. R1-A/B accepted, R1-C unresolved.

## Round 2 · pass-002 commentary complete

131085/131088 classified, unchanged. [Preserved round 1](round-1/commentary/progress.md). [Current commentary](../commentary/progress.md) covers 731 entries and 401 units including the split pointer and separate R1-A/B records. [Verification](../commentary/pass-002-verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No readability gaps or new leads. [R1-C](../commentary/uncertainties.md) remains open at physical $1E904–06. Final audit pending. No toolkit issues found, see [report](toolkit-issues.md).

## Round 2 · redirect active

Input pass-002, R1-C remaining, no new commentary leads.

## Round 2 · pass-002 redirect complete, classification incomplete

[Rejection review and exact ledger](redirect/r2-boundary/review.md) · [leads](leads.json). 131085/131088 classified, no code or execution change. R1-A/B already accepted. Stack edits and switchable aliases do not resolve R1-C, physical $1E904–06 in PRG 15. No new proposals, no ready leads. Coordinator review pending. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · coordinator rejection decision and final editorial acceptance pending

I inspected the [R1 scan and review](redirect/r1-fixed/review.md), [R2 alias and stack review](redirect/r2-boundary/review.md), operand results, ROM boundary, caller, return and table consumers in pass-002. The JSR at $C60B consumes the carry from the first RTS. Unsigned indexing from $E8F7 excludes all three $60s from the stage flags. Lower-window candidates use the object bank or cannot index far enough. Neither those accesses nor the sound stack changes establish an entry. Three identical bytes are weak padding evidence here because they repeat the preceding valid single-byte exit and there is no independent layout convention or further subdivision. Unlike the separately bounded actor zero, either return slots or padding still fits each byte. Forced execution could demonstrate neither intended role. No corrected inference or productive test remains on the available evidence. Accept R1-C as unresolved for terminal incomplete handoff. No ready lead. Final acceptance uses pass-002 commentary.

## Round 2 · terminal incomplete handoff

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Percentage rounded. [Pass-002](pass-002-verification.json) is the final structural checkpoint. Bank 15, physical $1E904–06 inclusive, remains unknown. More precisely, BCC after the $C60B call tests carry from the phase routine. The later three bytes have no established entry. [Rejection review](redirect/r2-boundary/review.md) accepted. [Leads](leads.json) R1-A and R1-B verified, R1-C unresolved. Reopen for independent evidence of entry or a layout convention.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 731 inventory entries including the unknown gap and 943 unit records across 401 distinct units. [Maintained source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) match the final review. [Rebuild](../commentary/verification.json) byte-identical. Store and map validation passed. Frozen inputs agree with the current map and state. [Archive options](../archive-options.json) account for all nine additional Markdown files, retaining both research plans, both reviews and both prior commentary handoff documents. Only prior copies of operating instructions were excluded. No archive or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · pass-003 disassembly · complete under the user’s batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Evidence-backed classification alone remains 131085 / 131088 with 3 structurally unresolved. All 730 prior regions are unchanged. The map now has 731 regions, 21,026 code bytes (9,323 Observed and 11,703 Static), 110,059 evidence-backed noncode bytes and 3 Manual Data bytes, totaling 110,062 noncode. No new execution or gameplay. Prior [scenarios](scenarios.json) stand.

|Physical bank|Code|Supported noncode|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|0|8192|0|8192|0|
|1|0|8192|0|8192|0|
|2|0|8192|0|8192|0|
|3|0|8192|0|8192|0|
|4|0|8192|0|8192|0|
|5|0|8192|0|8192|0|
|6|1424|6768|0|8192|0|
|7|0|8192|0|8192|0|
|8|0|8192|0|8192|0|
|9|0|8192|0|8192|0|
|10|1228|6964|0|8192|0|
|11|0|8192|0|8192|0|
|12|0|8192|0|8192|0|
|13|7918|274|0|8192|0|
|14|7410|782|0|8192|0|
|15|3046|5143|3|8192|0|

[Pass-002](../maps/pass-002.json), saved state and current map matched exactly before the edit. Their full physical complement was [[125188,3]], within the ten-byte limit. The user authorized a structural-proof exception for this interval alone. map.annotate added unlabeled region 731 at [125188,125191), $1E904–06 inclusive, fixed MMC3 PRG 15 at CPU $E8F4–F6. Manual confidence 0.0 records unknown meaning. [R1-C review](redirect/r2-boundary/review.md) still stands. The three $60 bytes between the carry return and forward-indexed flags could be return stubs or padding. No entry or layout proof. [Leads](leads.json) R1-A/B remain verified and R1-C remains blocked on evidence. Commentary should preserve that ambiguity when reviewing region 731 and refresh the pass-002 source review against pass-003.

map.validate passed before and after annotation. The saved [state](state.json), [export](../maps/current.json) and validated [checkpoint](../maps/pass-003.json) match SHA256 6ef510e160302aa5c41a69e0d9fe3d286fa8bc53145ddd447296b94dc3d3237c. [Generated source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). ROM hash unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · pass-003 commentary complete

[Commentary](../commentary/progress.md) reviewed all 731 entries and 943 records across 401 distinct units. [Rebuild](../commentary/pass-003-verification.json) byte-identical. The refreshed [reading copy](../commentary/reading-after.asm) explains the Manual Data exception. No deferred ranges or new leads.

## Round 3 · pass-003 redirect complete

[Pass-003](../maps/pass-003.json), current map and saved state agree. Sorted physical regions cover [0,131088) without gaps or overlaps. The complement is empty. Structural evidence supports 131085 bytes. The [user exception](manual-fallback.md) covers the remaining three as Manual Data in PRG 15, physical $1E904–06 inclusive, fixed CPU $E8F4–F6. Redirect proposed and accepted zero additional bytes.

[Leads](leads.json) R1-A/B remain verified and R1-C remains blocked on structural evidence. None ready. Reused the accepted [boundary review](redirect/r2-boundary/review.md). Stack and alias checks found no entry and the repeated $60 bytes still admit returns or padding. Only independent entry or layout evidence could distinguish them. No research reopened or reachability claim added. Final editorial audit and verification pending.

## Round 3 · pass-003 terminal handoff under the authorized exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [checkpoint](pass-003-verification.json) covers 131085 evidence-backed bytes and exactly three [Manual Data bytes](manual-fallback.md) at decimal [[125188,3]]. R1-C remains structurally ambiguous. The accepted [review](redirect/r2-boundary/review.md) still applies. [Leads](leads.json) contain no ready work. The map and store both validated. No new execution claims.

[Final editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for 731 regions and 943 unit records. The [source](../commentary/source/game.asm) [rebuilt byte-identically](../commentary/verification.json) and the [reading copy](../commentary/reading-after.asm) was refreshed. [Archive options](../archive-options.json) retain the exception, game metadata, reviews and phase handoffs. Only six duplicate instruction files are omitted. No archive, publication or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

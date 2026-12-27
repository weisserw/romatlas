# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 • disassembly active
Input initialized workspace, no prior checkpoint or leads. Inspect and baseline pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

|Physical section start|Code|Data incl. image, text, padding|Unknown|
|---|---:|---:|---:|
|iNES 0000|0|16|0|
|PRG0 0010|3730|4462|0|
|PRG1 2010|3501|4690|1|
|PRG2 4010|1820|6371|1|
|PRG3 6010|940|7252|0|
|CHR0 8010|0|8192|0|
|CHR1 A010|0|8192|0|
|CHR2 C010|0|8192|0|
|CHR3 E010|0|8192|0|
|Total|9991|55559|2|

All 233 regions have evidence. [Internal map](state.json), [portable map](../maps/current.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json). Baseline and pass-001 validated and rebuilt byte-identically to workspace SHA-256. Map SHA-256 84b8bb4140425b832396280dd9d779df5298b1f5990244e229d9d598f7ca995a. Counts from [stats.py](r1/stats.py) before commentary. No supplied leads. No toolkit issues found in [issue log](toolkit-issues.md).

CNROM fixed PRG [0,1,2,3], physical offset = CPU minus $7FF0. [Static plan](r1/plan.py) and [instruction boundaries](r1/finalcfg.json) in decimal CPU addresses. Reset $9100 initializes stack and hardware. NMI $AC89 indirect through $02CE installed by $AC82, IRQ $AC8C RTI. Discovery from vectors alone 3287 instructions, then 3899 including five installed interrupts with register saves, DMA and RTI. Expanded to 4418 with menu and renderer dispatch ($ADF5, $AE49), demo interrupt and independent static contracts. Other indirect transfer $A3E8 reads reset vector. Budget 24000, use_observed false, no final truncation. Special routines have state/stack, loop and return evidence in [annotation inputs](r1/map1.py) and plan. No natural selection implied. Reviewed gap bounds, direct operands and surrounding patterns via [checks](r1/check.py). Audio event pairs, screen grids, tile records, help and CHR banks are non-code, specific subformats and use of blank bytes remain open. CNROM writes $AC9B/$CC27 change pattern storage, never PRG.

[Gameplay](gameplay.md) and [routes](scenarios.json) cover natural menu, manual, high difficulty, movement, vertical and horizontal flips, pause, fit, plus artificial loss and three accelerated wins to champion, Hall of Fame and replay. Trace windows are samples. [Natural](r1/play64.json) 958 distinct starts covering 2136 bytes marked Observed. Artificial [timeout continuation](r1/play71.json) 1031 starts and [champion continuation](r1/play111.json) 756 starts including overlaps, independently contained in static graph. Artificial observations do not confer natural provenance. Zero detail capacity intentionally discarded event detail, aggregate drops zero. Initial 350-frame traced probe timed out after 103 frames and was reset with trace cleared. Early single-button parameters were ignored, idle to 1887 then complete buttons arrays. Only play-prefixed route files and their cited successors should guide replay.

Residual physical $2D1E (CPU $AD0E) between RTS at $AD0D and hex formatter $AD0F, and $4DA9 (CPU $CD99) after JMP $CD8C and before branch target $CD9A. Both are single $60 bytes with no linear fallthrough or direct reference, no matching adjacent little-endian pointer in PRG. Isolated return versus inert separator is unresolved. Redirect can check computed entries or an independently bounded local convention for stub routines or data. No evidence for ordinary gameplay selecting these offsets, no grounds to force PC. Commentary should use the full verified source. Classification alone does not establish readability or final completion.

The alternate Level One computer selection and [assisted motion](r1/play147.json) added 32 sampled starts including AI input $D249, within static graph. The manual route does not explain the two residuals. See scenarios for sampling details, evidence and deferred variations.

## Round 1 • commentary active
Input pass-001 verified, no lead IDs consumed or produced. Both residuals reserved for redirect. Percentage reported.

Round 1 commentary complete against unchanged pass-001. [Scope](../commentary/progress.md) covers all 235 entries and 335 unit records. [Verification](../commentary/verification.json) byte identical. Reading copy refreshed. No lead IDs consumed or generated.

## Round 1 • redirect active
Input pass-001 with [two unresolved bytes](../commentary/uncertainties.md). Check transfer and layout evidence including alternatives to direct entries.

## Round 1 • redirect r1-control • pass-001 incomplete

[Exact complement and rejection review](redirect/r1-control/review.md) and [empty lead pass](leads.json). Added stack, split vector, sibling return and bank-index checks. No supported distinction between inert bytes and return stubs at physical $2D1E and $4DA9. Proposed/accepted 0/0. Unchanged verified map, 9,991 code + 55,559 data, 2 unknown. Existing broad routes reviewed, no new runtime edits. No credible next test identified. Coordinator review required. Current commentary complete, editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found, no toolkit blockers.

## Round 1 • coordinator rejection review and final editorial acceptance
Reproduced [transfer checks](redirect/r1-control/complete.txt) from check.py and inspected the [review](redirect/r1-control/review.md) against the source. At $AD0E the first return already completes both waits. The apparent stacked address crosses the sound list into the LDA opcode. The ordinary picture quotient and screen bank selects do not reach index $6F. At $CD99 the poll jumps away and the help branch starts beyond it. The shifted split index cannot reach $BC. Both dispatch tables consume adjacent words, and no stack imbalance supports a computed return. All seven comparable accepted post-exit returns have independent edges. This does not require a live caller, but neither orphan has a separate contract or non-code pattern. Neither a forced return nor another player variation would discriminate. No new or improved lead. Accept terminal incomplete classification at pass-001, no additional cycle. Final editorial checks in progress.

## Round 1 • terminal handoff • classification incomplete

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

[Pass-001](pass-001-verification.json) retained unchanged after [redirect](redirect/r1-control/review.md). No ready [leads](leads.json). Physical $2D1E and $4DA9 remain unknown. [Editorial findings](../commentary/progress.md), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) cover the final [source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm). 235 reviewed regions including unknowns and 335 units. No toolkit issues found. [Selection](../archive-options.json) preserves the redirect plan and conclusions. The omitted notes are duplicated in full above. No archive or publication performed.

## Round 2 disassembly • pass-002 • commentary handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This count includes the user's explicit batch exception. Structural evidence covers 65,550 bytes, with 2 additional Manual Data bytes of unknown meaning. The ordinary structural proof remains incomplete for those two bytes. Subtracting all 233 supported intervals in the validated pass-001 state from physical file offsets [0,65552) gave exactly `[[11550,1],[19881,1]]` (decimal offset, length), within the 10-byte limit. Fixed CNROM PRG [0,1,2,3] maps $2D1E to CPU $AD0E and $4DA9 to $CD99. Each $60 could be a return stub or inert byte. The [prior review](redirect/r1-control/review.md) found neither a discriminating transfer nor a non-code pattern. No claim of execution, padding or disuse.

Loaded state and used map.annotate only for these two singletons (234 and 235), with Manual provenance and confidence 0 to reflect absent structural proof. All previous records unchanged. No new research, gameplay or [leads](leads.json). Natural sampled coverage remains 2,136 bytes.

|Section|Code|Supported data|Manual data|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG0|3730|4462|0|0|
|PRG1|3501|4690|1|0|
|PRG2|1820|6371|1|0|
|PRG3|940|7252|0|0|
|CHR0|0|8192|0|0|
|CHR1|0|8192|0|0|
|CHR2|0|8192|0|0|
|CHR3|0|8192|0|0|
|Total|9991|55559|2|0|

Total data including the exception is 55,561 bytes. All 235 regions validated. [Saved state](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-002.json) match SHA-256 14ceeab7755672263187b64afa1ed256847e49c56556c827ed0a9a872611471d. [Verification](pass-002-verification.json) confirms a byte-identical rebuild against the unchanged input. [Toolkit log](toolkit-issues.md) — no toolkit issues found. Commentary should refresh review against [pass-002 source](../generated/pass-002/game.asm), preserving both uncertainties. Editorial acceptance pending.

## Round 2 commentary and redirect handoff

Reported the classification percentage before commentary. Input and output pass-002 unchanged. No lead IDs consumed or produced. The [commentary worker](../commentary/progress.md) completed all 235 regions and 335 unit records with a [byte-identical rebuild](../commentary/verification.json) and refreshed reading copy. Prior source and review remain in [round 1](round-1/commentary/). Redirect is limited to confirming the prior rejection still applies under the user exception.

## Round 2 redirect • r2-exceptions • pass-002

[Checkpoint](../maps/pass-002.json) unchanged, SHA-256 14ceeab7755672263187b64afa1ed256847e49c56556c827ed0a9a872611471d. Compared with pass-001, only Manual Data records 234–235 and next_id changed. Reviewed source differs only in the two boundary comments. The [r1-control rejection](redirect/r1-control/review.md) still applies in fixed PRG [0,1,2,3]. At [$2D1E / $AD0E](../commentary/source/game.asm#L4170) EnableNmi has returned. At [$4DA9 / $CD99](../commentary/source/game.asm#L5191) the poll loop and help path skip the byte. These facts exclude fallthrough. Neither the prior transfer and stack checks nor neighboring layouts distinguish a separate RTS from an inert $60. No new reachability claim or experiment.

[Leads](leads.json) added or improved 0, redirect bytes proposed/accepted 0/0. Map complete by exception, 0 unknown, 2 structurally unresolved Manual Data bytes. No changed premise warrants reopening either case. Ready for coordinator editorial review.

## Round 2 terminal handoff • pass-002 • complete under the authorized exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Structural evidence covers 65,550 bytes. Only the user-authorized [Manual Data exceptions](manual-fallback.md) at decimal physical ranges `[[11550,1],[19881,1]]` close the map. The earlier direct-edge and stack results exclude the proposed routine paths but leave independent return stubs and inert bytes possible. No new lead or execution claim follows. Accepted the r2-exceptions handoff without further research.

Both map validations passed. [Checkpoint verification](pass-002-verification.json) and [commented source verification](../commentary/verification.json) matched SHA-256 81e0a8aa130b5b26e17c86db94cfd0b618beb9361001de09249ea0064e6f82d9. [Strict editorial audit](../commentary/audit.json) passed on all 235 regions and 335 units. The [reading copy](../commentary/reading-after.asm) is current. [Document selection](../archive-options.json) retains both historical handoffs, the redirect review and the fallback. Omitted Markdown consists of duplicate notes and copies of worker instructions. No archive, publication or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

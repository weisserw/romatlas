# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Pass-002 final disposition

The [redirect review](redirect/r1-control/review.md) still applies. No new leads. [Final acceptance](progress.md) and [strict audit](../commentary/audit.json) completed with all bytes mapped, including the two [manual exceptions](manual-fallback.md). Their structural roles remain unresolved.

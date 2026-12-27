# Disassembly progress

At initialization the workspace had no baseline or classification. See the terminal handoff below for the final result.

## Round 1 — disassembly in progress

Input is the initialized mapper 3 workspace. No prior checkpoint or leads.
### Round 1 disassembly checkpoint
ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Incomplete. Only D1-RTS physical $0FF9 unresolved. D1-VECTORS, D1-CALLBACKS, D1-DATA and D1-PROGRESSION verified. [Investigation](investigation.md) and [routes](scenarios.json) cover static and artificial evidence. 463/463 regions have evidence, 48 labeled. Commentary review pending. 17496 code bytes including 6670 observed bytes, 48055 non-code. Remaining static confidence 0.98 is a judgment.

|Bank|Code|Non-code|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG0|5752|2439|1|2953|
|PRG1|16|8176|0|0|
|PRG2|7931|261|0|2180|
|PRG3|3797|4395|0|1537|
|CHR0|0|8192|0|0|
|CHR1|0|8192|0|0|
|CHR2|0|8192|0|0|
|CHR3|0|8192|0|0|

Baseline and pass-001 verified, then corrected CD87 palette label and verified [pass-001b](pass-001b-verification.json). Internal map.validate and stock validation passed. [Current map](../maps/current.json) SHA-256 977ab7a045afb15f6bf08af6aea864758a350666644f9397a030fca7ac22d57d. Generated assembly rebuilt identical to 88dccbec4016e8462ff18b8af4c7b0461b9c11df2357d07c8c4f67634394f569. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary in progress

Input pass-001b, D1-RTS open at physical $0FF9.

### Round 1 commentary checkpoint

[Commentary handoff](commentary1-handoff.md) and [verification](../commentary/verification.json). Readability complete across 464 entries. Structural coverage remains 65,551 / 65,552, unknown [0x0FF9,0x0FFA). Redirect C1-DECIMAL concerns seven classified bytes. No toolkit issues found. Final editorial audit pending.

## Round 1 — redirect in progress

Input pass-001b and verified commentary. Investigate C1-DECIMAL and D1-RTS with related static edges and progression checks.

## Redirect r1 • pass-001b
[Review](redirect/r1/review.md), [leads](leads.json), [progression](scenarios.json). C1-DECIMAL ready, seven bytes to correct from forced fallthrough. D1-RTS remains sole unknown after independent callback, stack, layout and pause review. Game C 16-16 two-player loss and ranking tested. Map and commentary unchanged. Next disassembly should review C1-DECIMAL and preserve both r1 trace contexts if updating provenance.

## Round 2 — disassembly in progress

Input pass-001b, redirect r1. Review C1-DECIMAL and trace additions. D1-RTS still unresolved.

## Round 2 disassembly • pass-002

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Incomplete. C1-DECIMAL verified by [pass2.py](pass2.py) and [redirect evidence](redirect/r1/static.txt). CNROM slots 0–3. Only $D984 branches into the $D98E tail. LDA #$30 clears Z, STA preserves it and $D992 returns to $D93A. No independent edge or fetch into the former decode. Widths 2/3/4/8, descending Y, compare and subtraction from $D940 and $D954 and eight exact powers of ten support Static DecimalWeights [59A4,59BC), CPU $D994–$D9AB. CopyString follows with callers $8537, $C634 and $D4AF. The data barrier removes just four starts (seven bytes), leaving 8351 candidates. Carry commentary forward by physical offset, moving DecimalWeights to the start and reviewing formatter aliases and split regions. Frozen round 1 unchanged.

[Routes](scenarios.json) already cover A/B progression, bonus, wrap, credits, Game C two-player ending and pause. Reused [fetch1](fetch1.json), [natural](redirect/r1/natural.json) and [shortcut](redirect/r1/shortcut.json) without repeating play. New physical starts 47 ordinary and 378 artificial with 18 shared, adding 849 observed bytes. Combined 3640 starts, 7519 bytes, including 1856 starts (3912 bytes) seen naturally and 1784 (3607 bytes) only after edits. All aligned. D1-RTS still blocked at physical [0FF9,0FFA), CPU $8FE9. The [callback review](redirect/r1/review.md) and SeedFrameState copy leave both residual data and an isolated RTS viable. No comparable layout or independently supported entry. Repeat play with the same handlers cannot distinguish those roles.

|Bank|Code|Non-code|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG0|5752|2439|1|3001|
|PRG1|16|8176|0|0|
|PRG2|7924|268|0|2450|
|PRG3|3797|4395|0|2068|
|CHR0|0|8192|0|0|
|CHR1|0|8192|0|0|
|CHR2|0|8192|0|0|
|CHR3|0|8192|0|0|
|Total|17489|48062|1|7519|

All 506 regions carry evidence, 48 labels. Static confidence 0.98 is judgment. Internal and stock validation passed. [Map](../maps/pass-002.json) SHA-256 14ca5407dfcb208371b64c57aa43c436fcf00f4d57241d0be2f45e16744807f7. [Verified rebuild](pass-002-verification.json) byte-identical to 88dccbec4016e8462ff18b8af4c7b0461b9c11df2357d07c8c4f67634394f569. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary in progress

Input pass-002, C1-DECIMAL corrected, D1-RTS remains open.

## Round 2 — redirect in progress

Input pass-002, verified round 2 commentary. Review remaining D1-RTS against current evidence.

## Redirect r2 • pass-002 incomplete

[Rejection review and handoff](redirect/r2/review.md), [leads](leads.json). Confirmed sole unknown [$0FF9,$0FFA) from internal regions. The r1 cut marks the preceding data end. Demo reseeding and random carry corroborate the field length but leave $60 equally compatible with a residual constant or a return stub. Pause and decimal changes supply no new target. No promising revised test, no ready leads, zero bytes proposed or accepted. No toolkit issues found.

## Round 2 — coordinator rejection review and final acceptance

[Commentary 2](commentary2-handoff.md) refreshed pass-002 after C1-DECIMAL. All 507 entries reviewed and rebuild verified, no new leads. [Redirect r2](redirect/r2/review.md) retained D1-RTS. I checked the raw boundary and NMI vector, SeedFrameState, both six-byte demo seed loops, MixRandomState, the callback dispatcher and its 17 scheduling sites, and the [r1 incoming edges and layout comparison](redirect/r1/static.txt) against [the scan](redirect/r1/static.py). The cut shows an end, without proving the next byte is code. The seed ends before the byte and the vector starts after it. These constraints do not make the isolated value a data pattern. The synthetic stack would admit any RTS and no independent operation distinguishes this one, unlike the double pull and jump in ExitToMenu. An unobserved handler could qualify with sufficient static evidence. No supported alternative test remains. Accept terminal incomplete at pass-002, with editorial verification pending.

## Terminal handoff — Pipe Dream, US NES

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

**Incomplete after rejection review.** Rounding hides the one unresolved byte. [Pass-002](pass2-handoff.md) has 17,489 code and 48,062 non-code bytes. The 7,519 observed code bytes include 3,607 seen only after debugger edits. [Scenarios](scenarios.json) distinguish these routes. C1-DECIMAL is corrected. [D1-RTS](leads.json) remains unknown at physical $0FF9, CPU $8FE9. The [rejection review](redirect/r2/review.md) leaves no ready lead. Reopen on independent evidence distinguishing a stub from residual data.

The configured binary validated both [state](state.json) and [map](../maps/current.json). Both matched the frozen pair and [pass-002 map](../maps/pass-002.json). The [checkpoint](pass-002-verification.json) and [current commentary](../commentary/verification.json) rebuilt byte-identically. [Editorial audit](../commentary/editorial-audit.md) passed for [507 regions and 686 unit records](../commentary/audit.json). Verified the [reading copy](../commentary/reading-after.asm) against the [source](../commentary/source/game.asm) after the final edits. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve seven additional results and omit only three identical copies of instructions. [US cartridge](https://nescartdb.com/profile/view/2544/pipe-dream) and [release listing](https://www.nintendolife.com/games/nes/pipe_dream) confirm 1990. The [manual](https://www.world-of-nintendo.com/manuals/nes/pipe_dream.shtml) describes the flow distance requirement. No archive, publication or cleanup performed.

## Round 3 disassembly • pass-003

**Complete under the user's batch exception only.** Map coverage including the authorized fallback follows.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Evidence-backed structural coverage remains 65,551 / 65,552 (99.99847%). One byte remains ambiguous. Before editing, the internal state and current map both matched [pass-002](../maps/pass-002.json) and the frozen commentary pair. Subtracting all non-Unknown physical intervals from the entire image, header included, yielded exactly `[[4089,1]]` in decimal offset and length, within the ten-byte limit.

The user explicitly waived structural proof for this residual alone. Applied map.annotate to physical [$0FF9,$0FFA), CPU $8FE9, fixed CNROM PRG0 in slots [0,1,2,3]. Region 534 is generic Data of unknown meaning, Manual confidence 0, unlabeled. [D1-RTS](redirect/r2/review.md) remains blocked as a structural claim. The sixteen copied defaults end before $60 and NMI begins immediately after it. A residual constant and an isolated RTS remain plausible. No execution or reachability claim. Revisit only with independent entry, consumer or layout evidence. C1-DECIMAL remains verified. No ready leads or new research.

|Bank|Proven code|Proven non-code|Manual fallback|Map unknown|Observed code|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|0|0|
|PRG0|5752|2439|1|0|3001|
|PRG1|16|8176|0|0|0|
|PRG2|7924|268|0|0|2450|
|PRG3|3797|4395|0|0|2068|
|CHR0|0|8192|0|0|0|
|CHR1|0|8192|0|0|0|
|CHR2|0|8192|0|0|0|
|CHR3|0|8192|0|0|0|
|Total|17489|48062|1|0|7519|

Mapped non-code totals 48,063 including fallback. Reused [scenarios](scenarios.json) and [pass-002 execution evidence](pass2-handoff.md) covering later A/B, wrap, bonus, credits and two-player C ending. Of 7,519 observed code bytes, 3,912 were seen naturally and 3,607 only with edits. No new fetches.

All 507 regions have evidence entries, including the authorization record, with 48 labels. All 506 previous regions unchanged. Only region 534 and the next ID increment differ. Internal validation after reload and portable validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint map](../maps/pass-003.json) identical at SHA-256 c2da8cbd847d9d7830dcc9d9628d04543792c9d4af22720cfbc50f203a5d7dac. [Verified rebuild](pass-003-verification.json) byte-identical to ROM SHA-256 88dccbec4016e8462ff18b8af4c7b0461b9c11df2357d07c8c4f67634394f569. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Carry the one-byte uncertainty into commentary.

## Round 3 commentary • pass-003

[Current-source readability complete](../commentary/progress.md) across 507 entries and 346 distinct units, no deferred ranges. [Round 2](round-2/commentary/) preserved. Only [UnresolvedBoundary](../commentary/source/game.asm#L2385) changed in source. Decimal [[4089,1]] alone carries user-authorized Manual Data of unknown meaning. [D1-RTS](../commentary/uncertainties.md) remains ambiguous between residual data and an isolated RTS. No new leads or research. Evidence supports 65,551 bytes independently. Fresh [verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Final editorial audit pending.

## Round 3 redirect • pass-003

[Closure review](redirect/r3/review.md) verified 507 contiguous regions, zero map gaps, and 65,551 independently supported bytes of 65,552. Only decimal `[[4089,1]]` relies on user-authorized Manual Data of unknown meaning. D1-RTS remains structurally blocked on unchanged evidence. No ready leads or redirect changes to classification. Final editorial audit and verification pending.

## Round 3 terminal handoff for Pipe Dream

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This map count includes the user's explicit batch exception for decimal `[[4089,1]]` alone. Independently supported classification remains 65,551 of 65,552 bytes, with 17,489 code and 48,062 non-code. The single Manual Data byte at physical $0FF9 has unknown meaning and confidence zero. The [round 2 review](redirect/r2/review.md) still holds. The prior scan tested direct edges and pointer forms, leaving computed entry possible. The reset copy excludes the byte and the NMI vector targets its successor. Neither constraint decides between an isolated RTS and residual data. [D1-RTS](leads.json) remains unproven. [Redirect closure](redirect/r3/review.md) produced no ready leads. The authorized workflow is complete with that exception.

[Pass-003](pass3-handoff.md) is the final checkpoint. The configured binary validated [state](state.json) and [portable map](../maps/current.json). Both match [the checkpoint map](../maps/pass-003.json) and frozen commentary inputs. The [checkpoint](pass-003-verification.json) and [commented source](../commentary/verification.json) independently rebuilt byte-identically to the unchanged input. [Editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for all 507 regions and 686 unit records. The [reading copy](../commentary/reading-after.asm) matches the current source. No outstanding editorial work. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve the fallback and game profile. Checked the US cartridge CRCs and release year against [NesCartDB](https://nescartdb.com/profile/view/2544/pipe-dream) and the distance condition against the [manual](https://www.world-of-nintendo.com/manuals/nes/pipe_dream.shtml). All 29 Markdown paths accounted for under the archive selection rules, with 13 additional documents retained and only six duplicate instruction copies omitted. No archive, publication or cleanup performed.

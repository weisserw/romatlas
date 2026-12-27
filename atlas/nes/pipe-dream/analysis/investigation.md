# Investigation ledger

The final checkpoint is pass-002. Follow workflow.md's completion and investigation contract.

## Round 1 • Pipe Dream
No incoming leads. CPU addresses in hex, physical offset = CPU − 7FF0. Mapper 3 fixes PRG slots 0–3. All ranges half-open.

* D1-VECTORS verified. FFFA words 8FEA (NMI saves registers), 8000 (SEI, CLD, PPU reset), 912B (RTI) gave 7895 static candidates at 20000 instruction budget, only indirect diagnostic 9115. No overlap or illegal flow encountered. All 3233 distinct physical starts in [fetch1.json](fetch1.json) matched final candidates. Trace aggregate_dropped 0, all 781694 detail events discarded by design at capacity 0. No execution budget stops. Natural and artificial lists separated there, snapshots branch from clean pre-edit points per [scenarios](scenarios.json). Initial frame 180 identity probe was untraced.
* D1-CALLBACKS verified. 915C stores X/Y at 06B4/5, NMI stages them to 13/14 and pushes 9117 before JMP (13) so RTS resumes 9118. Immediate pairs before 8086, 8283, 8475, C392, C3B4 and C692 justify 81D5, EC5F, 916F, EC8C, ECAD, EC03. Includes controller sampling, timer, D806, E92C and EE10. Other static islands grounded in paired timer, scrolling, audio, stack and delay contracts in [map1.py](map1.py) static dictionary, not natural reachability. E20F removes one return address like E20B, then directly reuses 80E9 entry instead of returning carry. F883 nested delay between display loaders. 8355 total candidates. Helper map1.py documents initial empty-store construction only. Current run.py serve opens the saved store, do not insert overlapping regions again.
* D1-DATA verified. Compared every intervening range with indexed references (inspect1.py and extra1.py), split immediates, neighboring exits and repeated record layouts. Map evidence lists consumers or visible patterns. Sound sequence pairs end near B542 where tile rows start. Menu options, flow tables, graphics and text are composite data, no exact original substructure implied. 812F copies 106 bytes including next opcode, 15 seven-byte ranking entries end at 824F. CHR identity supported by header, mapper windows, repeated planar patterns and 8E72 latch. No PRG execution implied there.
* D1-PROGRESSION verified. See scenarios and [gameplay](gameplay.md). 8E89 indexes 4-byte level records, C1CC indexes speed, EB49 and E7DA compare DE with D7 and reload via D4/D5, E7E2 decrements D9 before flow advance. E125 gates clear on remaining distance, E132 increments clear count, E170 wraps B, E341 decrements lives, C5F4 selects bonus. All later screenshots inspected live, reproducible via routes. Aggregate traces sample windows only. No need to repeat routine play.
* D1-RTS blocked pending redirect. Physical [0FF9,0FFA), CPU 8FE9. 802D starts X=15 and copies 8FD9–8FE8 only. 8FD8 already returns. Hardware NMI starts 8FEA. No contiguous E9 8F word in PRG and no matched fetch. An isolated 60 might return for a no-op callback, or be residual data. Check split register constants and computed targets, stack conventions or separate data extent. No new forced PC test could decide this alone.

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

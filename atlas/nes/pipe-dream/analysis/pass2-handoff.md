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

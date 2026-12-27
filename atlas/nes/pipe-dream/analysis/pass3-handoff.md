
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

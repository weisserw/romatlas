# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. The working notes now pair 6502 entry points with purpose and algorithm details across all ten executable PRG banks. Shared library copies, branch labels, operand definitions, data and inventory integration still pending. D1-residual is unchanged. Frozen baseline verification passed.

## Round 1 handoff • current-source commentary complete

Input [pass-001](../analysis/progress.md) and the frozen baseline still match map and state SHA256 752814d1ea40216eb234f7d2a86a01b74dc6105d780712795ffad3cb508cef11. No map changes. D1-residual remains open for redirect. No other structural change proposed.

Reviewed all 1,372 scaffold entries in [review.json](review.json). The 1,878 unit records split routines at evidence boundaries and cover all 63,352 code bytes, including all 29,979 instructions. The data and padding scope is 133,260 bytes, including the header and all 64 KiB of CHR. Boundary notes cover the six unknown runs totaling twelve bytes. No classified ranges deferred. Editorial audit remains pending for final acceptance.

[Local assembly](source/game.asm) and [reading copy](reading-after.asm) include player field offsets, record and register names, switched directory views, action IDs, mapper constants and routine and branch names. Examples include the day directory and eighteen-byte records near line 848, decimal award accumulation at 3658, the player vector contract at 8569, collapse replacement at 17227, audio commands at 24782, distinct title demo and interactive paths at 28073 and 28097, and the split across the two fixed banks at 32260. The [limits and redirect questions](uncertainties.md) distinguish unresolved game meanings from structural ambiguity. The local working notes and Python helpers document how this pass was assembled. The maintained source takes precedence over these one-pass helpers.

After the symbolic pass verified, a later definition filter accidentally omitted ApuFrameCounter. Restored that definition and ran commentary.py verify again. [Final verification](verification.json) passed byte-identical to af3a6dd82755df81d1be1def17336db953ab50001cd8f2f6654e91db7f8e65ad with game.asm SHA256 b2e358706541095ec6990010ed7458592398759d5e567e2c96a788a36f23f0f3. commentary.py read refreshed the reading copy. No toolkit issues found. [Toolkit report](../analysis/toolkit-issues.md).

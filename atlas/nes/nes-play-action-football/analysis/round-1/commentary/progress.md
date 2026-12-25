# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for the classified source of pass-001

[Assembly](source/game.asm) and [reading copy](reading-after.asm) cover the header, PRG 0–15 and all sixteen CHR slices. [Inventory](review.json) retains all 1,578 ranges. All 1,211 code ranges have units spanning their entire length. The 148 data ranges and 16 image slices have format or boundary notes. The 203 unknown gaps retain their status and have explicit limitations. 1,583 unit records include fragments at changes of execution view. No currently classified range deferred.

The source uses shared RAM, hardware and field symbols, explicit entry labels and local destination names. The pass combined instruction and reference analysis with hand-written explanations for major systems. Examples include TickClock at line 17735, DispatchInlineWord at 20108, RunScene at 25833 and CallBothBanks at 29047. Multi-condition exits include both directional scroll exits. Raw CPU references remain where an alias or object cannot be resolved safely. The pass-specific editing scripts in analysis depend on the frozen pass-001 layout and must not be run over future edits.

[Fresh verification](../analysis/commentary1-verification.json) matched the original ROM byte for byte, SHA-256 2d0c1e9d60241510dcd40f8a8492680f6cbd232d658ad5461d87e7b5196ce83f. The reading copy was refreshed after verification. Source location and code-unit length checks passed. Final editorial audit remains pending. Classification is still 209,325 of 262,160 bytes. See [uncertainties and redirect questions](uncertainties.md) and [exact remaining gaps](../analysis/gaps1.json). No new toolkit issues found.

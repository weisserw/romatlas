# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff — pass-001

Prepared once from map and state d14271b7 after confirming no prior commentary. Reviewed all eight AxROM windows in [game.asm](source/game.asm). The [inventory](review.json) preserves all 1,302 scaffold entries. It records 1,876 physical units including splits across execution-provenance boundaries. All 25,531 classified instructions, 219 data, 2 text and 16 padding regions, and 20 unknown intervals have source coverage. No current readability range deferred. Final editorial audit remains pending.

Named 1,038 routines or significant internal entries and 1,819 additional branch destinations. Checked that the 365 shared targets among those additional labels do not encode one incoming condition. All instruction memory operands and direct transfers are symbolic. Constants identify the bank services, screen modes, button and status masks, headings and common PPU actions. Preserved biased table bases independently of their storage boundaries. Examples include [controller polling](source/game.asm#L9146), [integer separation calculation](source/game.asm#L13261), [music timing](source/game.asm#L17680), [ranked drawing](source/game.asm#L19611), [composite clipping](source/game.asm#L28288) and [object loading](source/game.asm#L31607). The local worksheets are historical aids. Maintain the buildable source and inventory directly.

An intermediate rebuild caught an incorrect reset alias on the replicated jumps. Window zero jumps to initialization and the seven physical copies encode the local reset loop. Corrected the aliases, then reverified the full linked image and refreshed the [reading copy](reading-after.asm). [Verification](verification.json) reports byte identity with input SHA-256 8b09b892d0623c223072a09a293de5d61d5a70e8fb4b6acddcf11c51b15598b6, source SHA-256 6a9e8e5ea75cbf66b49a148a7858fc050b1768f7d385e4af09fa0654584a8feb. The frozen comparison files and pass maps are unchanged.

Classification remains incomplete with 45 unknown bytes. See [uncertainties and redirect questions](uncertainties.md) and [pass-001 physical coverage](../analysis/progress.md). No additional runtime tests or changes to reachability. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found, no blockers.

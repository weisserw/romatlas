# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round one working notes

Inspected all 191 entries including the four gaps. Handwritten notes and branch targets are in analysis/notes1, with field dictionaries in analysis/commentram and analysis/commentaliases. Remaining work is to apply these throughout physical [0,65552), check the review and verify the result. No phase handoff yet.

## Round one handoff • pass-001b

Completed current-source readability over physical [0,65552). [Source](source/game.asm) has 1,149 labels and named memory, hardware, field and constant operands. The [review](review.json) retains all 191 scaffold regions. All 378 units have physical ranges, source locations and summaries. A local consistency check matched every unit label to its source line and all ranges to the 65,552-byte input. The final editorial gate remains pending.

The reset signature, queue and split timing, score carries, stage cell decoder, packed collision cache, option trail, formation and boss behavior, and audio command decoder have source-local explanations. InputSequences shows both button orders. Dispatch directories now name their handlers. Context-specific aliases distinguish common actor planes from timers, movement components and wall addresses. Numeric immediates remain for arithmetic, individual frame IDs and local thresholds.

[Verification](verification.json) passed after the initial symbol pass and again after correcting context-sensitive names and expanding pointers. Final source SHA-256 1547a5df9838fa6f5fac5b434cf07e0c8e65ac7166aef1db37ce5b18bcb39a7e. The rebuilt ROM matches input SHA-256 cda334d473ae84fbda5df431e6618b46d9541da9fc572bd9035dccfb0df4e33d byte for byte. [Reading copy](reading-after.asm) refreshed. No deferred source ranges or structural changes. Preserve the existing source for carry-forward. The analysis helpers are specific to the first frozen baseline.

See [uncertainties](uncertainties.md) for the four unclassified bytes, timing-dependent shortcut hypotheses, input assumptions and data boundaries. No extra gameplay mutations or runs. No toolkit issues found.

## Round one final editorial acceptance • pass-001b

The frozen structural map and state still match the active checkpoint. Retained the earlier [reading copy, review and verification](../analysis/redirect/001-returns/commentary-input/) for the line references in redirect 1. Rechecked all unit anchors and physical ranges, branch and RAM operands, role-specific aliases and source-relative inventory paths. Updated the return and directory boundary notes, pulse-one gating, assisted continue and stage-five evidence, exact static shortcut conditions, ship explosion index, projectile scan and packed score arithmetic. See [uncertainties](uncertainties.md) for remaining limits.

The [final editorial audit](audit.json) passed for 191 regions and 378 units. It ran a fresh [byte-identical verification](verification.json) and refreshed the [reading copy](reading-after.asm). Final assembly SHA-256 4d3000c75bddcb150cc614c657c7692d4e74bb94afdfdcef35827abe9a8f920a. All four unknown singletons remain unexplained structurally and documented in source. No pending editorial ranges or toolkit findings.

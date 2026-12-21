# Final editorial review • pass-001b

Retained the complete prior review of [game.asm](source/game.asm) against the frozen map. The [redirect checks](../analysis/redirect/r1-contracts/result.md) found no structural changes. I checked the affected routines, operand aliases, explanatory coverage across physical scaffold breaks, and the names of direct targets and embedded immediate entry points. No address-based symbol definitions or unresolved source gaps remain.

* The two player directories contain 71 far and 72 near frame records. The source now explains the five pose capability masks used in controls, the common follow-through index, and the alternate sequences beyond the first wrap.
* The effect reader accounts for both step lengths and the zero-period exit. The two exceptional noise records leave bytes of uncertain use. The inventory retains the mixed block without claiming execution through each span.
* Handler records advance by four, preserving the index across calls. Both stroke buttons select the same handler. The earlier upload and NMI explanations continue across region boundaries.

Updated source locations in the [inventory](review.json). Its 744 cross-references cover 524 distinct units across 454 regions. The [audit report](audit.json) records the fresh byte comparison and source hash. The [reading copy](reading-after.asm) reflects the accepted source. Remaining uncertainties concern internal resource partitions, tactics and original terminology.

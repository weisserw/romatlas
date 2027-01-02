# Pass-002 commentary handoff

Readability and [editorial review](editorial-audit.md) complete for the header and four AxROM pages. Kept the entire [round 1 commentary](../analysis/round-1/commentary/progress.md). Reconciled 711 unchanged entries by physical range and dependencies, then reviewed Manual Data regions 712 and 713. All 713 entries and 1,661 unit fragments covering 1,452 named units reviewed. No deferred ranges. [Uncertainties](uncertainties.md) include both isolated bytes, object roles and compressed stream limits.

In [game.asm](source/game.asm), lines 3260 and 4999 describe the two bypassed values. Lines 8190–8212 explain the callback stack. Lines 19192–19228 and 23209–23433 connect the cost table and dirty mask to exclusive pattern uploads. Revised the budget reset, delay and score labels and attribute completion note. The [reading copy](reading-after.asm) adds two lines.

[Verification](verification.json) and [final audit](audit.json) both rebuilt byte-identically. Refreshed reading copy. ROM SHA-256 294f348932f34dabe16c7d7f23e0c1ac251eafb8eaa950f50125ae70385d4c40. Source SHA-256 d1ece3fcdff71b62a646e87e02bcc3c5fdb666e461af5f464f117c6cad909eb0. Frozen map and state match current export and saved state.

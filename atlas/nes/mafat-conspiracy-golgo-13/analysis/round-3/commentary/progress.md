# Commentary progress · pass-002

Current-source review is complete. The [prior commentary](../analysis/round-2/commentary/progress.md) is preserved in full. Both frozen inputs changed. The generated assembly differs at two intervals. The [carry check](../analysis/r2/carry.py) matched all 737 unaffected scaffold records by physical offset, length, kind, ID and phase evidence, checked the backing bytes and relocated source references. The [inventory](review.json) covers all 742 classified entries and four explained unknowns, with 1,239 reviewed units. Every unit name has a source label. No current-source work is deferred. Final editorial acceptance is recorded below.

[Assembly](source/game.asm) now explains MazeNullGate and eight actor sections in bank 7, including the incoming carry at $BE78. All four divergent absolute operands remain literal. Compared the corresponding fixed routines and named the shared threshold fields and range and culling branches. Corrected the strip, scope, course, contact and traffic table selectors, the MMC3 mirror writes, the null stage pointer in slot 3 and both menu controllers. See [uncertainties](uncertainties.md) for usage limits and four residual bytes.

Fresh [verification](verification.json) reproduced all 262,160 bytes with SHA-256 780f055427d9fb57e0a2e12f4eadc60f59ab66c87f3b2a6b0412f42c6fd07059. Refreshed the [reading copy](reading-after.asm). No new toolkit issue. [NES-001](../analysis/toolkit-issues.md) remains a nonblocking suspected input protocol issue.

## Final editorial acceptance

The [audit](audit.json) passed for 746 regions and 1,239 units. Both frozen inputs match pass-002. Checked unit labels, the four literal actor operands, interrupt paths and all four unresolved boundaries against the final redirect. Clarified the $1FA5C table comparison in [uncertainties](uncertainties.md). No assembly change or deferred review. The audit rebuilt all 262,160 bytes identically and refreshed [reading-after.asm](reading-after.asm). Structural classification remains incomplete at $1C8AD, $1E407, $1E5F0 and $1EF5F.

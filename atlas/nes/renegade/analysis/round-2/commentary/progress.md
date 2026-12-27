# Round 2 commentary · pass-002

Current-source readability complete. No deferred ranges. Structural coverage is 131087 of 131088 bytes. [Uncertainties](uncertainties.md) explains the remaining byte and tentative meanings. Final editorial acceptance passed below.

Preserved [round 1](../analysis/round-1/commentary/progress.md) before preparing the changed baseline. Both current and frozen map and state match SHA-256 12e487f20006b80218d076fdadcd0c5d5e34848563203eb0b701b1d8ac366c4e. Compared generated source boundaries and all inherited regions including execution views. The [inventory](review.json) covers every byte in 929 entries and 1084 spans for 601 distinct units. Checked all source locations, unit kinds and direct subroutine targets. [Carry script](../analysis/carry2.py) was a single-use integration aid preceding final heading edits.

[Source](source/game.asm) explains eight new data regions, the projectile carry result, and four code blocks previously grouped with adjacent data or an unknown byte. Used HeadingRight and HeadingLeft consistently across rider, special actor and shot setup. Reused sound reviews across all pages.

Round 2 verification passed before editorial acceptance. Rebuilt ROM SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76. Source SHA-256 42cb41df37457728e09bc1cc164a29efec47776b43e696a71547f797ff2bf10f. [Reading copy](reading-after.asm) refreshed.

## Final editorial acceptance · pass-002

[Audit](audit.json) passed for all 929 entries, 601 named units and 1,084 spans. Confirmed continuous physical coverage, named source locations, direct call coverage and the eight added boundaries. No deferred editorial ranges. Kept separate road and ending states. Replaced 17 numeric combat comparisons with established action symbols and clarified hit memory, moving contacts and the shot update after a hit. The [R2 review](../analysis/redirect/r2/review.md) supports leaving physical 1C32E unknown. Classification remains 131087 of 131088 bytes.

[Fresh verification](verification.json) matched the input byte for byte. Final game.asm SHA-256 1e5b1c7de05a29c1915039e5c564694440811314a6cde24680881f35bc2169f9. [Reading copy](reading-after.asm) refreshed.

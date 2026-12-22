# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 • pass-002 • current-source review complete

Preserved the [prior commentary](../analysis/round-1/commentary/progress.md) before preparing the changed baseline. Carried forward unchanged instruction names by physical bank and start after checking the original decode. Reviewed all newly classified code and data, changed dependencies and older helper gaps. The [inventory](review.json) covers 786 regions, 1,120 unit records and 749 distinct names. All 12,414 instructions and all 131,087 classified bytes reviewed. The remaining unknown byte has a boundary note. No deferred classified ranges.

[Player initialization](source/game.asm#L6988) now skips [five spawn pairs](source/game.asm#L7066). The [sound commands](source/game.asm#L4473), [chain](source/game.asm#L10836) and [side handlers](source/game.asm#L14874) use named word targets. Corrected the banked panel and side velocity calls and the [scene exit read](source/game.asm#L14720). See [remaining meanings and redirect question](uncertainties.md). Local construction scripts are historical records only.

[Fresh verification](verification.json) rebuilt SHA256 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857 byte-identically. [Reading copy](reading-after.asm) refreshed. Final editorial audit pending. Whole-ROM classification incomplete.

## Pass-002 final editorial acceptance

[Editorial review](editorial-audit.md) complete. Corrected tile transfer aliases, panel fields and ending cursors, and explained branch and timing dependencies without moving cited lines. No deferred ranges. [Verification](verification.json), [reading copy](reading-after.asm) and [final audit](audit.json) refreshed successfully. Both builds byte-identical, 786 regions and 1,120 units accepted. File $182CF remains unknown after [redirect](../analysis/redirect/r2-choice/review.md). Structural classification remains incomplete.

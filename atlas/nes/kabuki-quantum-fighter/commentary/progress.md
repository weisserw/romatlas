# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass 002 current-source readability complete

Preserved [pass 001](../analysis/round-1/commentary/) before fresh preparation. Both frozen inputs now match the current pass-002 SHA256 8166855e73763fcfccdd7e3f70daf472962c83457f173f3db101cbc7d111bee8. Compared all 960 physical ranges and views, carrying prior review for stable material and reconciling changed dependencies. All 1,272 unit records and 960 regions are reviewed. No pending source or unknown bytes. Structural coverage comes from pass 002. Final editorial audit remains pending.

The [source](source/game.asm) includes 20,070 instructions. Integrated 47 bytes of static code, 249 bytes of replica and APU template data, and revised the scroll words and their consumer. DispatchScroll adds an eight-bit doubled phase to the first address. TestHeldBitAndChips returns carry while CheckWeaponCost tests affordability before FindProjectileSlot. Distinguished the shared FinishPadMove from four bypassed local returns. Reviewed all newly classified exits, paired threshold and bounce branches, pose, sound and shade entry contracts. See [limits](uncertainties.md). No new redirect question.

A stale bounce target in the refinement batch caused an assembler error. Fixed the target to UpdateBounceX and [verified](verification.json) byte-identically, game.asm SHA256 2c8c2c1c8142f56c31430a414f0bbeda89cde21a6e1f5cbd3b3d37ba7a8ebb5f. Refreshed [reading copy](reading-after.asm) and checked unit bounds, statuses and source references. The local analysis/c2 scripts document this transfer only. Preserve the maintained source. Free disk 23G and scratch 956K at both checks.

## Pass 002 final editorial acceptance

Applied [p002-a](../analysis/redirect/p002-a/log.md) to attack selection, radii and coordinate pairs, dialogue streams, R6 values, pointers and text controls. Distinguished Start cleanup from prompt erasure. Reviewed changed branch effects, CPU aliases, label suffixes, source references and physical bounds. Retained prior credit and [limitations](uncertainties.md). No pending ranges. The extra R6 value has no in-window pointer. The stream scan establishes table bounds without asserting live use of every ID.

[Audit](audit.json) passed for 960 regions and 1,279 units. Fresh [verification](verification.json) matched the linked ROM byte for byte. The [reading copy](reading-after.asm) matches game.asm SHA256 1189346d4e70431e1279ac90a0b0f261f55f0fd3ecdf8ed98f8d93b525c45b8b after removing its wrapper. Free disk 23G, scratch 956K. Classification unchanged.

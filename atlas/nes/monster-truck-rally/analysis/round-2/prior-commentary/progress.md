# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — current-source readability complete
Pass-001c, mapper 3 fixed PRG [0,1,2,3]. Reviewed all 616 scaffold entries, with 305 distinct units including 244 routine groups. All classified source and both unknowns covered. No deferred readability ranges. See [limitations](uncertainties.md). No changes to structural evidence. Final editorial audit pending.

[Source](source/game.asm) groups 997 named control-flow starts independently of provenance splits. Examples include [audio command dispatch](source/game.asm#L2213), [trial placement and rollback](source/game.asm#L4771), [sprite packing](source/game.asm#L5802) and [terrain transforms](source/game.asm#L8204). Added symbolic hardware, RAM, scratch aliases and shared constants. Clipped unit records follow physical inventory boundaries. The working notes and editing scripts are historical inputs for this pass only. Preserve source as authoritative and do not replay scripts over edits.

After correcting a multiplier scratch alias, commentary.py verify returned byte_identical true. Final game.asm SHA-256 598d47f8cf472f4111d0c791e0ecc2e5a424542ea7057f541e6d094828cb586a, ROM e50c59d6e7347fbe7c63ef0b46aa1eba525d35e8545bdb00c66d060d022be703. Refreshed [reading copy](reading-after.asm). Inventory checks span 65,552 bytes. No toolkit issues found.

## Final editorial acceptance — pass-001c
[Editorial review](editorial-audit.md) incorporated the redirect evidence on Sled Pull, Donuts, Draw Bridge, penalty time and scoring. Split palette and tile spans and clarified overlapping course windows. [Audit](audit.json) passed all 616 entries and 757 unit fragments across 325 distinct units, including two reviewed unknowns. Fresh rebuild byte-identical, [reading copy](reading-after.asm) refreshed. No deferred editorial scope. [Two isolated bytes](uncertainties.md) remain structurally ambiguous. No toolkit issues found. Earlier line references correspond to the [preserved source](../analysis/round-1/pre-editorial/game.asm).

# Commentary progress

Prepared verified baseline. All semantic review entries are pending.
Control-flow review in analysis/blocks through transfer setup. Remaining queue, scrolling, trap routines, symbols, data, source application and verification pending.

## Round 1 completed

Reviewed 262,160 bytes across the full pass-001 scaffold. [Assembly](source/game.asm) and [symbols](source/symbols.inc) cover 615 control-flow blocks and all 71 non-code regions. [Inventory](review.json) records 333 distinct units split into 587 physical fragments across 460 regions. No deferred ranges or pending reviews.

Checked actor records, pursuit and movement dispatch, timers, interrupt bank restoration, transfer queues, trap patches, voice templates and screen selection. Corrected displaced voice and track operands, actor-slot comparisons and the reference to the shared title image. See [uncertainties](uncertainties.md) for caller and data limitations.

The [final audit](../analysis/commentary-audit.json) passed inventory and editorial checks and rebuilt the original SHA-256 1f63803fc6d5f90cdd931a0d0f00a7fd12a131d9d73b96eea50dc61a78358472. The [reading copy](reading-after.asm) was refreshed. The frozen map and state still match the workspace.

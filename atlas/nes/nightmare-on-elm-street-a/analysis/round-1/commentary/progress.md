# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001

Reviewed all 687 physical entries across header and four AxROM windows, including 565 code spans, 103 data spans, 17 fill spans and both unresolved pairs. [Inventory](review.json) splits units at physical evidence boundaries. No deferred source ranges. [Assembly](source/game.asm) and [memory definitions](source/memory.inc) cover frame and bank calls, input and movement, collision and spawn streams, HUD and palette updates, PPU transfers, sprite composition and channel sequencing. The handler lists now refer to their targets by name. The RAM writer remains stored data. See PatchRamWriter for its self-modification contract.

[Fresh verification](verification.json) passed byte-identically against SHA256 6b22b9e7d22e0f711690175e3513e86b6e7797751af118720e5e9840bd50d9e0 and [reading copy](reading-after.asm) refreshed. Editorial audit remains pending. Shared temporary fields, precise actor identities, stream subformats and some audio parameter meanings remain approximate. See [uncertainties and correction C1](uncertainties.md). Keep the current source as the carry-forward reference. The analysis Python helpers and text inputs for this pass are historical, specific to this scaffold and unsafe to replay over later commentary.

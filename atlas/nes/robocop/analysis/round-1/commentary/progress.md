# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001

Reviewed all 1,043 inventory entries covering 19,568 instructions in 43,022 code bytes, 219,127 data bytes including header and CHR, and eleven unknown bytes in nine intervals. [Inventory](review.json) links 977 distinct units by physical offset, recording spanning units in each affected entry. No pending current-source ranges. Final editorial acceptance is pending.

[Assembly](source/game.asm) names direct control targets, RAM, register aliases, actor fields, input bits, transfer selectors and banked calls. Inline dispatch tables now reference handlers. See [DispatchInline](source/game.asm#L18995), [QueueScrollSlice](source/game.asm#L15369), [UploadScrollStrip](source/game.asm#L21590), [UpdateLargeActor](source/game.asm#L8360), [CheckSpawnTile](source/game.asm#L24244) and [InitializeActor](source/game.asm#L25726). The bank eleven table previously named SpriteAddresses supplies [meter rows](source/game.asm#L12430) in the scene HUD. [Limitations and redirect checks](uncertainties.md) cover the uncertain roles and access points.

The first integration build lacked two bank constants. Defined both and checked ambiguous masks against their consuming instructions. Subsequent coherent batches and the [fresh handoff verification](verification.json) passed byte-identically against the input. The [reading copy](reading-after.asm) was refreshed. Map and state hashes match the frozen baseline. Local analysis/c1 materials are working notes for this baseline only. Use the reviewed source as the authority for future carry, as replaying the old transform would overwrite later changes.

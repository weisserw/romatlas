# Round 3 commentary · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Disassembly](../analysis/disassembly-3.md) includes exactly two Manual Data exceptions of unknown meaning. Evidence independently supports 262,158 bytes. Both exceptions remain unproved as code or data. Preserved [pass 002](../analysis/round-2/commentary/progress.md) intact before preparing the [new baseline](manifest.json). Reconciled 860 unchanged annotations and the two new records. Removed the unused boundary label and its inventory unit. Added a terrain unit with an uncertain tail.

[Review](review.json) covers 862 regions and 1,815 units. The [listing](source/game.asm) covers 14,630 instructions in 30,064 code bytes and all 232,096 non-code bytes. No pending source review or deferred ranges. [Final editorial review](editorial-audit.md), [audit](audit.json) and [fresh byte-identical verification](verification.json) passed. Source SHA-256 85b9349dec713ccba3f8c69eaf3df537fa324880735559c421a85b4c7734779e. The [refreshed reading copy](reading-after.asm) adds two lines to source line numbers.

* [Old decoder](source/game.asm#L4322) advances the stacked pointer, expands escaped runs and mirrors 64 attributes. [Live output](source/game.asm#L21048) increments first and mirrors 63.
* [Player flags](source/game.asm#L11261) distinguish equality from a negative difference. [Aiming](source/game.asm#L13102) masks the vertical delta, halves both axes and tests separate scratch before storing the steps.
* [Terrain lookup](source/game.asm#L18885) resolves the metatile, doubles its index and selects a style-specific nibble from [class pairs](source/game.asm#L20560). [Room exits](source/game.asm#L19032) use room bit 6 to select the coordinate group before rebuilding the exterior.

[Limitations](uncertainties.md) include the two exceptions, displaced services, vertical aim and terrain extent. No new leads or [toolkit issues](../analysis/toolkit-issues.md). Free 19 GiB and scratch 115 MiB.

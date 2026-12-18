# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass 001 · complete current-source review

The prepared baseline matched the verified checkpoint. Both frozen JSON files still match maps/current.json and analysis/state.json (SHA-256 a8b497ebc830a605ce7d9ffb216b8d6fbfec0ba39d736a34d941cbcb1b120f32).

Reviewed the complete physical inventory, 695 classified regions covering 131,078 bytes and seven unknown regions covering ten bytes. [Source](source/game.asm) covers 15,316 instructions, 731 routine or distinct entry explanations, 1,561 other named control targets, 58 inline handler arrays, twenty pattern lists and 38 compressed transfers. [Inventory](review.json) contains 1,269 unit records including fragments at evidence boundaries. [Reading copy](reading-after.asm) refreshed after the final build. No classified readability ranges deferred.

The player and attack loops use explicit synthetic return words. DispatchInlineWord explains the return-address bias. The room exit scan counts set direction bits, the sound engine separates pulse overrides from regular channels, and the scrolling renderer builds packed contact values as it writes tiles. RAM names cover all direct operands, with shared bytes given local aliases where different uses have been established. The branch review distinguishes decisions such as clipping, turn intervals, movement direction, hidden items and door selection. Constants retain literal values where a more specific purpose is unclear.

[Uncertainties and redirect questions](uncertainties.md) preserve seven ambiguous intervals and the limits of the game interpretations. No incoming or newly issued lead IDs. Source review did not change structure or phase-1 labels. The local analysis/editor files describe this specific baseline and must not be applied over later source edits.

[Fresh verification](verification.json) passed byte-identically against b0111c5cdecde685c3589b43564f01eb378eda934648079a37a703195bec2ca5. Source SHA-256 20ea68fd246d36879b215ba6994c260dfacad03f64b4abcef25a1792003b20f3. The final editorial audit remains pending for acceptance.

# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff — pass-001

Reviewed the full 65,552-byte scaffold (337 regions), including 9,636 code bytes, all data, padding, vectors and CHR. No unknown or deferred source ranges. [Inventory](review.json) splits units where provenance changes. [Source](source/game.asm) includes symbolic branch destinations, RAM and hardware aliases, command tables and stage explanations. Local [editor records](../analysis/round1/editor/) retain the annotation inputs. Leave the frozen baseline and prior evidence intact.

Checked the [refreshed reading copy](reading-after.asm) across these paths and corrected overloaded scratch names, the probe bounds, cursor stores and command range tests.

- [Trigger](source/game.asm#L1376) ranks candidates and [copies position bytes](source/game.asm#L1487) relative to the alternate DMA page. [Sensor sampling](source/game.asm#L2938) and [confirmation](source/game.asm#L1548) explain how the hidden frame filters persistent light.
- [Slanted orbit](source/game.asm#L1946) uses signed samples, [scaling](source/game.asm#L2108) and [division](source/game.asm#L5587). [Hit percentage](source/game.asm#L5967) uses the same divider after adjusting numerator and denominator.
- [Descriptor processing](source/game.asm#L2946) feeds [paired tile strips](source/game.asm#L3065), [run decoding](source/game.asm#L3207) and [attribute packing](source/game.asm#L3310). [NMI](source/game.asm#L2575) consumes the address, count and direction.
- [Scene commands](source/game.asm#L5280), [waves](source/game.asm#L3635) and [object commands](source/game.asm#L3895) use distinct cursors. [Sprite building](source/game.asm#L4433) separates position, tile and attribute passes.
- [Voice scheduling](source/game.asm#L6277) leads to [command dispatch](source/game.asm#L6505), [modulation](source/game.asm#L6716), [ownership checks](source/game.asm#L7317) and [sustain](source/game.asm#L7407).

Fresh [verification](verification.json) passed byte-identically for the configured binary and original ROM SHA-256 7d0d3372e7569c703c4a571f3199752e29c1380dcb4c64a80aaab7f594208fa3. Reading copy refreshed. [Uncertainties](uncertainties.md) remain semantic. No open classification lead from commentary. Editorial audit remains pending for final acceptance.

## Final acceptance

[Editorial review](editorial-audit.md) incorporated redirect's two fade programs and the wave selector check. [Audit](audit.json) passed for 337 regions and 460 units, refreshed [reading copy](reading-after.asm) and verified a byte-identical rebuild. No pending source ranges.

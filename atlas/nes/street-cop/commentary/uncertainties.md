# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001 review

- Dispatch, record layout, flag effects and countdowns are predominantly static interpretations. In particular the mat remapping follows the serial shifts and lookup. The emulator lacks a Power Pad device, so real-device progression, simultaneous presses and timing are unverified. See [gameplay](../analysis/gameplay.md) and [scenarios](../analysis/scenarios.json) for patched transitions.
- The phase byte shares the meter, the parade shares spawn fields and virtual sound channels share physical ports. Names describe use in each interval. A visible effect's exact identity and individual stage rule motivations often remain uncertain.
- Stage data review used common offsets across the six low pages and the fixed consumers for strips, block pointers, masks, cues and ranges. Long mixed streams and individual image identities remain partly unresolved. The four high-bit pairs between player-effect branches have no established reader. CHR counts describe physical planar cells only.
- DisableSlotSequence loses its original Y through DisableTask. RetryTargetLane could repeat indefinitely for a fixed row. Both are static paths with unclear callers. Do not infer useful iteration counts. Reset templates in earlier pages share the high-window alias but mapper reset may change the next fetch. The IRQ word on the fixed page aliases metadata and supplies no additional code contract. See [D1 investigation](../analysis/investigation.md#d1-decision-record).
- The routine at InitializeRhythm uses scaled division and packed corrections. The exact musical notation and intended tuning remain open. The four-byte writer executes from stack RAM after copying. No hardware compatibility claim is implied.

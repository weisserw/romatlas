# Round 4 commentary on pass-004

Preserved the [round 3 tree](../analysis/round-3/commentary/) before preparing the changed baseline. The [migration](../analysis/pass4/commentary.py) matched the two generated listings outside the split sample bank and checked the unchanged code views and physical ranges. The [editorial check](../analysis/pass4/editorial.py) covered every unit label, region reference and binary include. All 262,160 bytes have review credit across 517 regions and 390 distinct units in 644 fragments. No deferred ranges.

The [listing](source/game.asm) relates nine PRG spans to CHR, including five partial tile starts. It distinguishes PickupSampleData, DeploySampleData, HitSampleData and SampleBankZeroTail. The three callers pass byte offsets to PlaySample. The directory words partition storage before hardware rounding produces the predicted one-byte and 17-byte overlaps. [Remaining uncertainties](uncertainties.md) include playback extent, the zero suffix and how the duplicated patterns were used. No new structural question.

The [audit](audit.json) and [fresh verification](verification.json) passed byte-identically with SHA-256 1f63803fc6d5f90cdd931a0d0f00a7fd12a131d9d73b96eea50dc61a78358472. Checked the [refreshed reading copy](reading-after.asm) for the tile indices, sample split and player routine. Both frozen inputs match the current map and state.

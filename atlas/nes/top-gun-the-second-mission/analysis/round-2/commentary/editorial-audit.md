# Final editorial review of pass-002

The current map and state match the frozen files byte for byte. Retained the earlier reviewed regions and units, including the coordinator's checks of demo playback, palette and queue handling, and the raster delay. The [review inventory](review.json) now resolves all 3,764 locations relative to source/, as the audit requires. No boundaries or classification changed.

Checked numeric names across the expanded source and include. Mmc3 identifies the mapper, PrgSelector00 through PrgSelector13 name physical PRG bank selectors and PatternBank00 through PatternBank15 identify CHR banks. No address suffixes found. Checked longer stretches between comments for missing stages. The successive damage masks at reading-after.asm 36103 cover eight parts in priority order. TryOverlayCell returns carry for a supplied cell, ending the search. DrawSceneIrq at 37301 stages the next interval from the bias and writes four single CHR pages before changing the handler and double pages.

Clarified BankUntilExhausted at source/game.asm 11275 (reading-after.asm 12267). Debiting the low byte precedes the high-byte test. A borrow out of the high part leaves the low byte wrapped and skips rotation. Success restores the direction bit, signs the step and wraps the quadrant. Line positions are unchanged.

[Uncertainties](uncertainties.md) now allow revised reasoning from existing evidence. The five isolated bytes in [r2a](../analysis/redirect/r2a/review.md) remain unresolved. Neither the delay caller nor uninterrupted playback to the demo tail is established. No deferred editorial ranges.

[Final toolkit audit](audit.json) passed for all 1,710 regions and 2,054 units. The rebuilt ROM matched the input byte for byte. Confirmed the updated explanation in the refreshed reading copy.

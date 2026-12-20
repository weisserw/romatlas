# Pass-002 editorial acceptance

Reviewed the [current inventory](review.json) against [source](source/game.asm) after the [second redirect](../analysis/redirect/r2/handoff.md). Reused sound reviews, including the six generic zero spans with boundary notes. Recomputed physical positions and compared source locations and CPU views without changing line numbers. All 40,623 code bytes have reviewed units. Scans for address suffixes and direct numeric memory operands found no remaining cases requiring names.

- Traced room flag masking through restart, map edits, HUD and exit paths. Reused RoomIndexMask in ten places, leaving independent row and column arithmetic alone. GrantPickup and the consumers now distinguish the two inventory bits. CheckExitFlags at line 23188 explains marker comparisons and the conditional progress shift after inventory consumption.
- Compared TickTool, TickThrownEffect and VerticalBlank. ThrowInFlight names the equipment code. ThrowImpactTick names the equal-valued phase threshold used for charge consumption, reach and display changes. Checked tool misses against the fallthrough to body contact.
- Checked longer routines at their entry labels as some inventory units begin inside a routine. Clarified the single placement attempt in ScanTileEffects, packed and table durations in DecodeDuration and the style override and sprite counts in DrawStatusIcon. Retained the shared two-table explanation in UploadAttributeColumn and the bank restore contract at CallBank.
- Retained [uncertainties](uncertainties.md) for detached code, possible guard spacing, dispatch reachability, banked plane reads and inferred object identities. No new classification leads or deferred editorial work.

[Final audit](audit.json) passed for 1,274 regions and 1,784 units. The [fresh rebuild](verification.json) matched all 196,624 bytes and the [reading copy](reading-after.asm) was refreshed.

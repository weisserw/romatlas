# Round 2 commentary, pass-002

Both frozen inputs changed. Preserved the complete [prior round](../analysis/round-1/commentary/progress.md) before preparation. Compared the two generated listings and inventory by physical extent, kind and CPU view. The [carry script](../analysis/c2/carry.py) uses this specific pair of baselines. The seven DAC labels agree with prior source. Rechecked directory pairs and the four newly classified boundaries against [pass 002](../analysis/investigation.md). New map and state match their fresh frozen copies.

Reviewed 938 entries covering 262,160 bytes, including 1,439 named units across 1,818 inventory slices. Coverage and first-definition checks passed. All 41,117 code bytes (18,608 instructions) and 221,033 other classified bytes are covered. No classified readability work deferred. Eight explained unknown spans total ten bytes. Final editorial audit remains pending.

In source/game.asm see HiddenScreenPadding at 460, AlternateScoreExit at 1023, AlternateShotCleanup at 16375 and ScrollPrefixFragment at 24726. Reconciled heart bookkeeping, prices, quantities and direction controls at BuyShopItem 4196, PollItemMenu 21061 and PollOpponentMenu 21143. Corrected the palette scan bounds at 20308 and sample mapping at 23036. See [limitations](uncertainties.md).

Fresh [verification](verification.json) rebuilt byte-identically with SHA-256 142b0b88b72697fc6c78f30211b21b53d9f33e96597273bf39818f0fb253f5c1. Refreshed reading-after.asm. No toolkit issues found. See [report](../analysis/toolkit-issues.md).

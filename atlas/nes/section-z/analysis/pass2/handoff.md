# Pass 002 · incomplete · ready for commentary

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

[Map](../../maps/pass-002.json) · [source](../../generated/pass-002/game.asm) · [verified rebuild](../pass-002-verification.json) · [counts](stats.md) · [investigation](../investigation.md#pass-002) · [routes](../scenarios.json) · [leads](../leads.json) · [toolkit report](../toolkit-issues.md)

Only $19F09 (12:$9EF9) and $1C018 (14:$C008) remain ambiguous. 26,959 code and 104,127 non-code. 6,600 observed bytes including artificial windows. Preserve the earlier commentary and refresh for all current regions. New labels StackFragment (no reliable return contract), DiskTimerSetupFragment (ends before overwritten LDY) and EmptyBootStream (current negative head only). DiskFont ends inclusively at CPU $E148. See [decode](update.txt) and [new special selection tests](fire.txt). No new toolkit issues. NES-01 worked around. No blockers.

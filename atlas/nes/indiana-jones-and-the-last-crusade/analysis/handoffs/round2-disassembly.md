# Pass-002 incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

[Evidence and residuals](../investigation.md#pass-002), [verification](../pass-002-verification.json), [map](../../maps/pass-002.json), [no toolkit issues found](../toolkit-issues.md). All three leads verified. Commentary unchanged from pass-001. Update E1C0 hook and installer references, EEA8 motion pair and EE70 record, 3FC49 timing train. Keep JMP target $FC52 as SplitDelayRange+25 inside the static decoding. Former 60-byte Observed region id 2162 now begins at $FC60 and spans 46 bytes. Earlier observed alternate instructions remain in play2 and play3 traces. Reuse prior residual review unless new evidence changes it.

# Round 2 disassembly → commentary

[Pass-002](../../maps/pass-002.json) validated and rebuilt byte-identically. [Verification](../pass-002-verification.json), [counts](../d2/counts.md), [rationale](../investigation.md), [leads](../leads.json). Incomplete despite rounding.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Review the full [current listing](../../generated/pass-002/game.asm), carrying forward prior commentary. C1-NMI verified, +21 Static Code bytes across NmiShadowW1 through W7 at $FFE9. Explain that the latch selects W0 and only its JMP ($050A) is the NMI continuation. Avoid implying a live $FFFF destination. [Decode](../d2/check.txt). C1-RTS blocked, file $020066 W4:$8056. Preserve uncertainty unless independent evidence appears. [Review](../redirect/r1-switch/review.md). Gameplay evidence unchanged. [NES-001](../toolkit-issues.md) nonblocking. Editorial acceptance pending.

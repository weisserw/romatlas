# Pass 002 commentary

Preserved [pass 001](../analysis/round-1/commentary/progress.md) before preparing the changed map and state. Baseline source comparison found only two splits in fixed PRG [0,1,2,3]. Reused unaffected reviews by physical interval and checked all 194 boundaries, all 592 unit labels and summaries, contiguous physical coverage and numeric address operands. Reviewed 436 code, 150 data, two text and four image units over 65,552 bytes. No deferred ranges.

R1-C1 and R1-C2 are now explicit byte pairs at file [2F4E,2F50) and [3866,3868). Updated the ruling and statistic paths, shared sprite and recovery bytes, event positions, percussion fallback and noise branch. See [uncertainties](uncertainties.md).

[Fresh verification](verification.json) byte-identical, ROM SHA-256 49ee253ff8092cd1e0924806a6e06c98f44457d462b7ff3ed1c3d9baa9751d07. Refreshed [reading copy](reading-after.asm). No structural changes. Editorial audit pending.

## Final acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed after correcting relative source paths. The audit refreshed the reading copy and rebuilt the original bytes.

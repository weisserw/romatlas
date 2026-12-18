# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* Physical [0x1C035,0x1C036), PRG bank 14, CPU $C025. See [TrapIrq and VBlank](source/game.asm#L8657) and [the gap](source/game.asm#L8692). The balanced NMI exit consumes its interrupt frame at $C024. A second return would need an independent interrupt context. IRQ points at the loop and the routine beginning at $C026 has ordinary subroutine callers. An unused return stub and an isolated data byte remain plausible. The [frame mixer](source/game.asm#L16957) and [ranking seed](source/game.asm#L7495) do read code as data, but their indexed ranges exclude this byte. Redirect can test whether other computed addresses or an independent vector or interrupt contract cover this exact singleton. Do not infer an entry from a forced PC alone.
* File-backed graphics and data retain their physical identities. The terrain and slope grids, display and audio record families are identified by their consumers. No claim of exhaustive per-tile use, artistic intent, complete sound vocabulary or a decoded ten-byte trailer follows. Uniform runs and six-byte tails have boundary notes only. See [prior evidence](../analysis/investigation.md).
* Some interface and shot terms, especially stance, bias, lie depth and spin, describe the best static interpretation of input ranges and calculations. Exact real-world units remain unsettled. Scratch names denote storage reused by unrelated helpers. The mixed-byte generator is deterministic. Ordinary gameplay was not demonstrated for all dispatch entries or alternative helpers.

The [round 1 rejection review](../analysis/redirect/r1-c025/review.md) completed the proposed interrupt, indirect-read and alias checks. Neither an independent RTI entry nor a bounded data role is established. Both hypotheses remain blocked pending new evidence.

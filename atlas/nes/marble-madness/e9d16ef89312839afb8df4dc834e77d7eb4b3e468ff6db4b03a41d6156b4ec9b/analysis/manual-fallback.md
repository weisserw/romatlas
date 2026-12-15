# Final classification decision for Marble Madness

Pass-005 covers all 131,088 physical bytes. The evidence supports 26,283 bytes of code and 104,804 bytes of noncode, including the header. One additional byte is mapped as generic Data by explicit user authorization. This distinction applies to the [final map](../maps/current.json) and supersedes the incomplete pass-004 handoff.

| File interval, inclusive | Length | CPU view | Map entry |
| --- | --- | --- | --- |
| $03A51–$03A51 (14929) | 1 byte | Mapper 7 page 0, $BA41, physical 8 KiB bank 1, slots [0,1,2,3] | 310 · Data · Manual · confidence 0 |

The user authorized a batch-only fallback for the listed complement if at most ten physical bytes remained. Before annotation, the saved state and export matched pass-004 and the sole gap was this byte. The other 309 regions retain their original evidence and boundaries.

The two nearby fixed effects jump to QueueObjectFrame, which returns to its caller. The next handler begins at $BA42. Type $15 has a null vector. The [prior review](redirect/r4-queue/review.md) found no independent entry, matching stub pattern or specific reader to resolve whether $60 was a return instruction or a constant. Its meaning remains unknown. The manual decision asserts neither an observed use nor a static proof of data. Rebuilding checks byte fidelity only.

See the [phase record](progress.md), [source uncertainties](../commentary/uncertainties.md) and [final editorial review](../commentary/editorial-audit.md).

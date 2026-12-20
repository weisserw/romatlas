# Pass-004 uncertainties

[Frame comparison](../analysis/redirect/r2-frames/review.md) supports TurningActorIdleReturn at file 0x1A0DB. Its selector remains unknown, as do those of the four earlier static stubs. [Prior format limitations](../analysis/round-1/commentary/uncertainties.md) still apply to packed area, sound and animation fields. Indexed bases alone cannot fix table boundaries.

* Bank 11 file 0x173E2, [cancellation](source/game.asm#L10914). A new entry with a local save could justify a pull. The wrapper’s own saved state lies below its return address.
* Bank 13 file 0x1A922, [phase exit](source/game.asm#L14024). A nested phase returns into the attack handler. StartHighArc also receives a nested call, but its extra return bypasses retirement. Here the preceding jump already reaches an equivalent return. See the [corrected comparison](../analysis/redirect/r3-exits/review.md). Look for an independently selected return under a matching phase call or evidence of a data read.

Both bytes carry user-authorized Manual Data annotations with confidence zero. Their structural roles remain unknown. See [the existing reference checks](../analysis/redirect/r1-contracts/audit.log) before pursuing either question.

# Pass 002 uncertainties

[R1-zero](../analysis/redirect/r01-sound/review.md#r1-zero--blocked-one-byte) remains the only structural question. [BetweenEvents](source/game.asm#L8992), file $3C7E in fixed bank 1, CPU $BC6E, lies outside the walked streams and has no established entry. A separator convention, reference or supported trap path would warrant review. The [fifth jump](source/game.asm#L8359) now has independent structural support, but its use and any execution in RAM remain unproven.

The [directory walk](../analysis/redirect/r01-sound/results.txt) supports the combined stream extent. Individual playback paths and some modulation effects remain uncertain, including the nonzero triangle return with biased X. The earlier [semantic questions](../analysis/round-1/commentary/uncertainties.md) about the sequence comparison, TIME text, interrupt hook, timeout stack, spare tables, sample continuation and tile usage remain open.

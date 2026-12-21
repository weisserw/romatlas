# Pass 003 uncertainties

[BetweenEvents](source/game.asm#L8992) at file $3C7E in fixed PRG 1, CPU $BC6E, is generic Manual Data by user instruction. [Prior review](../analysis/redirect/r02-parser/review.md) found no established use or entry. Neither the parser loop nor the stream walk distinguishes data from BRK. The [fifth jump](source/game.asm#L8359) has independent structural support, but its use and any execution in RAM remain unproven.

The [directory walk](../analysis/redirect/r01-sound/results.txt) supports the combined stream extent. Individual playback paths and some modulation effects remain uncertain, including the nonzero triangle return with biased X. The earlier [semantic questions](../analysis/round-1/commentary/uncertainties.md) about the sequence comparison, TIME text, interrupt hook, timeout stack, spare tables, sample continuation and tile usage remain open.

# Commentary uncertainties

## C2-MASK resolved structurally

[ReturnBeforeMasks](source/game.asm#L23653) at [0x1F9E5,0x1F9E6) is a static RTS in fixed PRG 15 at $F9D5 with [null,null,14,15]. [Pass-003](../analysis/r3/review.md) found other directly called second returns and variable alignment at table boundaries. A spacer remains possible. ShowRegisters consumes saved stack bytes at the first return and the mask consumers start at the next byte after the second return. Neither establishes a caller. No open structural lead remains from the [earlier question](../analysis/round-2/commentary/uncertainties.md).

## Other limits

[Prior questions](../analysis/round-1/commentary/uncertainties.md) resolved structurally. [Analysis](../analysis/redirect/r1a/findings.md) bounds the small constants before YieldTenTicks but finds no reader. The displaced sound tail has no established current consumer. The extra returns and forced effect slot lack confirmed callers. Exhaustion may leave stale inventory state. No natural execution inferred. Patched [scenarios](../analysis/scenarios.json) support both closing messages and completion, with room initialization skipped in the damaged encounter test. Demo credits have an independent path.
Pair 4 and 6 graphics details use the pose and displacement reader as a model. The exact internal resource divisions, mixed binary records in pair eight and trailing mask pool remain uncertain after comparison with the indexed references and patterns recorded in [R1](../analysis/investigation.md). CHR labels identify storage units, not individual art subjects.
Combat terms such as fatigue and guard describe the timing curves, delayed recovery and paired pose comparisons. Some player modes, story bits and item effects have recognizable mechanics but no confirmed in-game names. Shared RAM names describe representative use, especially for argument words, screen scratch, motion and interaction temporaries. A CPU name on a fixed-bank call into a lower window assumes the pair selected by that path.

# Commentary uncertainties

Redirect questions for [pass 001](../analysis/investigation.md), using physical offsets.

* $38010 in pair 28/29 precedes the first actor vector. Does a caller enter at CPU $8000 or is the byte reserved as in each earlier pair? Compare low-slot reads, dispatch alignment and reset behavior before treating EA as executable.
* $3E5E4 in bank 31 lies between a jump to $E654 and the next fade path. Check for pointers to $E5D4, a shared return or a skipped epilogue like those in adjacent routines. A 60 byte alone fits both return and residual data.

Source references after the first round are [the actor bank lead](source/game.asm#L8208) and [the fade boundary](source/game.asm#L18159). The first is outside the seven three-byte interface entries. For the second, compare the two unconditional fade-in exits with DarkenPalette's complementary routing to the same commit path. The nearby return after a call in RestartPaletteRequest gives an example of a used return, structurally distinct from this isolated byte.

Several names describe mechanics only. Exact identities of some enemies, sounds and poses remain uncertain. The signed word pairs after the shot scan have no established reader. Remaining area-record fields beyond the tile checks and the precise layout of individual song streams are only partially understood. The sprite, text and map engines reuse RAM in mutually exclusive paths. Static-only handler names describe the implemented behavior without claiming that a natural playthrough reaches them.

## After redirect

[Terminal checks](../analysis/redirect/r1-boundaries/review.md) addressed both questions. The actor bank has no matching directory origin like the earlier FF leads. Both fade-in exits bypass the isolated 60, and analogous reachable returns have independent incoming branches. No supported role distinguishes the remaining alternatives at either position.

The flight tests supplied fuel artificially. Up with A and a second press during ascent both entered flight and consumed fuel. Down with A cancelled it. The [scroll restriction list](source/game.asm#L7033) contains twenty bytes. An index of twenty would read the next instruction's opcode. The review does not establish a natural read at that index.

## Pass-002

The [authorized exception](../analysis/manual-fallback.md) assigns both bytes to Manual Data with confidence zero. Their meanings and possible execution remain unresolved.

# Pass-003 editorial acceptance

Accepted the [current source](source/game.asm) and [review](review.json) after the [redirect checks](../analysis/redirect/r3a/findings.md). Prior reviews carry forward for unchanged material. All 1,253 regions across 393,232 bytes and 1,665 unit records are reviewed. All 900 distinct unit names resolve to labels. No ranges deferred.

The symbol check included descriptive suffixes. Remaining numeric qualifications denote values, dimensions, slots or comparison conditions. All 5,267 direct branches, calls and jumps name defined labels. The two indirect contracts and the static return before the visibility masks retain the limits in the redirect findings.

- The [message interpreter](source/game.asm#L16578) advances the row on hash. Tilde instead reads a resource index and restarts at Y zero. Moved the explanation to that test and distinguished [cursor reset and choice](source/game.asm#L16689), where the selection path bypasses the normal carry clear. Corrected the corresponding unit names and summaries without moving any source lines or physical boundaries.
- Named script controls and [lookahead stops](source/game.asm#L16836) separately from [display queue commands](source/game.asm#L1428). Distinguished continuing the queue from yielding after a transfer. The [writer](source/game.asm#L2690) and reader now share the ring size. Punctuation pause labels count the calls made by fallthrough.
- Distinguished [rotated button bits](source/game.asm#L22531) from [software press latches](source/game.asm#L16885) in the [constants](source/symbols.inc). Literal counts, coordinates and unnamed resource indices can still appear numerically.

The toolkit audit passed, [verification](verification.json) reproduced SHA-256 281eacacd2ccf00498047b66a27abb3b74704d54070fe93faf82191fdb023d4c byte for byte and the [reading copy](reading-after.asm) was refreshed. [Uncertainties](uncertainties.md) remain about callers, resource divisions, game meanings and natural progression. Static acceptance does not establish execution.

# Final editorial acceptance • pass-003

The [inventory check](../analysis/checkcarry3.py) confirmed that 837 reviewed units span all 65,552 physical bytes once across 334 regions. Every unit has an opening comment and a source reference that resolves to its own label. All 8,216 instructions use symbolic memory and control targets. The [audit](audit.json) found no address-derived symbol definitions. After the edits, 753 unit names, spans and summaries still match round 2 exactly.

## Findings and edits

- Six callers now use the existing [award inputs](source/game.asm#L1778) consistently. Small awards supply one packed decimal pair. Larger awards also supply the middle pair. The shared addition loop still uses indexed scratch because the threshold helper enters it at a different index. No unreferenced aliases remain.
- The [redirect check](../analysis/redirect/r3-reset/handoff.md#reset-and-alternative-selector-paths) establishes the reset on both release paths. [Pulse initialization](source/game.asm#L13663) clears loop state before checking ownership. A [decrement before testing](source/game.asm#L12738) allows at most 255 sustain ticks after attack. Even the shortest [counted repeat](source/game.asm#L13981) needs [2,564 ticks](../analysis/redirect/r2-audio/result.log) to fall through. The selector walk leaves program 4 unconfirmed.
- Reviewed [effect boundaries](source/game.asm#L14399), the DMC bypass and [shared music phrases](source/game.asm#L14484). Clarified the packed note duration and preserved the distinction between descriptor and song boundaries. Checked the [other changed tables](../analysis/investigation.md#pass-003), the twin turn offsets and the opcode read against their consumers. No boundary change was warranted.
- [Remaining questions](uncertainties.md) include isolated callers, sprite ownership and trailer meanings. The [trailer checks](../analysis/redirect/r3-reset/handoff.md#rejection-review-and-other-avenues) exclude the tested sums only. No ranges await review.

The toolkit audit passed. The [fresh verification](verification.json) matched the input byte for byte and the [reading copy](reading-after.asm) includes the final source. This acceptance covers commentary on the fixed CNROM mapping. Runtime reachability and phase-1 evidence remain separate.

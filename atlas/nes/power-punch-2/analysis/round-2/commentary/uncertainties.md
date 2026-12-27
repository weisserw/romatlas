# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

* [Workout return to menu](source/game.asm#L593), physical $006B4–006B6, bank 0 at $A6A4. The operand resembles [InvokeSequence](source/game.asm#L6875) and [CallThroughScratch](source/game.asm#L12420). Those have specific callers leaving a return address and writing both pointer halves. Compare the workout's live scratch values, exact gap and possible indirect callers with that convention before deciding whether a standalone trampoline is supported.
* [Reset separator](source/game.asm#L9211), physical $1E0AD, resident $E09D. The reset path masks interrupts and jumps back to the title. The next helper starts one byte later. Check handler installation and analogous exits against an empty RTI interpretation. No specific interrupt role is established here.
* Actor callbacks share counters with different meanings across records. Their labels describe tests, with opponent numbers from the resident directory. Some extra data in actor and panel banks mixes streams, pointers and artwork with uncertain subdivisions. Brief palettes have seventeen bytes before the next code region, although the generic shading loop reads 32. The visible effect of those additional values remains unclear.

See also [structural evidence and prior checks](../analysis/investigation.md).

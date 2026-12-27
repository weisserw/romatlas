# Pass 002 uncertainties

[JumpViaWorkPointer](source/game.asm#L597) in bank 0 at $A6A4 has the same stack contract as [InvokeSequence](source/game.asm#L6878) and [CallThroughScratch](source/game.asm#L12424). Its role is supported by the independent workout and menu boundaries and those two precedents. Caller and target remain unidentified.

[The reset gap](source/game.asm#L9214) at physical $1E0AD, resident bank 15 $E09D, is the only unknown. The [interrupt review](../analysis/redirect/r2/review.md) found neither an installer for a compatible IRQ frame nor a repeated layout rule supporting a spacer. Revisit if either appears.

* Actor callbacks share counters with different meanings across records. Their labels describe tests, with opponent numbers from the resident directory. Some extra data in actor and panel banks mixes streams, pointers and artwork with uncertain subdivisions. Brief palettes have seventeen bytes before the next code region, although the generic shading loop reads 32. The visible effect of those additional values remains unclear.

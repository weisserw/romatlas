# Pass 003 uncertainties

The [pass-002 comparisons](../analysis/pass-002-notes.md) establish the four reset loads and four directional returns as static code. No fetch of those copies follows from that result. The mapper reset selects the fixed pair before the next fetch. The slide jumps skip the redundant returns.

The user exception places five bytes in two generic Manual Data regions in [game.asm](source/game.asm). Their roles remain unresolved. The adjoining code uses effective PRG banks [12,13,14,15]. Neither region has an execution view. Physical offsets include the header.

* $1D05D, line 13358. The commit and no-action returns already cover the input paths. A third return and a one-byte spacer fit equally well. The repeated slide jump layout does not extend here.
* $1EE15–18, line 17759. The two groups of menu entries end at ExitList. No entry selects these four bytes. Four empty returns and unused storage both fit. Existing menu groups lack a matching run of four stubs.

The [target ledger](../analysis/redirect/r1-bridge/results.txt) and [stack, alias and handler checks](../analysis/redirect/r2-stack/review.md) have already tested ordinary direct and dispatch targets and nearby layout patterns. Reopen for a separate selector or other entry producer, a matching independently bounded layout, or evidence of a noncode convention that distinguishes these runs.

The setup and turn logic support the names unitHealth, unitMovement and unitStepsLeft. The separate resource, rating, strength, target and strategy fields describe how the code uses those bytes. Exact game terminology and meanings of individual type or event numbers remain uncertain. Temporary fields are shared among modes. The listing uses aliases where that distinction affects interpretation. APU reads and the buffered PPU port are described as bus operations, without assuming register readback.

Indexed reads, directory offsets, record stride, byte patterns and surrounding exits support the data descriptions. Map and metatile groups can share a page. Individual grid dimensions, all sprite assignments, names of sound selections and the artwork in every pattern page have not been inferred. See the [pass evidence](../analysis/pass-001-notes.md) for the earlier bounded data inspection.

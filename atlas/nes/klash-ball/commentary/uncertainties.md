# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 findings

* [Goal effects](source/game.asm#L1704), [player actions](source/game.asm#L4235) and [pair contacts](source/game.asm#L7266) support mechanical descriptions of timed effects, carrier state, energy and forced movement. The names describe their use in arithmetic and collision decisions. The intended names of the moves and the exact meaning of each team parameter remain uncertain.
* Selector thirty in [ChoosePatternSource](source/game.asm#L26387) would stream from CPU $AF00 under selection zero, including part of a routine. No ordinary caller of that selector was established. Treat this as a conditional copy, with no inference that the instructions are solely artwork.
* [Sound dispatch](source/game.asm#L14063), [field animation](source/game.asm#L9017) and the preview, ranking and credit data have directories and embedded payloads. Examined indexed references, transfer consumers, repeated strides, string terminators and adjacent records with [the structural review](../analysis/r1/data-review.txt). Outer ranges can combine several internal formats. Unreferenced tile boundaries, the binary identifier trailer and coverage of every sound command remain uncertain.
* Zero-page aliases describe local uses. Retracing an overlapping buffer requires the active routine and mapping. The screen and fade buffers also serve as temporary arrays in menus. A symbol alone does not establish type or lifetime.

## Final checks on pass-001

The [redirect review](../analysis/redirect/r1-closure/review.md) found three counted sound loops whose eventual fallthrough could read a following header. Uninterrupted playback remains unproven. The [credit frame](../analysis/redirect/r1-closure/credits.png) follows an artificial victory shortcut. It confirms rotating credits without establishing a full season or complete roll. The [linear PPU read path](source/game.asm#L27828) leaves the next command pointer low byte zero. Its intended use and natural reachability remain uncertain.

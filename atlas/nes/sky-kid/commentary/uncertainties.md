# Commentary uncertainties · pass-002

The [round 1 questions](../analysis/round-1/commentary/uncertainties.md) have [structural answers](../analysis/progress.md) supported by the [fragment review](../analysis/redirect/r1-fragments/review.md). Physical ranges below use inclusive hexadecimal offsets.

* 3FF9–3FFE and 400C–400D. The [reset stub](source/game.asm#L6007) works with the [mirrored vector](source/game.asm#L6037) under the stated mode 2 contract. No sampled code produced that entry state.
* 745F–7467. The [eight-slot tail](source/game.asm#L14244) fits the preset staging loop. The missing selector and load remain conjectural. No board history inferred.
* 7FD8–7FDF. The [PPU write](source/game.asm#L15841) matches a low byte of zero after a probable first store. Its full address, purpose and caller are unclear.
* 8004–8009. The [trailer](source/game.asm#L15867) has no confirmed consumer. The apparent word reference spans two arrays and the header check fails.

The [controller samples](../analysis/scenarios.json) establish A for firing, B for release with a seeded load, and Start for pause and resume. Natural pickup and victory remain untested. Actor names describe motion and collision. Exact artwork identities, sound titles, all CHR page uses and natural reachability of all variants remain uncertain. Directory selectors describe starts, not all possible paths. Scene, report and effect scratch names refer to local uses of shared memory.

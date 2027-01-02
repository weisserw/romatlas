# Pass-002 redirect, R1-sound

[Prior test](../r01-fixed/results.txt) and [decision](../r01-fixed/review.md) exclude direct transfers, indexed operands and the local branch-over-play idiom at bank 15 $F879. Reuse that review. Check two separate data alternatives before retaining the rejection.

* Entry origins $F84A, $F856, $F862, $F87A suggest a 12-byte grid across the extra $60. Check whether analogous entries continue this placement with independently recognizable spacer bytes. Stop if the apparent grid merely reflects the two symmetric copies and breaks downstream.
* Contiguous pointer scans cannot exclude a split-plane song pointer plus pattern offset consuming this byte. Inspect channels and list commands, checking resolved note extents and the instrument calculation against the gap. Require a well-formed consumer and supported domain before proposing Data. Stop at bounded loops, invalid streams or closed extents. Do not infer code from absence of a read.

No emulator changes. Review progression and any other promising current source questions before handoff.

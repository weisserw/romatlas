# Round 2 commentary • pass-002

Completed the [source](source/game.asm) and [review](review.json) for all 393,232 bytes, including the header, sixteen PRG banks and 32 physical CHR slices. All 1,109 regions and 1,065 distinct units are reviewed. No current-source range is deferred. The final editorial review below supersedes this handoff.

Both the map and state changed from 3f9f44f0 to c99dc7ab. Preserved the complete [earlier commentary](../analysis/round-1/commentary/) before preparing a verified baseline. The [transfer script](../analysis/carry2.py) checks physical spans and prior source identity. The old and new generators differ only in the two added instructions and the fixed sprite label. Rechecked all five changed records, dependencies and local symbols. Confirmed contiguous unit coverage, unit headings and labels, code bank views, source locations, summaries and absence of raw numeric memory operands across the listing.

The 19,850 instructions now include RejoinContactDamage and JumpThroughIrqVector. Corrected the projectile removal order, distinguished PlayerEdges from indexed SpawnKey, named the player edge masks and left offsets, and clarified the paired contact exits and service stack. Documented the timer and six sample windows, biased sprite copy, audio vector limit, cross-bank grids, seven additional sprite definitions and cartridge sums. [Remaining interpretation limits](uncertainties.md) concern entry paths, exact use and field meanings. No new structural leads or toolkit issues.

[Fresh verification](verification.json) rebuilt all bytes identically with SHA-256 0c38fe5bf1d049b868f4d746cf804b18852ad8b2724c58603bed85e22418c0d6. Refreshed the [reading copy](reading-after.asm) and checked the source digest. Structural classification is recorded separately in the [investigation](../analysis/investigation.md).

## Final acceptance

The [editorial review](editorial-audit.md) adds SpriteDefinition03And66 and SharedBlankGrid, updates both fixed readers and clarifies sprite attributes. Which poses occur naturally remains open. No ranges are deferred. All 1,109 regions and 1,066 distinct units are reviewed, with 1,651 unit references including repeats across regions.

The [final audit](audit.json) passed. It rebuilt all 393,232 bytes identically with the same ROM SHA-256 as above and refreshed the [reading copy](reading-after.asm). The audited source SHA-256 is 639fe7cad9ec5ce79a6d5de63a494ccec6537f13929a02f22395e8d02b0b928d.

# Final editorial review · pass-001

The map, saved state and both frozen C1 copies have SHA-256 `1d226721f5eb32cbf5df7f228ba559f051b5e0e9dabb859ae647ba78e2786ac7`. The current review retains the 655 physical entries of the original scaffold. Review of unchanged code and data carries forward from C1. [R1 findings](../analysis/redirect/r001-fixed/findings.md) guided the targeted revisions.

## Editorial checks

* Checked symbol definitions in both assembly and include files for address tags and suffixes. The final scan found no address-derived names and no raw numeric memory or control operand among 8,308 instructions. Numbers such as Grid2By4 designate dimensions. Scratch aliases distinguish division, collision and packet state.
* Checked the longer routines with single-sentence summaries and branches with surprising flow. [ResolveSmallContact](source/game.asm#L5396) now explains axis displacements and wrap rejection. CheckTruckRequest explains why the pending bit shortens the travel delay. [DispatchInline](source/game.asm#L1418) documents the saved return address and actual word tables. [QueueCourseRow](source/game.asm#L9623) connects the tile, attribute and terrain streams. Simple helpers retain brief descriptions.
* Corrected the main-table wake, separated the ten airborne offsets, bounded motion selectors, documented the provisional equipment byte and described the two exact data duplicates. [Three transfer records](source/game.asm#L10719) now expose all five fields and preserve the following course bytes. Direction, divisor, step and pose offsets have matching symbols. [Remaining limits](uncertainties.md) separate inference and sampled behavior.
* Updated affected summaries and every shifted source location. Checked all 800 unit records for containment, complete interval coverage and association with the correct label or generic data directive. These represent 349 distinct named review units, including four nested structures. Each code unit keeps its fixed PRG context. No pending inventory or known editorial gaps remain.

The [pre-acceptance source](../analysis/c1/accept/game.asm) preserves historical C1 line references. The active build and [reading copy](reading-after.asm) use the revised source. The final command checks inventory and symbols, rebuilds and compares the image and refreshes the reading copy. See [verification](verification.json).

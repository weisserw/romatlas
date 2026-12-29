# Editorial acceptance for pass-003

Compared the [prior accepted review](../analysis/round-2/commentary/editorial-audit.md) and the [phase handoff](progress.md) against the [current source](source/game.asm). The 1,583 unchanged regions preserve their prior boundaries, views, evidence and unit reviews. The six new Data records replace reviewed gaps at exactly the same offsets and lengths. Checked the notes at each boundary against the surrounding instructions.

The user authorized Manual Data for the eight bytes below. Meaning and structural role remain unresolved. Decimal file offsets include the iNES header.

| Offset | Length | Boundary evidence |
|---:|---:|---|
| 16 | 2 | The known actor entry skips both possible NOPs. Padding remains possible. |
| 1972 | 1 | The actor loop returns before the possible RTS. Dispatch starts after it. |
| 22737 | 1 | The page toggle has its own return before the possible RTS. |
| 33709 | 2 | The preceding wrapper returns independently of either possible RTS. |
| 125604 | 1 | The mapper store and return finish before the possible RTS. |
| 129867 | 1 | The upload tail jump and alternate entry bypass the possible RTS. |

The six possible return bytes could also be literals. See the [rejection review](../analysis/redirect/r2a/report.md) and [remaining uncertainties](uncertainties.md).

A suffix check found two labels ending in 255A. Both refer to comparisons against 255 with a letter distinguishing a second path. The placement loops actually test the next record through an indirect pointer. Named each scan, next-page check and four-byte advance by axis. Distinguished the menu tests for values zero and two, the default flags and the shared write. These ten branch labels leave all source line references intact. The [inventory](review.json) covers 1,589 regions and 2,194 unit fragments. See the [strict audit](audit.json) and [source verification](verification.json).

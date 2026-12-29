# Commentary uncertainties

Pass-002 records four isolated $60 bytes as Manual Data at confidence 0.0 under the user's exception. The [reference, stack and peer checks](../analysis/redirect/r01/review.md) still allow either an isolated RTS or an unrelated literal at each boundary. A positive entry contract or a field in a supported data format would help distinguish them. No new candidate was found.

| File | Physical PRG and CPU alias | Source and boundary |
|---|---|---|
| $0CDEA | 6 at $8DDA | [Exit words](source/game.asm#L8216) end before the three graphic groups. |
| $0D0D6 | 6 at $90C6 | [Summary](source/game.asm#L8568) jumps away before the twelve stage numbers. |
| $1C174 | 14 at $C164 | [Descending clear](source/game.asm#L20605) returns before this byte. |
| $1F891 | 15 at $F881 | [Continue](source/game.asm#L28326) returns before the stage clear dispatcher. |

The two PRG 6 sites use slots [6, 7, 14, 15]. Only the fixed slots matter at the other two boundaries. These aliases locate the bytes without implying execution.
The names follow observable roles. The original names, intended use of isolated helpers, exact identity of many special opponents, graphic contents and individual music IDs remain uncertain. The switchable calls in the fixed banks rely on the surrounding pair switch or the pass-001 entry contract. The source keeps physical banks distinct even for identical CPU addresses. Shared RAM roles vary by action and the same numeric location can be scratch in one mode and a durable field in another. The two reset-only bytes next to the pattern and sound state have no established later use. Generic scene, tile and stream areas retain the supported aggregate format from the prior reference and pattern review without imposing exact internal extents. Static handlers do not imply natural gameplay routes.

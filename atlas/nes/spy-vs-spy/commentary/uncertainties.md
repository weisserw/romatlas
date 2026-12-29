# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* [UnassignedPatterns](source/game.asm#L14655), physical [32728,32778), follows the IRQ return. The earlier reference, byte-pattern and vector review found no clear consumer. Keep the three eight-byte patterns and following zero run as data. No padding or artwork claim.
* [EastBoundary](source/game.asm#L6830) leaves six at column six. No east contact appears in the last column of any layout. This excludes matching east exits during descriptor-based rendering and movement. Other queries can use current facing independently, so the boundary path may still execute.
* [TryPreferredRoute](source/game.asm#L12638) tests A after a miss, allowing a scan beyond the four preferences. Of 197 occupied cells, only level 5 room index 8 lacks a compass bit. All four headings reach index 17 and a false match. The [forced turn](../analysis/redirect/r1-rooms/route.json) exercised this path. Later rotation with heading $5A and natural entry remain unconfirmed.
* [SelectRoomTarget](source/game.asm#L12804) can read four bytes of PlanComputerTurn for feature ten. Level 7 room index 44 has that first feature. A [forced level 5 probe](../analysis/redirect/r1-rooms/ten.json) demonstrated the read. Cursor eleven redirects to routing and can leave axis $BD. The independent FindAnyFeature scan finds a set bit in every occupied cell, reaching thirteen at level 8 index 11. These are data reads from code with no change to physical boundaries. See the [redirect review](../analysis/redirect/r1-rooms/review.md) for exact values and limits.
* [StoreInFirstOpening](source/game.asm#L1552) has no abort on a full cycle. The eight layouts offer 9 to 59 eligible locations against seven initial items. Later conservation is unproved. Tool names describe mechanics. Exact identities of some items and sound effects remain open.
* ApplyBothActionStates has a coherent pair of calls and register restoration, with no demonstrated caller. See the [structural investigation](../analysis/investigation.md). No new structural candidate arose in this review.

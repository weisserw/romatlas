# Commentary uncertainties

[Region 4194](source/game.asm#L62319) covers the six bytes after FrameHook in PRG bank 31. Pass 003 counts them as generic Data under the user's exception. Their meaning remains unknown. [A02](../analysis/redirect/a02/handoff.md) found no selector like the vectors for services $13 through $15 and no independent evidence of a reserve boundary. A calculated entry or a repeated patch layout could distinguish the alternatives.

The [pass-002 notes](../analysis/round-2/commentary/uncertainties.md) on trap selectors and synthetic returns and [earlier caveats](../analysis/round-1/commentary/uncertainties.md) on scripts, RAM reuse, mixed pools, sound and patterns still apply. The earlier lists of unclassified ranges are historical.

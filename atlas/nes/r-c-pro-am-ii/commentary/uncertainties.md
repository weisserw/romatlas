# Commentary uncertainties • pass-002

The [first transfer gap](source/game.asm#L17617) is now static data. Its match to a partial scrolling sequence does not establish its origin, a usable pointer or an actual read. The [writer and layout checks](../analysis/investigation.md) support 60 vehicle IDs. Shared RAM in other modes leaves the full selector domain open. The [fixed shape](source/game.asm#L29715) comes from event mode 2, distinct from PairedEvent (mode 1). This corrects the event description in the historical [redirect review](../analysis/redirect/r1-contracts/review.md).

That review tested the nineteen isolated $60 bytes against neighboring exits, index ranges and service tables. None has a distinct supported entry or field. A redundant return and a spare byte remain plausible at the steering and sprite exits. The [template copy](source/game.asm#L14923) stops before its isolated byte. Keep the individual source notes and the [physical list](../analysis/progress.md). No new execution claim or structural lead.

The [earlier notes](../analysis/round-1/commentary/uncertainties.md) on overlapping RAM roles, biased tables, uncertain item names, steering variants and internal graphics and audio boundaries still apply. For example [DrawRankedCar](source/game.asm#L19617) assumes that the requested rank exists.

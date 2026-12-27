# Pass-003 classification exception

The user explicitly authorized generic Data with Manual provenance for the exact residual physical range `[[18683,1]]` in decimal offset and length. The pass-002 state, portable map and frozen checkpoint each left only this one byte uncovered. The count was within the ten-byte limit.

File $48FB contains $60 in PRG bank 2. It maps to CPU $C8EB with slots [0,1,2,3]. GrantProtection jumps to ConsumePickup, and the next entry clears carry before returning. Nearby guarded pickups branch to their own returns. Neither a guard here nor an independent data pattern was established. A vestigial RTS and a spare byte both fit the [earlier evidence](redirect/r002-contact/review.md). The byte's meaning and original role remain unknown.

Region 500 records the exception with zero structural confidence. It is the only addition to the 499 prior regions. Of 65,552 mapped bytes, 65,551 have structural support and one uses this authorization. There are no unmapped bytes. The exception adds no execution evidence and leaves the R001-contact inference unresolved. The [handoff](progress.md) records validation and rebuild results.

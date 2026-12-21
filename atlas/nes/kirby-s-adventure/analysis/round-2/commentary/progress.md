# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001b

Reviewed all 1,095 classified code regions and 115 data regions. The 438 remaining unknown spans carry uncertainty notes. The scaffold and units are in review.json. Editorial acceptance remains pending. The input map and state matched the frozen manifest. No deferred classified ranges.

The local buildable source covers the loader, room transitions and display, action checks and motion, audio interpreter, object scripts, scene records, mapper, interrupts and helpers. Names distinguish player fields, slot planes, command arguments and mapped windows. SaveLower, SaveUpper and SetCorrection retain covering BIT instructions with alternate entry names. Both room index families have selector labels. The additional compressed spans, CHR groups and uncertain payloads retain their established boundaries. See uncertainties.md for redirect checks and source locations.

The last verify rebuilt byte-identically with ROM SHA256 b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. See verification-round1.json. The read command refreshed reading-after.asm. Do not replay the one-pass drafting helpers over later source revisions. No new toolkit issues.

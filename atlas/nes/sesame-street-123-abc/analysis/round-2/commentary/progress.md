# Pass 002 commentary

Current-source readability complete. [Source](source/game.asm), [reading copy](reading-after.asm), [inventory](review.json), [open questions](uncertainties.md).

Both map and state changed from bf2d32d0 to d51a4c2c. Preserved the [entire first review](../analysis/round-1/commentary/) before preparing a fresh baseline. Compared both generated listings, layout and image. Nine formerly unknown entries changed, with identical physical bounds. Carried the other 1,026 reviews by matched range, kind, evidence and view. Rechecked all source references after relocation against the prior instruction or data line. All 1,035 entries and 1,584 unit slices (1,143 names) reviewed. Every code entry has units. No pending readable-source range. Editorial audit reserved for final acceptance.

Reviewed [pass 002](../analysis/pass2/handoff.md) against reset templates, menu transfers, the fixed launcher's cold check, all three search callers and tag boundaries. Added RetryResetBank0 through RetryResetBank6 and named the five previously unlabeled internal restart targets. AbcAbortNeighborSearch and ordinary exhaustion share PipeNoExit. AbcBeforeBlockTag records the repeated FF placement. The inventory covers 44,721 code bytes across 725 regions, 126,213 data bytes, 1,108 text bytes, 90,112 image bytes and six explained unknown bytes. No changes to classification.

[Fresh verification](verification.json) rebuilt byte-identically with ROM SHA-256 4075bbb959f7933961af8037826bcf2c5af49e52fddfc37ab612b867eb177c68 and source SHA-256 96e3a906a57b8dbeb2ce2d2b2d38ee3002a652690db40a0c9a931ca6f035f66f. Reading copy refreshed at handoff.

## Final acceptance

[Editorial review](editorial-audit.md) completed. [Audit](audit.json) passed for 1,035 regions and 1,584 unit slices with a byte-identical rebuild and refreshed reading copy. Source 96e3a906 remains current. Six bytes still have unresolved structural roles.

# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Hand annotations through the paired motion tables in analysis/notes1. Remaining CPU $ACC7..FFFF and CHR, then apply names and annotations to the full listing, inventory and verify.

## Round 1 complete

All 400 scaffold ranges on pass-001b reviewed, covering 65,552 bytes with 332 annotated routine, block and data starts split at region boundaries in review.json. Named direct and indirect control flow, hardware, RAM, object arrays, display and audio fields. Documented stack exits, stage transitions, collision, movement, spawn and sound formats. Checked all ten compressed maps against the next pointer or zero tail. No ranges deferred. See [uncertainties](uncertainties.md).

[Fresh rebuild](verification.json) byte-identical, SHA-256 5d9e43118d31603e1e8b143365c185bc470b2c712c88d9340a1f0075d33f6231. [Reading copy](reading-after.asm) refreshed. Editorial audit remains pending for final acceptance.

## Final acceptance after redirect

[Editorial review](editorial-audit.md) resolved the shot offset alias, documented target selector limits and corrected row display order. Historical source line numbers are unchanged. The [final audit](audit.json) passed with all 400 regions and 554 unit slices reviewed. Its fresh rebuild matched the input SHA-256 and refreshed [reading-after.asm](reading-after.asm). No pending editorial work.

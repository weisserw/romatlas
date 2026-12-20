# Pass-003 commentary

Current-source readability complete. The [inventory](review.json) spans all 393,232 bytes across 1,253 reviewed regions, 900 distinct unit names and 1,665 unit records. The listing includes 19,269 instructions, the header, data and all 32 CHR banks. No deferred ranges. Pass-003 classified all bytes. Final editorial results follow below.

[Prior commentary](../analysis/round-2/commentary/) preserved in full. [Carry checks](../analysis/r3/carry.py) compared frozen assembly, physical ranges, views, evidence, image and layout. Updated [ReturnBeforeMasks](source/game.asm#L23653), its table and visibility readers. Named MMC3 commands and explained short helpers for actor fields, list handles, animation and bank switching. [C2-MASK](uncertainties.md) has a static interpretation but no known caller. Individual resource meanings and diagnostic behavior remain tentative.

Fresh [verification](verification.json) byte identical, SHA-256 281eacacd2ccf00498047b66a27abb3b74704d54070fe93faf82191fdb023d4c. [Reading copy](reading-after.asm) refreshed. [Toolkit report](../analysis/toolkit-issues.md) retains one nonblocking missing feature, NES-01. No new findings.

## Final acceptance

[Editorial audit](editorial-audit.md) passed across the full current listing. Corrected tilde and cursor handling labels and summaries, named script and queue commands, clarified pause and queue exits, and separated physical button masks from press latches. Source lines and physical ranges stayed fixed. No pending review or deferred ranges. [Uncertainties](uncertainties.md) remain unchanged. Fresh toolkit audit confirmed 1,253 reviewed regions, 1,665 reviewed unit records, [byte identity](verification.json) and refreshed [reading copy](reading-after.asm).

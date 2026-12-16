# Commentary progress · pass-003

Current-source readability is complete for all 262,160 bytes. Both frozen inputs changed. The entire [pass-002 commentary](../analysis/round-3/commentary/) was moved before preparing this baseline. The [comparison](../analysis/r3/carry.py) matched all 742 existing map records, their views and evidence, the backing image and linker layout. The only generated assembly changes were comments on four existing one-byte includes. Checked all 746 [inventory entries](review.json), source locations, 1,239 reviewed unit labels and the four divergent literal operands in the bank 7 actor copy. No range remains deferred.

The [source](source/game.asm) at lines 10733, 13466, 13788 and 15216 explains the boundaries at StayInStage, the raster records, NMI and QueueMetatile. The user directed Manual Data for this batch only. No new evidence, name, use or interpretation was added. The [prior ambiguities](uncertainties.md) remain. Of 262,160 classified bytes, 262,156 have independent structural support. [NES-001](../analysis/toolkit-issues.md) remains open.

Fresh [verification](verification.json) reproduced all bytes with SHA-256 780f055427d9fb57e0a2e12f4eadc60f59ab66c87f3b2a6b0412f42c6fd07059. Refreshed the [reading copy](reading-after.asm). The final editorial audit passed.

## Final editorial acceptance

The [strict audit](audit.json) passed for 746 regions and 1,239 units and refreshed the reading copy. All 742 unchanged reviews match pass-002 exactly. Checked every unit label and matched each of the four revised summaries to the local branch, raster or interrupt boundary and the physical byte include. No stale unclassified marker or outstanding editorial work remains. The [manual fallback](../analysis/manual-fallback.md) records the limits of the classification.

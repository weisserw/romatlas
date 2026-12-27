# Round 2 commentary on pass 002

The map and state both changed at INTRO1. Preserved [all round 1 files](../analysis/round-1/commentary/) before preparing the new baseline. Compared the generated assembly, image and linker layout. Only one new data boundary appeared, at $07811. Matched 456 existing review entries by physical span, kind, identity, evidence and execution views. Reviewed the new region 455 separately and checked the surrounding stub, loader, reset selector and interrupt contract.

All 457 entries are reviewed. Checked coverage and source locations across 548 unit records for 278 distinct names. The intro zero is now explicit data. Revised the two remaining boundary notes, distinguished serial input bits from horizontal directions in all four pad readers and named steering and radio keys. CourseImpactLimits is the source name for the map's CourseScale table, indexed by course and compared against closing speed. Preserved the copied raster program's RAM origins and ROM data status. No deferred readability work. See [uncertainties](uncertainties.md).

Both source rebuilds passed. [Final verification](verification.json) matched all 131088 bytes, SHA-256 2a871d3205d176c810d57f8b3eab65842f53f73c296c57d010fd591a3a25ab58. [Reading copy](reading-after.asm) refreshed. Editorial audit remains pending.

## Final acceptance

[Editorial review](editorial-audit.md) complete after redirect 002. [Audit](audit.json) passed, 457 regions and 548 unit records, with fresh byte-identical verification and refreshed reading copy. Two structural unknowns remain.

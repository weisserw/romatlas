# Editorial acceptance for pass 002

Reused the full review and the physical comparison in [commentary progress](progress.md). The 457 entries cover the header, all PRG banks and both unresolved single bytes. All 367 code spans have unit records. The 16 entries without units are explained data intervals and the two unknowns. The 548 unit records include fragments across region boundaries and represent 278 distinct names.

Checked symbolic operands and numeric suffixes. The numbered road records, horizons and course cards identify groups or courses. Direct control destinations use names. Checked the intro mask change, both unresolved boundaries, pointer selection, pan carry and direction, road propagation, NMI stack handling, serial mapper writes and RAM raster setup against the source. The comments explain why the bend samples move backwards and how the frame wait returns. Reset copies two pages into RAM and the raster listing uses destination addresses for those instructions. The map retains the upload as ROM data.

No outstanding editorial defect identified. [Uncertainties](uncertainties.md) distinguish open meanings from the two unresolved structural decisions. See [audit result](audit.json) for the rebuild and inventory.

# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Redirect candidates for pass 001

- Physical $2C7B is directly addressed by BIT $AC6B in DecodeEffect, between RTS and DecodeRegisterRange. Test bit four against absolute and relative command formats.
- Physical $1EB0 is the zero-index read from $9EA0 by RestoreFirstNames. Follow the first $EA through DivideByWidth and QueueTileZeroResult before treating it as padding.
- Physical $7DE2..$7DE4 receives an explicit jump from the full second sprite pool. Compare with first pool and check BRK stack and RAM vector before inferring trap or placeholder.

The cartridge uses MMC1. The alternate mapper helpers are described by port writes only. The two Qix rendering paths and initials editor are static readings. Demo state overlaps the second sprite directory. Scratch labels apply within each helper and callers must account for clobbers. The packed audio prefix, page trailer field and some effect flags have no confirmed game interpretation. Mixed tables use consumer-based descriptions without imposing a complete schema. See source boundary notes for each unclassified gap.

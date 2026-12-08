# Image classification correction

The local old and batch ROMs have identical 131,072-byte PRG contents; only five header bytes differ. The 32,768 bytes classified Image in the existing ducktales archive are now Image here as well. Larger Data regions were split at the prior image boundaries. Prior upload-consumer and 2bpp-format evidence is included in each refined region; original read evidence and annotations are preserved.

Code regions and reviewed assembly are unchanged. The two-byte manual fallback at 0xC522 remains unchanged. Frozen map/state, review scaffold, editorial reconstruction recipe and archive hashes were refreshed together. Current source references are inherited from the containing reviewed data regions because the assembly is unchanged. Earlier round handoffs remain historical records.

Map validation, commentary audit and archive restoration/reassembly passed with byte-identical output.

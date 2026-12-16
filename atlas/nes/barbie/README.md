# Barbie (NES)

Barbie is a platformer released for the NES in North America in 1991. In Barbie’s dream, charms call on animal helpers to clear obstacles in places ranging from a mall to an underwater world.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/barbie --rom "/path/to/game.nes" --out /tmp/barbie-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f26870a0dbf23562e99265df030fb1c10482c9f60023fccd3d145cc70e35653e`](f26870a0dbf23562e99265df030fb1c10482c9f60023fccd3d145cc70e35653e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

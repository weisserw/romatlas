# Magician (NES)

Magician is a side-scrolling action RPG released for the NES in the United States in 1991. Players piece together magic words from syllables to teach Paul new spells while managing his food and water supplies.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/magician --rom "/path/to/game.nes" --out /tmp/magician-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`64ba4e9c58243abb4b57a22758916317a26832422e6a7ff4cfb34cf0c76326a8`](64ba4e9c58243abb4b57a22758916317a26832422e6a7ff4cfb34cf0c76326a8/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

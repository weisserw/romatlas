# Mappy-Land (NES)

Mappy-Land is a platform game released for the NES in the United States in 1989. Mappy must collect six matching presents in each town while springing traps on the cats that hid them.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/mappy-land --rom "/path/to/game.nes" --out /tmp/mappy-land-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`066d8cf38fa2776bc6f90ffbd3fdbe62d0e77fc1a73a3352162fdbbfaa8d3f69`](066d8cf38fa2776bc6f90ffbd3fdbe62d0e77fc1a73a3352162fdbbfaa8d3f69/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

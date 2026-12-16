# Lunar Pool (NES)

Lunar Pool is a billiards game released for the NES in the United States in 1987. Across 60 rounds, players can adjust friction to change how far the balls roll on unusually shaped tables.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/lunar-pool --rom "/path/to/game.nes" --out /tmp/lunar-pool-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`6da37fd34e8f4eb3df34e9f446726a193db77d0e0bba32aa328ef225993fc8a1`](6da37fd34e8f4eb3df34e9f446726a193db77d0e0bba32aa328ef225993fc8a1/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

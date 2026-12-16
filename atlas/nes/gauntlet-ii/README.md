# Gauntlet II (NES)

Gauntlet II is an arcade dungeon crawler released for the NES in North America in 1990. Up to four players can explore monster-filled mazes together, sharing food and searching for the exit.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/gauntlet-ii --rom "/path/to/game.nes" --out /tmp/gauntlet-ii-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b`](4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

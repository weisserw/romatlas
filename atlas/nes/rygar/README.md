# Rygar (NES)

Rygar is an action adventure released for the NES in North America in 1987. A warrior explores the land of Argool in side-view and overhead areas, using a shield on a chain to fight and cross obstacles.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/rygar --rom "/path/to/game.nes" --out /tmp/rygar-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`115b50b36d4dfb7beaa032f868f1b6f11c8384764c79428fe821c1e23f5ebdc6`](115b50b36d4dfb7beaa032f868f1b6f11c8384764c79428fe821c1e23f5ebdc6/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

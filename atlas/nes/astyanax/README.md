# Astyanax (NES)

Astyanax is a fantasy platformer released for the NES in North America in 1990. A schoolboy transported to another world wields an axe that hits harder when he waits between swings.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/astyanax --rom "/path/to/game.nes" --out /tmp/astyanax-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b9ab5fbc92df5f496af543711adcdead16c02cbd08aca69f5f3a49d593a25c2f`](b9ab5fbc92df5f496af543711adcdead16c02cbd08aca69f5f3a49d593a25c2f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

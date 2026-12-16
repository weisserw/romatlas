# Fester's Quest (NES)

Fester's Quest is a 1989 Sunsoft top-down action shooter for the NES in which Uncle Fester battles an alien invasion through overhead city streets and sewers. Entering a building switches to a pseudo-3D hallway maze that leads to one of the alien boss fights.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/fester-s-quest --rom "/path/to/game.nes" --out /tmp/fester-s-quest-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3827dc6d9341105474e8966354aea5b4114d5957d4d8bfc43d92172750e91260`](3827dc6d9341105474e8966354aea5b4114d5957d4d8bfc43d92172750e91260/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

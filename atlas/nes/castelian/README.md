# Castelian (NES)

Castelian is a puzzle platformer released for the NES in North America in 1991. A tower rotates around the player as he climbs, revealing doors, moving platforms and hazards on its far side.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/castelian --rom "/path/to/game.nes" --out /tmp/castelian-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3bc1f133af88b950cb7813d7b2804f12753d25501b20f955678aca2ff89c7f12`](3bc1f133af88b950cb7813d7b2804f12753d25501b20f955678aca2ff89c7f12/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

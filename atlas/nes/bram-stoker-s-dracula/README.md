# Bram Stoker's Dracula (NES)

Bram Stoker's Dracula is a horror platformer released for the NES in North America in 1993. Jonathan Harker travels through landscapes inspired by the film as he pursues Count Dracula.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bram-stoker-s-dracula --rom "/path/to/game.nes" --out /tmp/bram-stoker-s-dracula-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3d1356622288e880ecf7bf9155ac84dc3d63798593e25c2cf5ca5a5488ff85c3`](3d1356622288e880ecf7bf9155ac84dc3d63798593e25c2cf5ca5a5488ff85c3/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

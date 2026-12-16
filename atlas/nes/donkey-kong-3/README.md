# Donkey Kong 3 (NES)

Donkey Kong 3 is an arcade shooter released for the NES in North America in 1986. Stanley the gardener uses insect repellent to drive Donkey Kong up a pair of vines while keeping swarms of insects away from his flowers.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/donkey-kong-3 --rom "/path/to/game.nes" --out /tmp/donkey-kong-3-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`034848e14c432a0ef4ee32fb0074d2783365d8054ce7cff507c2ff316464fc6c`](034848e14c432a0ef4ee32fb0074d2783365d8054ce7cff507c2ff316464fc6c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

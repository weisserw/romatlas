# 8 Eyes (NES)

8 Eyes is an action platformer released for the NES in North America in 1990. A swordsman and his falcon explore castles together. A second player can take control of the bird.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/8-eyes --rom "/path/to/game.nes" --out /tmp/8-eyes-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`19d1ada32cc1e56c6473564d9d0fc68d05b43cc783979257ee64f17e110c8f43`](19d1ada32cc1e56c6473564d9d0fc68d05b43cc783979257ee64f17e110c8f43/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

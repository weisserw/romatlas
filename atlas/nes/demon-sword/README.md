# Demon Sword (NES)

Demon Sword is an action platformer released for the NES in North America in 1990. A warrior makes towering leaps through forests and temples while collecting fragments of a broken sword.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/demon-sword --rom "/path/to/game.nes" --out /tmp/demon-sword-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b58e7a798304ada6c01098dd790eb3a784fbb49f95eb114e1114cbc3d0161312`](b58e7a798304ada6c01098dd790eb3a784fbb49f95eb114e1114cbc3d0161312/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

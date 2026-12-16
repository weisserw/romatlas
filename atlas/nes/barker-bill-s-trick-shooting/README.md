# Barker Bill's Trick Shooting (NES)

Barker Bill's Trick Shooting is a light gun game released for the NES in North America in 1990. Players use the NES Zapper in cartoon shooting galleries featuring balloons, flying saucers and trick shots.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/barker-bill-s-trick-shooting --rom "/path/to/game.nes" --out /tmp/barker-bill-s-trick-shooting-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`50ab734317d23b5f07f73578215571e6eb8a9b898781abd712181f23bf578f78`](50ab734317d23b5f07f73578215571e6eb8a9b898781abd712181f23bf578f78/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

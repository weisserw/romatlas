# Dash Galaxy in the Alien Asylum (NES)

Dash Galaxy in the Alien Asylum is a puzzle action game released for the NES in North America in 1990. Players push blocks around overhead puzzle rooms to reach doors leading to side-scrolling challenges.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dash-galaxy-in-the-alien-asylum --rom "/path/to/game.nes" --out /tmp/dash-galaxy-in-the-alien-asylum-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`aefed6e4d3ee8eea1787fcbd83db78a49792a6a7d55a16e4f3f2666e231446d8`](aefed6e4d3ee8eea1787fcbd83db78a49792a6a7d55a16e4f3f2666e231446d8/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

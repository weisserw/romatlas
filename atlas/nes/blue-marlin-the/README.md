# The Blue Marlin (NES)

The Blue Marlin is a fishing game released for the NES in North America in 1992. A deep-sea fishing tournament challenges anglers to tire out large fish while keeping the line from snapping.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/blue-marlin-the --rom "/path/to/game.nes" --out /tmp/blue-marlin-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`dfaed2d0ab138568f9d73fbcaac26f9eccd0ca6c8f39ef76dd3d3dce35848350`](dfaed2d0ab138568f9d73fbcaac26f9eccd0ca6c8f39ef76dd3d3dce35848350/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

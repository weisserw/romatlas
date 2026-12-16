# The 3-D Battles of World Runner (NES)

The 3-D Battles of World Runner is a rail platformer released for the NES in North America in 1987. Players leap across chasms on a scrolling landscape that stretches to the horizon. An optional stereoscopic mode uses 3-D glasses.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/3-d-battles-of-world-runner-the --rom "/path/to/game.nes" --out /tmp/3-d-battles-of-world-runner-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4f6f12b05ff708ca69b3ca8740ac8c58be572bd1f460b8255fa8700b0e48074e`](4f6f12b05ff708ca69b3ca8740ac8c58be572bd1f460b8255fa8700b0e48074e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

# Advanced Dungeons & Dragons: Pool of Radiance (NES)

Advanced Dungeons & Dragons: Pool of Radiance is a role-playing game released for the NES in North America in 1992. Players build a party to reclaim the city of Phlan, exploring in first person and directing battles on a tactical grid.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/advanced-dungeons-dragons-pool-of-radiance --rom "/path/to/game.nes" --out /tmp/advanced-dungeons-dragons-pool-of-radiance-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`2d31a3d101fd629f8ff159de4ca15785444e4a3deb8b4fd7f114fa5cdef5ce87`](2d31a3d101fd629f8ff159de4ca15785444e4a3deb8b4fd7f114fa5cdef5ce87/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

# Galaxy 5000 (NES)

Galaxy 5000 is a futuristic racing game released for the NES in North America in 1991. Spacecraft race around isometric tracks, jumping obstacles and competing for money to buy faster models.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/galaxy-5000 --rom "/path/to/game.nes" --out /tmp/galaxy-5000-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9d5a7003705438e7b006f99910e64044230b971f5066d449a414f1b672bb384e`](9d5a7003705438e7b006f99910e64044230b971f5066d449a414f1b672bb384e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

# The Adventures of Bayou Billy (NES)

The Adventures of Bayou Billy is an action game released for the NES in North America in 1989. Billy fights his way through Louisiana in stages that mix street brawls, driving and shooting gallery challenges.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-bayou-billy-the --rom "/path/to/game.nes" --out /tmp/adventures-of-bayou-billy-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a6a548c4a27d3961821312a95e45ecda0eea36e247ee2d963079c336b23882c2`](a6a548c4a27d3961821312a95e45ecda0eea36e247ee2d963079c336b23882c2/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

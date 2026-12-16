# The Adventures of Rad Gravity (NES)

The Adventures of Rad Gravity is a science fiction platformer released for the NES in North America in 1990. Rad travels between planets with different physical rules, including a world where gravity pulls him toward the ceiling.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-rad-gravity-the --rom "/path/to/game.nes" --out /tmp/adventures-of-rad-gravity-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`116efb88dfbf7f262309b705dbcb236ffb1d8fb9159071ef49ba45b36dfb2494`](116efb88dfbf7f262309b705dbcb236ffb1d8fb9159071ef49ba45b36dfb2494/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

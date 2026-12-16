# The Adventures of Gilligan's Island (NES)

The Adventures of Gilligan's Island is an island adventure released for the NES in North America in 1990. The Skipper leads Gilligan through a maze of paths, solving problems for the other castaways against the clock.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-gilligan-s-island-the --rom "/path/to/game.nes" --out /tmp/adventures-of-gilligan-s-island-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b8c424263591058cc47c9100a241435e0cc27c2b44b9d3509def2fa0615c7134`](b8c424263591058cc47c9100a241435e0cc27c2b44b9d3509def2fa0615c7134/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

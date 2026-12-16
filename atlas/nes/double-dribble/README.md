# Double Dribble (NES)

Double Dribble is a basketball game released for the NES in North America in 1987. Animated close-ups punctuate five-on-five matches whenever a player goes in for a slam dunk.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/double-dribble --rom "/path/to/game.nes" --out /tmp/double-dribble-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`1a1979b98c987b6022b658d79ab6e934b1665df63c2334fd825bb3c0603a032a`](1a1979b98c987b6022b658d79ab6e934b1665df63c2334fd825bb3c0603a032a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

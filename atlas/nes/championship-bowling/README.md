# Championship Bowling (NES)

Championship Bowling is a bowling simulation released for the NES in North America in 1989. Players select a bowler and ball, then set their position, spin and power for each delivery.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/championship-bowling --rom "/path/to/game.nes" --out /tmp/championship-bowling-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`8444dcf85cd236d6e36cbd3b4709d223e37d08f228fd532aae1309eca6b6a5ec`](8444dcf85cd236d6e36cbd3b4709d223e37d08f228fd532aae1309eca6b6a5ec/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

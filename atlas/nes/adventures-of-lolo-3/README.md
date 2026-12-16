# Adventures of Lolo 3 (NES)

Adventures of Lolo 3 is a puzzle adventure released for the NES in North America in 1991. Lolo and Lala explore a world map dotted with towers full of puzzles, with practice rooms that teach key techniques.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-lolo-3 --rom "/path/to/game.nes" --out /tmp/adventures-of-lolo-3-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`59f5a7d9bd4f89875465ecb55a7ef20abd3417f4c6a72b66da50652adb021a58`](59f5a7d9bd4f89875465ecb55a7ef20abd3417f4c6a72b66da50652adb021a58/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

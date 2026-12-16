# Battleship (NES)

Battleship is a naval strategy game released for the NES in North America in 1993. Players deduce where an opposing fleet is hidden on a grid, with special attacks that can cover multiple squares.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/battleship --rom "/path/to/game.nes" --out /tmp/battleship-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a0c2f6de3927d0849e59e663e83bec37327ed76f55916f4d3775edeb054bf73f`](a0c2f6de3927d0849e59e663e83bec37327ed76f55916f4d3775edeb054bf73f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

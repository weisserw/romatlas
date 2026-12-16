# Classic Concentration (NES)

Classic Concentration is a game show adaptation released for the NES in North America in 1990. Matching pairs of prizes reveals pieces of a rebus that contestants must solve to win the round.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/classic-concentration --rom "/path/to/game.nes" --out /tmp/classic-concentration-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`5d82c76a81c043a06a3b38bef6fdc998464f28f8bd4bdcf82a60a6871d570cde`](5d82c76a81c043a06a3b38bef6fdc998464f28f8bd4bdcf82a60a6871d570cde/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

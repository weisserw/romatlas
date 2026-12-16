# Loopz (NES)

Loopz is a puzzle game released for the NES in the United States in 1990. Players rotate and place pieces against the clock to form closed loops that disappear from the board.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/loopz --rom "/path/to/game.nes" --out /tmp/loopz-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4ba0e34844b780a354b53495205832565402b6e9a9be6e6564d6e5191ba93ab2`](4ba0e34844b780a354b53495205832565402b6e9a9be6e6564d6e5191ba93ab2/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

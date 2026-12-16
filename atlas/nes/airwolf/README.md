# Airwolf (NES)

Airwolf is a helicopter game released for the NES in North America in 1989. A cockpit view and an overhead map help players navigate enemy territory to rescue prisoners.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/airwolf --rom "/path/to/game.nes" --out /tmp/airwolf-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`418ad6613c6eea763193ab08c4e50680a98575a3785520e6d0cb36ac52defc7b`](418ad6613c6eea763193ab08c4e50680a98575a3785520e6d0cb36ac52defc7b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

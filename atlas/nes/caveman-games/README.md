# Caveman Games (NES)

Caveman Games is a prehistoric sports game released for the NES in North America in 1990. Cavemen compete in comic versions of athletic events, from dinosaur races to throwing a fellow cave dweller.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/caveman-games --rom "/path/to/game.nes" --out /tmp/caveman-games-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`36a51481de96e0848e435e96c9d1788eef578fc71e4de20e883fca4311ad5dce`](36a51481de96e0848e435e96c9d1788eef578fc71e4de20e883fca4311ad5dce/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

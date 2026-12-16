# Magic Darts (NES)

Magic Darts is a sports game released for the NES in the United States in 1991. Up to four players can compete in six dart games, choosing characters such as a ninja or a robot.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/magic-darts --rom "/path/to/game.nes" --out /tmp/magic-darts-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`2675fa20e79a6ab27fcce4bb50757a133af88563ac426f18b1089b63ba859631`](2675fa20e79a6ab27fcce4bb50757a133af88563ac426f18b1089b63ba859631/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

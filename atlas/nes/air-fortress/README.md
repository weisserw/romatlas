# Air Fortress (NES)

Air Fortress is a science fiction action game released for the NES in North America in 1989. Each mission begins with a flight through space and ends with a race to escape a fortress after destroying its core.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/air-fortress --rom "/path/to/game.nes" --out /tmp/air-fortress-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`d72122bb27376997493440c5a693eab566cb96e7150d5c059e2efaeadefeb1e1`](d72122bb27376997493440c5a693eab566cb96e7150d5c059e2efaeadefeb1e1/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

# Days of Thunder (NES)

Days of Thunder is a stock car racing game released for the NES in North America in 1990. Drivers compete on a series of tracks and control their pit crew during stops for fuel and repairs.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/days-of-thunder --rom "/path/to/game.nes" --out /tmp/days-of-thunder-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a5c38e938a06353629d2094dd7b6941f2d20eb69106dfc5b769e6535eaf2d5c6`](a5c38e938a06353629d2094dd7b6941f2d20eb69106dfc5b769e6535eaf2d5c6/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

# Cobra Triangle (NES)

Cobra Triangle is a speedboat action game released for the NES in North America in 1989. An isometric course hosts races, rescue missions and encounters with giant sea creatures.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cobra-triangle --rom "/path/to/game.nes" --out /tmp/cobra-triangle-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`daac9d85628410002742b72690f7c30e8e498a4a9be8646f0d3458716301c45c`](daac9d85628410002742b72690f7c30e8e498a4a9be8646f0d3458716301c45c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

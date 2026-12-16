# Cross Fire (NES)

Cross Fire is an action game released for the Famicom in Japan in 1990. A commando takes on missions around the world in side-scrolling stages that allow him to aim in several directions.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cross-fire --rom "/path/to/game.nes" --out /tmp/cross-fire-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`20bf7c5fa332174da457c1e8873bc0d5a2facef70a2c2fc06f61c6feaa49f71b`](20bf7c5fa332174da457c1e8873bc0d5a2facef70a2c2fc06f61c6feaa49f71b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

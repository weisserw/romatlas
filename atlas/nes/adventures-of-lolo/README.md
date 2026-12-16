# Adventures of Lolo (NES)

Adventures of Lolo is a puzzle game released for the NES in North America in 1989. Lolo pushes blocks and turns enemies into eggs to collect every heart and open each room’s treasure chest.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-lolo --rom "/path/to/game.nes" --out /tmp/adventures-of-lolo-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`5208825f7cc79bf1d17cc959872b2246cce3be31962fcb6bc534c20f2ef95519`](5208825f7cc79bf1d17cc959872b2246cce3be31962fcb6bc534c20f2ef95519/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

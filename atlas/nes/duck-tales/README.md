# DuckTales (NES)

DuckTales is a platformer released for the NES in North America in 1989. Scrooge McDuck travels from the Amazon to the Moon, using his cane as a pogo stick to reach hidden treasure.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/duck-tales --rom "/path/to/game.nes" --out /tmp/duck-tales-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`c7419d5c1b4a78ff427e8d7beac13f9b006f813aec56092a92485e1185283367`](c7419d5c1b4a78ff427e8d7beac13f9b006f813aec56092a92485e1185283367/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

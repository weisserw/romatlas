# The Addams Family (NES)

The Addams Family is a platform adventure released for the NES in North America in 1992. Gomez searches the mansion and its grounds for his missing relatives, collecting money and keys along the way.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/addams-family-the --rom "/path/to/game.nes" --out /tmp/addams-family-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f1ea177a4b51cc4a08799ac17ed5ace63f6e5701febdf310dfb891e6a77da926`](f1ea177a4b51cc4a08799ac17ed5ace63f6e5701febdf310dfb891e6a77da926/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

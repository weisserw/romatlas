# The Blues Brothers (NES)

The Blues Brothers is a platformer released for the NES in North America in 1992. Jake and Elwood dodge hazards and throw crates as they search for the equipment they need for a concert.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/blues-brothers-the --rom "/path/to/game.nes" --out /tmp/blues-brothers-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`06a144c033f0fa8a3726413ac3273ef880ed35a00020c8c0bf79842d8e984c12`](06a144c033f0fa8a3726413ac3273ef880ed35a00020c8c0bf79842d8e984c12/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

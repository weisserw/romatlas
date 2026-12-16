# City Connection (NES)

City Connection is an arcade driving game released for the NES in North America in 1988. A little car paints stretches of highway while jumping between roads and dodging police cars and cats.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/city-connection --rom "/path/to/game.nes" --out /tmp/city-connection-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9f180bfd1c5eeb71e44466cb81cc5a5b084f35a9e72953125289ac06f8ca0450`](9f180bfd1c5eeb71e44466cb81cc5a5b084f35a9e72953125289ac06f8ca0450/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

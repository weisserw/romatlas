# Circus Caper (NES)

Circus Caper is a platformer released for the NES in North America in 1990. A boy searches a circus for his missing sister, using blocks as stepping stones and taking part in carnival games.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/circus-caper --rom "/path/to/game.nes" --out /tmp/circus-caper-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`409670883cc059edbc86d6f0797fb5a55eba97768d5caff2f4f8e7496f44e945`](409670883cc059edbc86d6f0797fb5a55eba97768d5caff2f4f8e7496f44e945/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

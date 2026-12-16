# Dragon's Lair (NES)

Dragon's Lair is a platformer released for the NES in North America in 1990. Dirk the Daring navigates a castle where even opening a door can spring a deadly trap.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dragon-s-lair --rom "/path/to/game.nes" --out /tmp/dragon-s-lair-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`636a31108b55c715afeb78ac23b99841675b158e0bf931f1e3269d2380527810`](636a31108b55c715afeb78ac23b99841675b158e0bf931f1e3269d2380527810/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

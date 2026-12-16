# The Black Bass USA (NES)

The Black Bass USA is a fishing simulation released for the NES in North America in 1989. Anglers travel between fishing spots and experiment with lure choice and retrieval speed to land tournament fish.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/black-bass-usa-the --rom "/path/to/game.nes" --out /tmp/black-bass-usa-the-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b770bdc15ea4c719a11c36ab5378abcd66d6f768cffed10a7d4198411ae13985`](b770bdc15ea4c719a11c36ab5378abcd66d6f768cffed10a7d4198411ae13985/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

# Adventures of Lolo 2 (NES)

Adventures of Lolo 2 is a puzzle game released for the NES in North America in 1990. Lolo must arrange blocks and enemies to shield himself from attacks that start as soon as he collects the last heart.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-lolo-2 --rom "/path/to/game.nes" --out /tmp/adventures-of-lolo-2-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`ce1e0347dd9cd270da2620d35673bec74d79f160d298bcff15b5b25a832e1e26`](ce1e0347dd9cd270da2620d35673bec74d79f160d298bcff15b5b25a832e1e26/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

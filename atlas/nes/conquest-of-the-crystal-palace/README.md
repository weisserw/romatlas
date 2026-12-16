# Conquest of the Crystal Palace (NES)

Conquest of the Crystal Palace is an action platformer released for the NES in North America in 1990. Prince Farron and his dog Zap set out to reclaim a mountain kingdom, visiting shops along the way.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/conquest-of-the-crystal-palace --rom "/path/to/game.nes" --out /tmp/conquest-of-the-crystal-palace-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`01f1b54b6e483ccf72c4aca752cdb6de6e0ba4497164be7c705a5292d1e15ba4`](01f1b54b6e483ccf72c4aca752cdb6de6e0ba4497164be7c705a5292d1e15ba4/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

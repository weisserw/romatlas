# Gauntlet (NES)

Gauntlet is a dungeon crawler released for the NES in North America in 1988. Four heroes with different strengths search mazes for keys and food as their health steadily drains away.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/gauntlet --rom "/path/to/game.nes" --out /tmp/gauntlet-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`e52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435`](e52d6b82d09318b47688e49f1149f12e83de9ee20d60dd5a8c317541d23e0435/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

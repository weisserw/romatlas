# Archon (NES)

Archon is a strategy game released for the NES in North America in 1989. When two pieces meet on the board, their owners fight for the square in a real-time arena.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/archon --rom "/path/to/game.nes" --out /tmp/archon-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`229427b8b4d46ce322d0b713812d27e180284f26a9cc1abb1cdf3a244289f484`](229427b8b4d46ce322d0b713812d27e180284f26a9cc1abb1cdf3a244289f484/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

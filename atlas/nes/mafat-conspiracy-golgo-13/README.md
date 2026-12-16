# The Mafat Conspiracy (NES)

The Mafat Conspiracy is an action game released for the NES in the United States in 1990. As Golgo 13, you switch from side-scrolling action outdoors to exploring multistory mazes in first person.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/mafat-conspiracy-golgo-13 --rom "/path/to/game.nes" --out /tmp/mafat-conspiracy-golgo-13-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`780f055427d9fb57e0a2e12f4eadc60f59ab66c87f3b2a6b0412f42c6fd07059`](780f055427d9fb57e0a2e12f4eadc60f59ab66c87f3b2a6b0412f42c6fd07059/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

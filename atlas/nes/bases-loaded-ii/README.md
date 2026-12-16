# Bases Loaded II (NES)

Bases Loaded II is a baseball simulation released for the NES in North America in 1990. Players manage a team through a pennant race, with individual athletes’ performance affected by their condition.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bases-loaded-ii --rom "/path/to/game.nes" --out /tmp/bases-loaded-ii-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`bd987bf8fe5f395671b4b8f13bd8b8277559ab44a509548cf2ca1143acc95ede`](bd987bf8fe5f395671b4b8f13bd8b8277559ab44a509548cf2ca1143acc95ede/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

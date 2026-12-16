# F-15 Strike Eagle (NES)

F-15 Strike Eagle is a flight simulation released for the NES in North America in 1992. Players fly combat missions from a first-person cockpit, using a map to navigate between objectives.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/f-15-strike-eagle --rom "/path/to/game.nes" --out /tmp/f-15-strike-eagle-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3ff1eab4f5e5a1b64dea5712ca1dfc4735f6bd3c622196583c3ff1a04945b9f2`](3ff1eab4f5e5a1b64dea5712ca1dfc4735f6bd3c622196583c3ff1a04945b9f2/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

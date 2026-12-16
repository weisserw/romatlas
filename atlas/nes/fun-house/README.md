# Fun House (NES)

Fun House is a game show adaptation released for the NES in North America in 1991. A contestant on roller skates navigates obstacle courses and hits targets with tomatoes before time runs out.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/fun-house --rom "/path/to/game.nes" --out /tmp/fun-house-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`5773ddbc101e14b8940bbf480a13c0dbdcc825d57bf720f526b3e1bb7f888604`](5773ddbc101e14b8940bbf480a13c0dbdcc825d57bf720f526b3e1bb7f888604/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

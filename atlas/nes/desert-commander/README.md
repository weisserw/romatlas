# Desert Commander (NES)

Desert Commander is a turn-based strategy game released for the NES in North America in 1989. Opposing commanders maneuver units across desert maps, with terrain and supply lines shaping each battle.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/desert-commander --rom "/path/to/game.nes" --out /tmp/desert-commander-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`1cd7a5fa9dde52db39e3851fcdafd8b1f98f42a46100af57fb290974a78f2617`](1cd7a5fa9dde52db39e3851fcdafd8b1f98f42a46100af57fb290974a78f2617/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

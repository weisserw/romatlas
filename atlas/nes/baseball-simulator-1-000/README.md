# Baseball Simulator 1.000 (NES)

Baseball Simulator 1.000 is a baseball game released for the NES in North America in 1990. Alongside conventional league play, the Ultra League features pitches and hits that defy the laws of physics.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/baseball-simulator-1-000 --rom "/path/to/game.nes" --out /tmp/baseball-simulator-1-000-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`eeebc807e4a53336b871b4195eef25df0c80a558156742c3411a83225d4f909b`](eeebc807e4a53336b871b4195eef25df0c80a558156742c3411a83225d4f909b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

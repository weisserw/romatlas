# Dragon Power (NES)

Dragon Power is a martial arts adventure released for the NES in North America in 1988. A boy with a staff searches for seven crystal balls in an American adaptation of a Japanese Dragon Ball game.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dragon-power --rom "/path/to/game.nes" --out /tmp/dragon-power-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`9f01282adf20f1b3d431a1502a483c7fc2c5d215746fd37f4c2864fe62d2672c`](9f01282adf20f1b3d431a1502a483c7fc2c5d215746fd37f4c2864fe62d2672c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

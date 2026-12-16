# Chip 'n Dale Rescue Rangers (NES)

Chip 'n Dale Rescue Rangers is a cooperative platformer released for the NES in North America in 1990. Chip and Dale pick up boxes to throw at enemies, hide inside them or give each other a lift.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/chip-n-dale-rescue-rangers --rom "/path/to/game.nes" --out /tmp/chip-n-dale-rescue-rangers-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b44ad2bd58d681e13eaa3b1bb6aa411be7cdf6bd79ab774492264c1a3c3e25a3`](b44ad2bd58d681e13eaa3b1bb6aa411be7cdf6bd79ab774492264c1a3c3e25a3/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

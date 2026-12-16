# Conflict (NES)

Conflict is a turn-based strategy game released for the NES in North America in 1990. Two armies maneuver across a hexagonal map, capturing cities and managing the resources needed for reinforcements.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/conflict --rom "/path/to/game.nes" --out /tmp/conflict-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`424b05432af2c0c88926373037b7e8264ed21f618ed25f0d73ee67ced9620f37`](424b05432af2c0c88926373037b7e8264ed21f618ed25f0d73ee67ced9620f37/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

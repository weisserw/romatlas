# Battle Tank (NES)

Battle Tank is a vehicle simulation released for the NES in North America in 1990. A first-person view and radar guide players through missions across a landscape of roads, bridges and enemy positions.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/battle-tank --rom "/path/to/game.nes" --out /tmp/battle-tank-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`4c83b6150e3cde4f0e463e4d1e51b78452d72131c675d9b33df9c65cb9604a14`](4c83b6150e3cde4f0e463e4d1e51b78452d72131c675d9b33df9c65cb9604a14/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

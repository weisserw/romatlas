# Dusty Diamond's All-Star Softball (NES)

Dusty Diamond's All-Star Softball is a sports game released for the NES in North America in 1990. Players assemble a neighborhood softball team from an eccentric roster and compete on fields with unusual ground rules.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dusty-diamond-s-all-star-softball --rom "/path/to/game.nes" --out /tmp/dusty-diamond-s-all-star-softball-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`5af3d3a16533c127da12da5f4c50ccfe86ed4d1e038eac47321966b74452284a`](5af3d3a16533c127da12da5f4c50ccfe86ed4d1e038eac47321966b74452284a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

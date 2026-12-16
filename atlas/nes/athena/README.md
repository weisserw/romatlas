# Athena (NES)

Athena is an action platformer released for the NES in North America in 1987. A princess explores the World of Fantasy, breaking blocks to uncover equipment that changes her abilities.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/athena --rom "/path/to/game.nes" --out /tmp/athena-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f7e9e6981d3446128fe59efb141a483e2c83d11100a246df66701c6d69b2c1e3`](f7e9e6981d3446128fe59efb141a483e2c83d11100a246df66701c6d69b2c1e3/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

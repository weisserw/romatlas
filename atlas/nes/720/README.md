# 720° (NES)

720° is a skateboarding game released for the NES in North America in 1989. Skaters race through Skate City to earn tickets to events before a swarm of bees catches up.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/720 --rom "/path/to/game.nes" --out /tmp/720-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`945d2fd8c7928b0e1a99bf14959031d5ff393d9744ef12b78230641caa222bd4`](945d2fd8c7928b0e1a99bf14959031d5ff393d9744ef12b78230641caa222bd4/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

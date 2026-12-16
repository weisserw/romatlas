# Mechanized Attack (NES)

Mechanized Attack is a rail shooter released for the NES in the United States in 1990. Players choose a route through branching stages and aim with either the NES Zapper or a controller.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/mechanized-attack --rom "/path/to/game.nes" --out /tmp/mechanized-attack-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`83251e65ef3b01ccb5ce52cb85ca843957060fada1b49fb83e2d0ce695528734`](83251e65ef3b01ccb5ce52cb85ca843957060fada1b49fb83e2d0ce695528734/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

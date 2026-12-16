# Dragon Spirit: The New Legend (NES)

Dragon Spirit: The New Legend is a vertical shooter released for the NES in North America in 1990. A dragon attacks enemies in the air and on the ground, growing extra heads as it collects power-ups.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dragon-spirit-the-new-legend --rom "/path/to/game.nes" --out /tmp/dragon-spirit-the-new-legend-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`7cde9880742aac8f253da094498c360d5950cf1aef353a305f6d23f1b0406f72`](7cde9880742aac8f253da094498c360d5950cf1aef353a305f6d23f1b0406f72/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

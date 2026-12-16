# Athletic World (NES)

Athletic World is an exercise game released for the NES in North America in 1987. Players run and jump on the Power Pad to clear hurdles, cross logs and negotiate other outdoor obstacles.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/athletic-world --rom "/path/to/game.nes" --out /tmp/athletic-world-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a109072d9fd1e2190b263b825ac74ce4ea040da2fd8e60d91e844f5e484f39bf`](a109072d9fd1e2190b263b825ac74ce4ea040da2fd8e60d91e844f5e484f39bf/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

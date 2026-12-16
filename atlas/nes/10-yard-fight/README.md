# 10-Yard Fight (NES)

10-Yard Fight is a football game released for the NES in North America in 1985. Teams advance from high school competition to the Super Bowl, with players calling plays on both sides of the ball.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/10-yard-fight --rom "/path/to/game.nes" --out /tmp/10-yard-fight-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`7b7d6af8c16b24adf4c71a923481aba1fff2b7dca782f821fd5187bd7c562bd1`](7b7d6af8c16b24adf4c71a923481aba1fff2b7dca782f821fd5187bd7c562bd1/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

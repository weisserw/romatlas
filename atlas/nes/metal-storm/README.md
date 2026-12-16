# Metal Storm (NES)

Metal Storm is an action platformer released for the NES in the United States in 1991. Players can reverse gravity to dodge attacks and walk along the ceiling in the M-308 Gunner.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/metal-storm --rom "/path/to/game.nes" --out /tmp/metal-storm-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0c38fe5bf1d049b868f4d746cf804b18852ad8b2724c58603bed85e22418c0d6`](0c38fe5bf1d049b868f4d746cf804b18852ad8b2724c58603bed85e22418c0d6/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

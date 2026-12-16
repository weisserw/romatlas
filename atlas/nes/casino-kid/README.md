# Casino Kid (NES)

Casino Kid is a card game released for the NES in North America in 1989. A young gambler works his way through a casino, challenging opponents to blackjack and poker.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/casino-kid --rom "/path/to/game.nes" --out /tmp/casino-kid-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`3c1e9c836b1d598f2649340e106303657419a2486d19c664170eb92eb85ed9c8`](3c1e9c836b1d598f2649340e106303657419a2486d19c664170eb92eb85ed9c8/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

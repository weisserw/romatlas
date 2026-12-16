# Ferrari Grand Prix Challenge (NES)

Ferrari Grand Prix Challenge is a Formula One racing game released for the NES in the US by Acclaim in 1992. Players race a Ferrari through a 16-round championship season with practice laps and qualifying sessions, and can resume the season later with a restart code.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/ferrari-grand-prix-challenge --rom "/path/to/game.nes" --out /tmp/ferrari-grand-prix-challenge-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0f10d13b988ab69823426577787ed0329f6396d2d3a4b41adaec6cbe22b80b16`](0f10d13b988ab69823426577787ed0329f6396d2d3a4b41adaec6cbe22b80b16/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

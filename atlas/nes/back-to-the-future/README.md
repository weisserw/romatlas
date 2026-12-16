# Back to the Future (NES)

Back to the Future is an arcade action game released for the NES in North America in 1989. Marty collects clocks on the streets of Hill Valley and tackles challenges at the café, school and dance.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/back-to-the-future --rom "/path/to/game.nes" --out /tmp/back-to-the-future-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`046af920590c2361d465bd0e86f04bba5b2f25fd7d89bea2e7f331d1117fd98f`](046af920590c2361d465bd0e86f04bba5b2f25fd7d89bea2e7f331d1117fd98f/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

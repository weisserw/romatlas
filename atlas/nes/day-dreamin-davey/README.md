# Day Dreamin' Davey (NES)

Day Dreamin' Davey is an action adventure released for the NES in North America in 1992. Ordinary incidents at school send Davey into daydreams set in the Old West, ancient Greece and medieval times.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/day-dreamin-davey --rom "/path/to/game.nes" --out /tmp/day-dreamin-davey-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`54f2e289d5e771847359479c2cf2ddaaafcbb7ff3a7c47784d5d9464a12f2020`](54f2e289d5e771847359479c2cf2ddaaafcbb7ff3a7c47784d5d9464a12f2020/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

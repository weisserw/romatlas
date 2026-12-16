# Cliffhanger (NES)

Cliffhanger is an action platformer released for the NES in North America in 1993. A mountain rescue turns into a pursuit across snowy cliffs, with climbing sequences and hand-to-hand fights.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cliffhanger --rom "/path/to/game.nes" --out /tmp/cliffhanger-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`7d58660746eb6269153713fff1442430efc850cd32a9e353d62c7d8409591481`](7d58660746eb6269153713fff1442430efc850cd32a9e353d62c7d8409591481/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

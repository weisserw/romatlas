# Beetlejuice (NES)

Beetlejuice is an action adventure released for the NES in North America in 1991. Beetlejuice frightens household pests to earn points that he can spend on increasingly elaborate scares.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/beetlejuice --rom "/path/to/game.nes" --out /tmp/beetlejuice-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`37a4fa8b9d4b2b715dcfb244c14e0479ed25385712e1123eb55a8b9719d09c01`](37a4fa8b9d4b2b715dcfb244c14e0479ed25385712e1123eb55a8b9719d09c01/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

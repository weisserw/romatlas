# G.I. Joe: A Real American Hero (NES)

G.I. Joe: A Real American Hero is a run-and-gun action game published by Taxan and released for the NES in the United States in 1991. The player leads a team of three Joes against Cobra over six missions and can switch between them during a stage to make use of their different strengths.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/g-i-joe --rom "/path/to/game.nes" --out /tmp/g-i-joe-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`e922150d6f290cf69ff9c2583ea6b5fff326e9b5f982ccf0bf8488d16927d8a6`](e922150d6f290cf69ff9c2583ea6b5fff326e9b5f982ccf0bf8488d16927d8a6/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

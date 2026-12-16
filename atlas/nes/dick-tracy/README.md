# Dick Tracy (NES)

Dick Tracy is a detective game released for the NES in North America in 1990. Players drive across a city map to investigate addresses, collect evidence and identify the culprit in each case.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dick-tracy --rom "/path/to/game.nes" --out /tmp/dick-tracy-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`cd5735e630c9408e39f2bd0e471b32ff7b1305cedc9922935d03a8bcf7336f02`](cd5735e630c9408e39f2bd0e471b32ff7b1305cedc9922935d03a8bcf7336f02/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

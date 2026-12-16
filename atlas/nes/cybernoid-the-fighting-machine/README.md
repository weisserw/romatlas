# Cybernoid: The Fighting Machine (NES)

Cybernoid: The Fighting Machine is a space shooter released for the NES in North America in 1989. A spacecraft must recover stolen cargo while threading its way through rooms full of moving hazards.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/cybernoid-the-fighting-machine --rom "/path/to/game.nes" --out /tmp/cybernoid-the-fighting-machine-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`5e80795c56c69fb0fa31dc91fb2cc36715eafb94327fc9d8fe9f1e5d2482af1a`](5e80795c56c69fb0fa31dc91fb2cc36715eafb94327fc9d8fe9f1e5d2482af1a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

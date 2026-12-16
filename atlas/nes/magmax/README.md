# MagMax (NES)

MagMax is a side-scrolling shooter released for the NES in the United States in 1988. As you fly, you collect parts that turn your ship into a giant robot.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/magmax --rom "/path/to/game.nes" --out /tmp/magmax-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0cfe95a7bbec3e75a508a734445b7dae7378c94177a4fe1733d6a626caa0c04a`](0cfe95a7bbec3e75a508a734445b7dae7378c94177a4fe1733d6a626caa0c04a/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

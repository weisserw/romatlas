# Freedom Force (NES)

Freedom Force is a light gun game released for the NES in North America in 1988. Players use the NES Zapper to pick out criminals in crowded scenes while avoiding hostages.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/freedom-force --rom "/path/to/game.nes" --out /tmp/freedom-force-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`a8a1c0e9ef3cd976622c471c98063316f91dfbe08480bda4f2500b3528ad2881`](a8a1c0e9ef3cd976622c471c98063316f91dfbe08480bda4f2500b3528ad2881/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

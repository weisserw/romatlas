# Burai Fighter (NES)

Burai Fighter is a scrolling shooter released for the NES in North America in 1990. A flying hero can lock his aim in one of eight directions while moving independently through each stage.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/burai-fighter --rom "/path/to/game.nes" --out /tmp/burai-fighter-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`23d30a9769972369d5b280aabefac488400a31f4c938b1f99469befb6458671e`](23d30a9769972369d5b280aabefac488400a31f4c938b1f99469befb6458671e/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

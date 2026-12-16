# Bomberman II (NES)

Bomberman II is a maze action game released for the NES in North America in 1993. Bombs clear passages through destructible walls in solo play and trap rival players in multiplayer arenas.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bomberman-ii --rom "/path/to/game.nes" --out /tmp/bomberman-ii-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`8744b50f4e00f2b0f6333669ef4b1945f851fc70f697446d14b0c96cac90f462`](8744b50f4e00f2b0f6333669ef4b1945f851fc70f697446d14b0c96cac90f462/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

# Battle Chess (NES)

Battle Chess is a chess game released for the NES in North America in 1990. Each capture plays out as an animated duel tailored to the two pieces involved.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/battle-chess --rom "/path/to/game.nes" --out /tmp/battle-chess-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`d92ad55cb98825af7876d1e93b9ce0fc04163d7cccf8060b4e790d9a919f4efc`](d92ad55cb98825af7876d1e93b9ce0fc04163d7cccf8060b4e790d9a919f4efc/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

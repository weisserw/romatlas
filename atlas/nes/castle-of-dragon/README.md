# Castle of Dragon (NES)

Castle of Dragon is a fantasy action game released for the NES in North America in 1990. A knight advances through enemy ranks, switching between paths in the foreground and background.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/castle-of-dragon --rom "/path/to/game.nes" --out /tmp/castle-of-dragon-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`c1de058097ef8a7160d19bb87ede07277e042180766a5e6470b3d471785b4f6c`](c1de058097ef8a7160d19bb87ede07277e042180766a5e6470b3d471785b4f6c/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

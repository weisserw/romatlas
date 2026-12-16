# Batman: The Video Game (NES)

Batman: The Video Game is an action platformer released for the NES in North America in 1990. Batman uses wall jumps to climb the industrial buildings of Gotham City on his way to confront the Joker.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/batman --rom "/path/to/game.nes" --out /tmp/batman-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`b309ba13d978ce2cc12bc0878886cc1560b8eacbff55015e56aa7f3609f8cfec`](b309ba13d978ce2cc12bc0878886cc1560b8eacbff55015e56aa7f3609f8cfec/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

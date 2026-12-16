# Adventures of Tom Sawyer (NES)

Adventures of Tom Sawyer is an action game released for the NES in North America in 1989. Tom dreams his way through a pirate ship, a raft trip and other adventures on his way to rescue Becky.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/adventures-of-tom-sawyer --rom "/path/to/game.nes" --out /tmp/adventures-of-tom-sawyer-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f5008a36287c1a627d73e601d3b0d7d91e7f11fe999956b161c4d4ea51d99e70`](f5008a36287c1a627d73e601d3b0d7d91e7f11fe999956b161c4d4ea51d99e70/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

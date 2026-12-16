# Bill & Ted's Excellent Video Game Adventure (NES)

Bill & Ted's Excellent Video Game Adventure is a time travel adventure released for the NES in North America in 1991. Bill and Ted explore historical towns in search of missing figures, trading items and following clues from residents.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bill-ted-s-excellent-video-game-adventure --rom "/path/to/game.nes" --out /tmp/bill-ted-s-excellent-video-game-adventure-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`f3240b346b87ed5fe862d1cd0b796e04ff4e6b6b46a69710f50d8dd3000445eb`](f3240b346b87ed5fe862d1cd0b796e04ff4e6b6b46a69710f50d8dd3000445eb/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

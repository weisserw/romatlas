# Captain Skyhawk (NES)

Captain Skyhawk is a flight action game released for the NES in North America in 1990. An isometric view makes altitude crucial as players cross mountain ranges, rescue scientists and deliver supplies.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/captain-skyhawk --rom "/path/to/game.nes" --out /tmp/captain-skyhawk-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`8bfff3904abb549a1648c641bd92ee945f3c0016dab5ac010ea0af2b564636f6`](8bfff3904abb549a1648c641bd92ee945f3c0016dab5ac010ea0af2b564636f6/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

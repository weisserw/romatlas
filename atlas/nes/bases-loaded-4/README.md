# Bases Loaded 4 (NES)

Bases Loaded 4 is a baseball simulation released for the NES in North America in 1993. Players manage lineups and substitutions over a season while controlling both the pitcher and the fielders.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bases-loaded-4 --rom "/path/to/game.nes" --out /tmp/bases-loaded-4-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`cc259f071dbf57db0305938a57c32d5c09bc83cbb46b286e3f53a720a08ef621`](cc259f071dbf57db0305938a57c32d5c09bc83cbb46b286e3f53a720a08ef621/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

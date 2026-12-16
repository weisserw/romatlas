# Dance Aerobics (NES)

Dance Aerobics is a fitness game released for the NES in North America in 1989. Players follow an on-screen instructor by stepping on numbered areas of the Power Pad in time with the music.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/dance-aerobics --rom "/path/to/game.nes" --out /tmp/dance-aerobics-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`76d5d11fe59da6c4d2096cf498862103122971f4a752ba2177c4ecd758f0adb5`](76d5d11fe59da6c4d2096cf498862103122971f4a752ba2177c4ecd758f0adb5/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

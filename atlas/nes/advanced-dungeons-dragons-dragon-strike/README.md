# Advanced Dungeons & Dragons: DragonStrike (NES)

Advanced Dungeons & Dragons: DragonStrike is a fantasy shooter released for the NES in North America in 1992. Players ride a dragon into battle over the lands of Krynn, changing altitude to attack targets in the air and on the ground.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/advanced-dungeons-dragons-dragon-strike --rom "/path/to/game.nes" --out /tmp/advanced-dungeons-dragons-dragon-strike-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`6a63874d732c02578966ac1db491e8b8d5ef36016d0b2f99df9429bc3383419b`](6a63874d732c02578966ac1db491e8b8d5ef36016d0b2f99df9429bc3383419b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

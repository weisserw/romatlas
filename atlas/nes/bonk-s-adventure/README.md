# Bonk's Adventure (NES)

Bonk's Adventure is a platformer released for the NES in North America in 1994. A prehistoric hero uses his oversized head to attack enemies, bounce off the ground and climb walls with his teeth.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/bonk-s-adventure --rom "/path/to/game.nes" --out /tmp/bonk-s-adventure-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`0f03f3444dfc405cb3767c8c387663f2ede55dbea96bfc1c8892427a9feaa180`](0f03f3444dfc405cb3767c8c387663f2ede55dbea96bfc1c8892427a9feaa180/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

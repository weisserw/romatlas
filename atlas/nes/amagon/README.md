# Amagon (NES)

Amagon is an action platformer released for the NES in North America in 1989. A stranded marine can transform into the hulking Megagon, whose strength depends on the points collected along the way.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/amagon --rom "/path/to/game.nes" --out /tmp/amagon-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`405d964901e113aacc0f1eae640823ebaf1faf7619535342470c215fc0c9452b`](405d964901e113aacc0f1eae640823ebaf1faf7619535342470c215fc0c9452b/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

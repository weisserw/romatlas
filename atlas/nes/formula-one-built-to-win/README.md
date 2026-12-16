# Formula One: Built To Win (NES)

Formula One: Built To Win is a racing game released for the NES in North America in 1990. A career starts with a Mini Cooper and progresses through street races and car upgrades toward Formula One.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/formula-one-built-to-win --rom "/path/to/game.nes" --out /tmp/formula-one-built-to-win-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`dc30f357ac5eec91774a620f2578f58d8ebbc9e6a19a1bc8ecea04fe69ee23a7`](dc30f357ac5eec91774a620f2578f58d8ebbc9e6a19a1bc8ecea04fe69ee23a7/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)

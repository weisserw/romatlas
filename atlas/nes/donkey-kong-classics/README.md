# Donkey Kong Classics (NES)

Donkey Kong Classics is a compilation released for the NES in North America in 1988. The cartridge pairs Donkey Kong with Donkey Kong Jr., letting players climb girders as Mario and then rescue Donkey Kong from him.

## Generate the annotated 6502 source

[Build ROMAtlas](../../../README.md#setup) and supply your own iNES or NES 2.0 file. The command selects the matching revision automatically, even if the header differs. Run it from the repository root with a new output directory.

```sh
python3 scripts/archive.py restore atlas/nes/donkey-kong-classics --rom "/path/to/game.nes" --out /tmp/donkey-kong-classics-restored
```

Open `reading-after.asm` to read the listing or `source/` to explore the buildable files.

## Archive guides by original SHA-256

- [`1136453809e5681318b8115ad23b7f769a7ada1f8648090fc006c39cfe80da61`](1136453809e5681318b8115ad23b7f769a7ada1f8648090fc006c39cfe80da61/README.md)

[Total NES Disassembly](../README.md) · [Browse all platforms](../../README.md) · [ROMAtlas home](../../../README.md)
